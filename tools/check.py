#!/usr/bin/env python3
"""Build the papers and check the numerical experiments."""

import csv
import math
import re
import subprocess
import sys
from itertools import zip_longest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "papers"
INHERITANCE = ROOT / "analysis/inheritance"
COMPOSITION = ROOT / "analysis/composition"
REVIEW = ROOT / "analysis/review"
ROBUSTNESS = ROOT / "analysis/robustness"
PYTHON = [sys.executable, "-I", "-B"]


def check_experiment(folder, required, figures):
    # Discovery can silently succeed with zero tests if a suite disappears.
    for name in ("README.md", *required, *figures):
        path = folder / name
        if not path.is_file() or not path.stat().st_size:
            raise RuntimeError(f"missing or empty {path}")
    subprocess.run([*PYTHON, "-m", "unittest", "discover", "-s", folder],
                   cwd=ROOT, check=True)
    for name in figures:
        pdf = folder / name
        data = pdf.read_bytes()
        if not (data.startswith(b"%PDF-") and b"/Type /Page " in data
                and re.search(rb"startxref\s+\d+\s+%%EOF\s*\Z", data)):
            raise RuntimeError(f"invalid PDF: {pdf}")


def generate_table(folder, module, writer, output):
    # Each generator imports its own solver.py. Only expose its directory.
    code = f"""import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from {module} import {writer}
{writer}(Path(sys.argv[2]))
"""
    subprocess.run([*PYTHON, "-c", code, folder, output], cwd=ROOT, check=True)


def check_tables(results, comparison):
    # Inheritance uses exact rationals. Composition prints 12 significant
    # digits, so allow one last-place rounding difference in computed values.
    if results.read_bytes() != (INHERITANCE / results.name).read_bytes():
        raise RuntimeError(f"stale {results.name}")
    with comparison.open() as fresh, (COMPOSITION / comparison.name).open() as saved:
        rows = zip_longest(csv.reader(fresh), csv.reader(saved))
        for line, (expected, actual) in enumerate(rows, 1):
            if expected is None or actual is None or len(expected) != len(actual):
                raise RuntimeError(f"stale {comparison.name} line {line}: row or column count")
            for col, (a, b) in enumerate(zip(expected, actual), 1):
                if a == b:
                    continue
                # Only q and the fields from z1 onward involve floating-point arithmetic.
                if line > 1 and (col == 2 or col >= 7) and math.isclose(
                        float(a), float(b), rel_tol=1e-11):
                    continue
                raise RuntimeError(f"stale {comparison.name} line {line}, column {col}: {b} != {a}")

    with results.open() as source:
        single = {(r["tau"], r["Q"]): float(r["total"]) for r in csv.DictReader(source)
                  if r["rho"] == "1" and r["teams"] == "1"}
    with comparison.open() as source:
        mixed = {(r["tau"], r["q"]): float(r["m"]) for r in csv.DictReader(source)
                 if r["team"] == "mixed"}
    for tau in ("0", "0.05"):
        for q in ("1", "10", "100", "1000", "10000"):
            key = tau, q
            if key not in single or key not in mixed or not math.isclose(
                    single[key], mixed[key], rel_tol=1e-11):
                raise RuntimeError(f"single-team cost mismatch at tau={tau}, q={q}")


def check_analysis():
    print("Checking numerical experiments", flush=True)
    check_experiment(INHERITANCE, ("test_inheritance.py", "figures.py"),
                     ("teams.pdf", "ownership.pdf"))
    check_experiment(COMPOSITION, ("test_solver.py",), ("imitation.pdf", "productivity.pdf"))
    # test_review regenerates and compares every results.csv field in memory.
    check_experiment(REVIEW, ("test_review.py", "review.py", "plot.py", "results.csv",
                              "test_crossover.py", "crossover.py", "crossovers.csv",
                              "adjacent.csv", "test_counts.py", "counts.py",
                              "test_magnitudes.py", "magnitudes.py", "magnitudes.csv"),
                     ("premium.pdf", "counts.pdf"))
    with TemporaryDirectory() as scratch:
        results = Path(scratch, "results.csv")
        comparison = Path(scratch, "comparison.csv")
        generate_table(INHERITANCE, "experiment", "write", results)
        generate_table(COMPOSITION, "compare", "table", comparison)
        check_tables(results, comparison)


def check_replication():
    if sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 12):
        raise RuntimeError("replication requires CPython 3.12")
    subprocess.run([*PYTHON, ROBUSTNESS / "run.py"], cwd=ROOT, check=True)


def check_bundled_figures():
    paper = PAPERS / "ai-teams"
    figures = paper / "figures"

    # The website builds from an archive of the paper directory alone.
    for destination, folder, name in (
        (figures, COMPOSITION, "productivity.pdf"),
        (figures, INHERITANCE, "ownership.pdf"),
        (figures, REVIEW, "premium.pdf"),
        (figures, REVIEW, "counts.pdf"),
        (paper, ROBUSTNESS / "scale", "scale-paths.tex"),
    ):
        bundled = destination / name
        source = folder / name
        if not bundled.is_file():
            raise RuntimeError(f"missing bundled figure {bundled}")
        if bundled.read_bytes() != source.read_bytes():
            raise RuntimeError(f"{bundled} differs from {source}")


def build(paper):
    if not (paper / "main.tex").is_file():
        raise RuntimeError("missing main.tex")

    with TemporaryDirectory() as output:
        result = subprocess.run(
            ["tectonic", "--untrusted", "--keep-logs", "--keep-intermediates",
             "--outdir", output, "main.tex"],
            cwd=paper,
        )
        if result.returncode:
            raise RuntimeError(f"tectonic exited with status {result.returncode}")

        pdf = Path(output, "main.pdf")
        if not pdf.is_file() or pdf.stat().st_size == 0:
            raise RuntimeError("missing or empty main.pdf")

        # Only the final pass matters. Earlier passes can have undefined references.
        log = Path(output, "main.log").read_text(encoding="utf-8", errors="replace")
        # TeX wraps long diagnostics, including missing \include paths, at 79 columns.
        log = re.sub(r"^(.{79})\n", r"\1", log, flags=re.MULTILINE)
        problems = re.findall(
            r"^No file .*\.tex\.$|"
            r"^(?:LaTeX|Package \S+) Warning: "
            r"(?:(?:Reference|Citation) .*undefined|There were undefined (?:references|citations)).*",
            log,
            re.MULTILINE,
        )
        if problems:
            raise RuntimeError("\n".join(problems))


def write_smoke_test(paper):
    (paper / "main.tex").write_text(
        r"""\documentclass{article}
\usepackage{amsmath,amsthm,booktabs,hyperref}
\begin{document}
See Section~\ref{sec:test} and \cite{item}.
\input{sections/test}
\begin{thebibliography}{1}
\bibitem{item} Test entry.
\end{thebibliography}
\end{document}
""",
        encoding="utf-8",
    )
    (paper / "sections").mkdir()
    (paper / "sections/test.tex").write_text(
        r"\section{Test}\label{sec:test}", encoding="utf-8"
    )


def check(paper, name):
    print(f"Checking {name}", flush=True)
    try:
        build(paper)
    except (OSError, RuntimeError) as error:
        print(f"{name}: {error}", file=sys.stderr)
        return False
    return True


def main():
    papers = sorted(path for path in PAPERS.glob("*") if path.is_dir())
    results = [check(paper, f"papers/{paper.name}/main.tex") for paper in papers]
    if not papers:
        with TemporaryDirectory() as scratch:
            paper = Path(scratch)
            write_smoke_test(paper)
            results.append(check(paper, "LaTeX smoke test"))

    try:
        check_analysis()
        check_bundled_figures()
        check_replication()
    except (OSError, RuntimeError, ValueError, csv.Error, subprocess.CalledProcessError) as error:
        print(f"analysis: {error}", file=sys.stderr)
        return False
    return all(results)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
