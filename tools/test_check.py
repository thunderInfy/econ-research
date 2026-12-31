"""Failure cases for the checks that tie the paper to its supplement."""

import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402
import crossrefs  # noqa: E402


class CrossReferences(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.papers = Path(scratch.name)
        self.main, self.supplement = (self.papers / name for name in crossrefs.PAIR)
        self.main.mkdir()
        self.supplement.mkdir()
        (self.main / "main.tex").write_text(
            "\\section{A}\\label{sec:a} See \\supref{app:b}. % \\ref{unused}\n")
        (self.supplement / "main.tex").write_text(
            "\\section{B}\\label{app:b} See \\ref{sec:a} and \\ref{app:b}.\n")
        self.labels = {
            "ai-teams": crossrefs.numbers("\\newlabel{sec:a}{{1}{1}{A}{section.1}{}}\n"),
            "ai-teams-supplement": crossrefs.numbers("\\newlabel{app:b}{{B}{1}{B}{appendix.B}{}}\n"),
        }
        (self.main / "crossrefs.tex").write_text(
            crossrefs.render(self.main, "ai-teams-supplement", self.labels["ai-teams-supplement"]))
        (self.supplement / "crossrefs.tex").write_text(
            crossrefs.render(self.supplement, "ai-teams", self.labels["ai-teams"]))

    def test_current_numbers_pass(self):
        crossrefs.check(self.papers, self.labels)
        self.assertIn("\\crosslabel{app:b}{B}\n", (self.main / "crossrefs.tex").read_text())

    def test_renumbered_label_fails(self):
        self.labels["ai-teams-supplement"]["app:b"] = "C"
        with self.assertRaisesRegex(RuntimeError, "stale .*ai-teams/crossrefs.tex"):
            crossrefs.check(self.papers, self.labels)

    def test_new_reference_fails_until_regenerated(self):
        self.labels["ai-teams"]["sec:c"] = "2"
        with (self.supplement / "main.tex").open("a") as source:
            source.write("\\ref{sec:c}\n")
        with self.assertRaisesRegex(RuntimeError, "stale .*supplement/crossrefs.tex"):
            crossrefs.check(self.papers, self.labels)

    def test_removed_label_fails(self):
        del self.labels["ai-teams"]["sec:a"]
        with self.assertRaisesRegex(RuntimeError, "labels not found in ai-teams: sec:a"):
            crossrefs.check(self.papers, self.labels)


class PinnedSupplement(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.main = self.root / "papers/ai-teams/main.tex"
        self.pdf = self.root / "papers/ai-teams-supplement/main.pdf"
        for path in (self.main, self.pdf):
            path.parent.mkdir(parents=True)
        self.pdf.write_bytes(b"first")
        self.pin("0" * 40)

    def pin(self, commit):
        self.main.write_text(f"\\newcommand{{\\supplementrevision}}{{{commit}}}\n")

    def git(self, *args):
        return subprocess.run(
            ["git", "-C", self.root, "-c", "user.name=Test", "-c", "user.email=test@example.com",
             "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", *args],
            check=True, capture_output=True, text=True).stdout.strip()

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-q", "--allow-empty", "-m", "test")
        return self.git("rev-parse", "HEAD")

    def test_export_without_history_is_skipped(self):
        check.check_pinned_supplement(self.root)

    def test_matching_ancestor_passes_and_changed_pdf_fails(self):
        self.git("init", "-q")
        self.pin(self.commit())
        self.commit()
        check.check_pinned_supplement(self.root)
        self.pdf.write_bytes(b"second")
        with self.assertRaisesRegex(RuntimeError, "differs from the PDF"):
            check.check_pinned_supplement(self.root)

    def test_missing_and_unrelated_commits_fail(self):
        self.git("init", "-q")
        first = self.commit()
        with self.assertRaisesRegex(RuntimeError, "does not exist"):
            check.check_pinned_supplement(self.root)
        self.git("checkout", "-q", "--orphan", "other")
        self.pin(first)
        self.commit()
        with self.assertRaisesRegex(RuntimeError, "not an ancestor"):
            check.check_pinned_supplement(self.root)


if __name__ == "__main__":
    unittest.main()
