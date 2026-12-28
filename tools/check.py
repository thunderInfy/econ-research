#!/usr/bin/env python3
"""Build each papers/<name>/main.tex with paths relative to its directory."""

import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

PAPERS = Path(__file__).resolve().parents[1] / "papers"


def build(paper):
    if not (paper / "main.tex").is_file():
        raise RuntimeError("missing main.tex")

    with TemporaryDirectory() as output:
        result = subprocess.run(
            ["tectonic", "--untrusted", "--keep-logs", "--outdir", output, "main.tex"],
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
    if not papers:
        with TemporaryDirectory() as scratch:
            paper = Path(scratch)
            write_smoke_test(paper)
            return check(paper, "LaTeX smoke test")

    results = [check(paper, f"papers/{paper.name}/main.tex") for paper in papers]
    return all(results)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
