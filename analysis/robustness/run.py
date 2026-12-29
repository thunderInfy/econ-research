"""Run with python3 -IB analysis/robustness/run.py. All calculations run in a fresh directory."""
from hashlib import sha256
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
INPUTS = {
    "assignment/package/SHA256SUMS",
    "assignment/package/tables.md",
    "assignment/package/seconds.md",
    "assignment/package/archive/methods/tables.md",
    "assignment/package/archive/methods/results.json",
    "participation/exit/tables.md",
    "scale/provenance/study.json",
    "scale/provenance/independent.json",
    "capacity/provenance/tails/results.json",
    "capacity/provenance/check-tails/independent.json",
}


def inventory():
    manifest = ROOT / "SHA256SUMS"
    expected = {}
    for line in manifest.read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ")
        if name in expected:
            raise ValueError(f"duplicate manifest entry {name}")
        expected[name] = digest
    actual = {}
    for path in sorted(ROOT.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"unexpected symlink {path}")
        if path.is_file() and path != manifest:
            actual[path.relative_to(ROOT).as_posix()] = sha256(path.read_bytes()).hexdigest()
    if actual.keys() != expected.keys():
        raise ValueError(f"unexpected or missing files {actual.keys() ^ expected.keys()}")
    for name, digest in expected.items():
        if actual[name] != digest:
            raise ValueError(f"SHA-256 mismatch in {name}")
    print(f"SHA-256 verified for {len(actual)} files", flush=True)
    return set(expected)


def reproduce(work, files):
    inputs = INPUTS | {name for name in files if name.endswith(".py") and name != "run.py"}
    outputs = files - inputs - {"README.md", "run.py"}
    for name in sorted(inputs):
        dst = work / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, dst)
    if len(outputs) != 19 or any((work / name).exists() for name in outputs):
        raise ValueError("unexpected output inventory or nonempty work area")
    print("Fresh build with all 19 output paths absent", flush=True)

    def run(folder, *args, capture=None):
        print("+", folder, *args, flush=True)
        cmd = [sys.executable, "-IB", *args]
        if capture is None:
            subprocess.run(cmd, cwd=work / folder, check=True)
        else:
            with (work / folder / capture).open("xb") as stream:
                subprocess.run(cmd, cwd=work / folder, stdout=stream, check=True)

    methods = "assignment/package"
    run(methods, "experiment.py")
    run(methods, "review_only.py")
    run(methods, "check-methods/verify.py", ".", capture="check-methods/results.json")
    run(methods, "experiment.py", "--check")
    run(methods, "verify.py")
    run(methods, "check.py")
    run("assignment", "review_seconds_check.py", capture="review_seconds_check.txt")

    run("participation", "exit/study.py")
    run("participation", "exit/study.py", "--check")
    run("participation", "exit/test_study.py", "-v")
    run("participation", "verifier/verify.py", "exit/results.json")
    run("participation", "equal_rents.py")
    run("participation", "handoff.py")

    run("scale", "curves/curves.py", "--write")
    run("scale", "curves/curves.py")
    run("scale", "verifier/verify.py", "curves")
    run("scale", "test_bundle.py")
    run("scale", "plot-scale.py", "curves/results.json", capture="scale-paths.tex")

    run("capacity", "tails/experiment.py")
    run("capacity", "check-tails/verify.py")
    run("capacity", "check-tails/compare.py")
    # Also exercise the standalone clean rebuild, including --check and the test suite.
    run("capacity", "rebuild.py")

    run("routing", "routing.py", capture="results.json")
    run("check-routing", "verify.py", capture="initial.json")
    run("check-routing", "audit.py", "../routing/results.json", capture="results.json")
    run("counts", "verify.py", capture="results.txt")

    produced = {p.relative_to(work).as_posix() for p in work.rglob("*") if p.is_file()}
    if produced != inputs | outputs:
        raise ValueError(f"unexpected or missing files {produced ^ (inputs | outputs)}")
    for name in sorted(outputs | inputs):
        fresh = (work / name).read_bytes()
        if not fresh or fresh != (ROOT / name).read_bytes():
            raise ValueError(f"byte mismatch in {name} (new SHA-256 {sha256(fresh).hexdigest()})")
        if name in outputs:
            print("MATCH", name)
    print(f"PASS  {len(outputs)} outputs reproduced byte for byte. Inputs unchanged.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions with python3 -IB analysis/robustness/run.py")
    os.umask(0o077)
    print(sys.version, sys.platform)
    checked = inventory()
    with tempfile.TemporaryDirectory(prefix="reproduce-") as tmp:
        reproduce(Path(tmp), checked)
