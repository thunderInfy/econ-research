"""Regenerate from the working scripts and the original study table only."""
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
import subprocess
import sys
import os

os.umask(0o077)
root = Path(__file__).resolve().parent
inputs = ("tails/experiment.py", "check-tails/verify.py", "check-tails/compare.py",
          "check-tails/audit.py", "test_bundle.py", "provenance/tails/results.json")
outputs = ("tails/results.json", "tails/optimum24.json", "check-tails/independent.json",
           "check-tails/comparison.json")


def same(a, b):
    if a.read_bytes() != b.read_bytes():
        raise ValueError(f"file differs: {a.name} vs {b.name}")


with TemporaryDirectory(dir=root, prefix="clean-") as tmp:
    fresh = Path(tmp)
    for name in inputs:
        (fresh/name).parent.mkdir(parents=True, exist_ok=True)
        copyfile(root/name, fresh/name)
    for cmd in (["tails/experiment.py"], ["tails/experiment.py", "--check"],
                ["check-tails/verify.py"], ["check-tails/compare.py"], ["test_bundle.py"]):
        subprocess.run([sys.executable, "-I", "-B", *cmd], cwd=fresh, check=True)
    for name in outputs:
        same(fresh/name, root/name)
    for name in ("verify.py", "independent.json"):
        same(fresh/"check-tails"/name, root/"provenance"/"check-tails"/name)
    print("Clean rebuild matches all four outputs and original independent solver and data.")
