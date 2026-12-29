"""Offline entry point. Run with python3 -IB check.py on Python 3.10+."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True


def archives():
    paths = []
    for line in (ROOT/"SHA256SUMS").read_text(encoding="ascii").splitlines():
        digest, path = line.split("  ")
        if sha256((ROOT/path).read_bytes()).hexdigest() != digest:
            raise ValueError(f"archive mismatch in {path}")
        paths.append(path)
    if len(set(paths)) != 14 or len(paths) != 14:
        raise ValueError("archive manifest incomplete")


def independent():
    folder = ROOT/"check-methods"
    script = folder/"verify.py"
    result = subprocess.run([sys.executable, "-IB", str(script), str(ROOT)],
                            capture_output=True)
    if result.returncode:
        reason = result.stderr.decode(errors="replace").strip().splitlines()
        raise ValueError("independent verification failed, " +
                         (reason[-1] if reason else str(result.returncode)))
    if result.stdout != (folder/"results.json").read_bytes():
        raise ValueError("independent results changed")
    spec = spec_from_file_location("referee", script)
    referee = module_from_spec(spec)
    spec.loader.exec_module(referee)
    return json.loads(result.stdout), referee


def main():
    archives()
    import experiment
    import review_only
    import tests
    import verify
    from rules import require

    saved = (ROOT/"results.json").read_bytes()
    data = json.loads(saved)
    report = (ROOT/"tables.md").read_text(encoding="utf-8")
    reference = json.loads((ROOT/"check-methods/results.json").read_bytes())
    verify.audit(data, reference["cases"], report)
    require(saved == (ROOT/"archive/methods/results.json").read_bytes(), "baseline archive mismatch")
    require(experiment.encode(experiment.run()) == saved, "regenerated baseline mismatch")
    print("144 cases and 13 table rows passed. Baseline JSON matches archive byte for byte.")
    ref, referee = independent()
    stats = ref["comparison"]
    print(f'Independent JSON unchanged. Maximum original gap {stats["max_gap_approx"]:.8g}'
          f' at index {stats["max_index"]}.')
    rows = review_only.run()
    require(experiment.encode(rows) == (ROOT/"review_only.json").read_bytes(),
            "review_only.json mismatch")
    verify.review_table(rows)
    review_only.compare(rows, ref["extras"], data["cases"], referee)
    print("7 review pairs, 6 matched extras, 624 s matched 12-minute totals. All gaps zero.")
    print("544 s rank tie, 3104 s transfer tie. Verified 0, 3/10 and 9/10 files per task.")
    tests.mutations(data, ref["cases"], report)
    tests.endpoints(ref["extras"])
    tests.file_ties(rows)
    tests.assisted_ties(ref["extras"])
    print("Mutation tests, 20 origin checks and 5 assisted tie fixtures passed.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        sys.exit(1)
