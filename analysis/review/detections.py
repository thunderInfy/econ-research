"""Fetch public repeated-review data and reduce them to who found which flaw.

    python3 -I analysis/review/detections.py fetch DIR
    python3 -I analysis/review/detections.py build DIR

fetch downloads the pinned source files into DIR, which must be new or empty.
build reads them and rewrites detections.csv, tallies.csv and yields.csv here.
Nothing from the sources is executed.  The PDF needs pdftotext.
"""

import argparse
import csv
import json
import re
import subprocess
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/"
TEN = ("tuhinkanti/papers/7cce3ee523c0890c562f550f15ca2ad441111175/"
       "cost-of-a-bug/followups/haiku-ten-pass/")
PAST = "MohammadHijjawi97/what-gets-past-review/5e934f662639322453efc912260d03b80fc27ce5/"
CROSS = "lploc94/cross-review-bench/4f3def6b1cf4d1f209cdda8dcc47f6c300e81d4c/"
HARNESS = "Ecro/harness-bench/aac47f8612e40fde42dc48c43847b4568abd16a0/"
SOURCES = {
    "validation.csv": RAW + TEN + "validation-bench/reviews.csv",
    "martian.csv": RAW + TEN + "martian/reviews.csv",
    "merged_bugs.csv": RAW + PAST + "study_2_checks/data/bugs.csv",
    "merged_reviews.jsonl": RAW + PAST + "study_2_checks/data/reviews.jsonl",
    "merged_first.csv": RAW + PAST + "study_2_checks/data/same_bug.csv",
    "merged_second.csv": RAW + PAST + "study_2_checks/data/second_run_same_bug.csv",
    "merged_other.csv": RAW + PAST + "study_2_checks/data/other_question_same_bug.csv",
    "patches.csv": RAW + PAST + "study_1_overlap/cross.csv",
    "patch_labels.csv": RAW + PAST + "study_1_overlap/labels.csv",
    "cross.jsonl": RAW + CROSS + "results/scores.jsonl",
    "firmware.json": RAW + HARNESS + ("harness_bench/experiments/review_convergence/"
                                      "fixtures/cluster_e7_codex.json"),
    "inspections.pdf": "https://www.wohlin.eu/esem98.pdf",
}
# The source's own adjudication of its fourteen groups (FINDINGS.md): reviews
# out of ten that reported each real defect and each false one.
FIRMWARE_REAL = (9, 7, 6, 3, 3, 2, 1, 1, 1, 1)
FIRMWARE_FALSE = (8, 7, 7, 5)
FIELDS = ("dataset", "list", "cluster", "flaw", "reviewer", "runs")
TALLY_FIELDS = ("dataset", "list", "group", "reviews", "found", "flaws")
YIELD_FIELDS = ("program", "reviewer", "found")


def fetch(target):
    target.mkdir(parents=True, exist_ok=True)
    if any(target.iterdir()):
        raise SystemExit(f"{target} is not empty")
    for name, url in SOURCES.items():
        request = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
        with urllib.request.urlopen(request, timeout=60) as reply:
            (target / name).write_bytes(reply.read())
        print(name, url)


def table(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def ten_pass(path, dataset):
    """Ten identical reviews per pull request.  Labels never matched are kept."""
    labels, hits = {}, defaultdict(set)
    for row in table(path):
        pr, run = int(row["pr"]), int(row["pass"])
        labels[pr] = int(row["labels"])
        for column in ("hits", "strict_hits"):
            for flaw in row[column].split():
                hits[column, pr, int(flaw)].add(run)
    for column, reviewer in (("hits", "haiku"), ("strict_hits", "haiku-strict")):
        for pr, count in sorted(labels.items()):
            for flaw in range(1, count + 1):
                runs = "".join(str(int(r in hits[column, pr, flaw])) for r in range(1, 11))
                yield dataset, "external", pr, flaw, reviewer, runs


def merged_bugs(source):
    """68 merged bugs: eight models once, two of them twice, two asked another question."""
    found = defaultdict(set)
    for name in ("first", "second", "other"):
        for row in table(source / f"merged_{name}.csv"):
            if row["same_bug"] == "yes":
                found[name, row["model"]].add(row["id"])
    with (source / "merged_reviews.jsonl").open(encoding="utf-8") as lines:
        models = sorted({json.loads(line)["model"] for line in lines})
    for bug in table(source / "merged_bugs.csv"):
        for model in models:
            runs = str(int(bug["id"] in found["first", model]))
            if ("second", model) in found:
                runs += str(int(bug["id"] in found["second", model]))
                other = str(int(bug["id"] in found["other", model]))
                yield ("merged", "external", bug["project"], bug["id"],
                       model + "-other-question", other)
            yield "merged", "external", bug["project"], bug["id"], model, runs


def patches(source):
    """A rejected wrong patch counts as found; a blank verdict counts as not found."""
    label = {(r["instance_id"], r["agent_id"]): r["label"]
             for r in table(source / "patch_labels.csv") if r["set"] == "main"}
    for row in table(source / "patches.csv"):
        key = row["instance_id"], row["agent_id"]
        yield ("patches-" + label[key], "external", key[0], key[1], row["model"],
               str(int(row["verdict"] == "fail")))


def cross_review(path):
    """Three reviewers, three runs each; '.' marks a run that was not scored."""
    bugs, runs = {}, {}
    with path.open(encoding="utf-8") as lines:
        for row in map(json.loads, lines):
            if "bugs_found" not in row or row["kind"] not in ("buggy", "realbug"):
                continue
            if row["class"] == "ok":
                runs[row["task"], row["reviewer"], row["n"]] = set(row["bugs_found"])
            for bug in row["bugs"]:
                bugs[row["task"], bug["id"]] = (
                    {"buggy": "planted", "realbug": "real"}[row["kind"]],
                    "union" if bug.get("pooled") else "external")
    for (task, bug), (kind, origin) in sorted(bugs.items()):
        for reviewer in ("codex", "claude", "agy"):
            marks = "".join(
                str(int(bug in runs[task, reviewer, n])) if (task, reviewer, n) in runs else "."
                for n in (1, 2, 3))
            yield "cross-" + kind, origin, task, bug, reviewer, marks


def firmware(path):
    """Check the published counts against the clustered findings and return tallies."""
    found = defaultdict(set)
    labeling = json.loads(path.read_text(encoding="utf-8"))["result"]["labeling"]
    for finding, group in labeling.items():
        run = finding.split("#")[0]
        if run.startswith("ctrl-"):
            found[group].add(run)
    if sorted(map(len, found.values())) != sorted(FIRMWARE_REAL + FIRMWARE_FALSE):
        raise ValueError("firmware counts differ from the published adjudication")
    for kind, counts in (("real", FIRMWARE_REAL), ("false", FIRMWARE_FALSE)):
        for count, flaws in sorted(Counter(counts).items()):
            yield "firmware-" + kind, "union", "file", 10, count, flaws


def inspections(path):
    """Tables 12-16: defects by number of finders, and defects found by each reviewer."""
    tallies, yields = [], []
    text = subprocess.run(["pdftotext", "-layout", str(path), "-"], check=True,
                          capture_output=True, text=True).stdout
    for part in re.split(r"TABLE 1[2-6]\. Defect data program ", text)[1:]:
        program, tally, reviewers, totals = part.split()[0], Counter(), None, None
        for line in part.splitlines()[1:]:
            words = line.split()
            if words[:2] == ["Defect", "no"]:
                reviewers = len(words) - 3
                totals = [0] * reviewers
            elif words[:1] == ["Sum"]:
                if totals != list(map(int, words[1:])):
                    raise ValueError(f"program {program}: column sums differ")
                break
            elif words and all(w.isdigit() for w in words) and len(words) == reviewers + 2:
                marks = list(map(int, words[2:]))
                tally[sum(marks)] += 1
                totals = [a + b for a, b in zip(totals, marks)]
        for count, flaws in sorted(tally.items()):
            tallies.append(("inspection", "external", program, reviewers, count, flaws))
        yields += [(program, i, found) for i, found in enumerate(totals, 1)]
    return tallies, yields


def write(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as target:
        out = csv.writer(target, lineterminator="\n")
        out.writerow(fields)
        out.writerows(rows)


def build(source):
    rows = [*ten_pass(source / "validation.csv", "validation"),
            *ten_pass(source / "martian.csv", "martian"),
            *merged_bugs(source), *patches(source), *cross_review(source / "cross.jsonl")]
    write(HERE / "detections.csv", FIELDS, rows)
    inspected, yields = inspections(source / "inspections.pdf")
    write(HERE / "tallies.csv", TALLY_FIELDS,
          [*firmware(source / "firmware.json"), *inspected])
    write(HERE / "yields.csv", YIELD_FIELDS, yields)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("fetch", "build"))
    parser.add_argument("directory", type=Path)
    arguments = parser.parse_args()
    (fetch if arguments.action == "fetch" else build)(arguments.directory)
