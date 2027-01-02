# Specialization, Coordination, and the Size of AI Firms

Aditya Rastogi (Quetic)

**Working paper awaiting peer review**

[Read the paper](main.pdf) · [Supplementary material](../ai-teams-supplement/main.pdf) · LaTeX source of the [paper](main.tex) and [supplement](../ai-teams-supplement/main.tex)

## Building the paper

This directory contains the source, bibliography and figures of the main text. [ai-teams-supplement](../ai-teams-supplement/) contains those of the supplement. Each directory builds alone. With Tectonic 0.17.0 and its TeX bundle cached, run the following commands in either directory. The build writes to a temporary directory and leaves the included PDF in place.

```sh
out=$(mktemp -d)
tectonic -C --untrusted --keep-logs --keep-intermediates --print --outdir "$out" main.tex
```

On the first build, omit `-C` to let Tectonic fetch any missing bundle resources. Subsequent builds can use the cached bundle offline.

The paper and supplement compile separately with XeTeX and acmart v1.83 (2022-02-19). Each has its own bibliography, [references.tex](references.tex) here and [references.tex](../ai-teams-supplement/references.tex) in the supplement. Building them requires no numerical calculations outside LaTeX.

Each directory has a generated `crossrefs.tex` with the numbers it uses from the other document. After changing labels or numbering, run the following command from the checkout root and rebuild both PDFs. `preamble.tex` must be identical in the two directories.

```sh
python3 tools/crossrefs.py
```

The note on page 2 links to the supplement at a fixed commit. After changing the supplement, commit its new PDF, set `\supplementrevision` in [main.tex](main.tex) to that commit, rebuild the paper and commit again. The [merge check](../../tools/check.py) compares the cross-reference numbers, the preambles and the linked PDF.

## Replication

Use the [analysis tree at commit `b1b66b6`](https://github.com/thunderInfy/econ-research/tree/b1b66b6bfced11add4cb4a8ffb68dd7aff6ff051/analysis). Run all replication commands from the root of a clean checkout of that commit. Each directory under `analysis/` has a README. The paper and supplement use `robustness/`, `review/`, `composition/` and `inheritance/`, and the supplement also uses `market/scope.py`. They do not use the rest of `market/` or anything in `auditing/`. The examples use synthetic inputs, except that the repeated-review counts come from public records of AI reviews.

| Figure | Subject | Source | Earlier invoice figure |
| --- | --- | --- | --- |
| 1 | Who reviews a flagged exception | [Diagram](figures/scope.tex) | — |
| 2 | Coordination and scale | [Plot](scale-paths.tex) from [robustness](../../analysis/robustness/README.md) | — |
| 3 | Cost of splitting a firm | [premium.pdf](figures/premium.pdf) from [review](../../analysis/review/README.md) | 3 |
| 4 | Limiting firm counts | [counts.pdf](figures/counts.pdf) from [review](../../analysis/review/README.md) | 4 |
| S1 | Productivity and imitation | [productivity.pdf](../ai-teams-supplement/figures/productivity.pdf) from [composition](../../analysis/composition/README.md) | 1 |
| S2 | Local review and access rights | [ownership.pdf](../ai-teams-supplement/figures/ownership.pdf) from [inheritance](../../analysis/inheritance/README.md) | 2 |

### Assignment, participation, scale, capacity, routing and unequal firms

```sh
python3 -IB analysis/robustness/run.py
```

Use CPython 3.12 with UTF-8, assertions enabled and a writable temporary directory. The recorded environment used Linux and CPython 3.12.3. The runner uses only the standard library. It stages its work in a temporary directory, compares 19 regenerated files byte for byte and checks the reassignment calculation separately. Other versions, math libraries or line endings may give different bytes. Keep logs outside `analysis/robustness/`. Paths in this section are relative to that directory.

| Calculation | Location |
| --- | --- |
| Assignment and the review-only comparison | assignment/ |
| Human participation and compulsory review | participation/ |
| Two generalists at equal rents | `participation/equal_rents.py` |
| Equal-rent reassignment and human participation | `participation/handoff.py` |
| Coordination paths and typeset plot | scale/ and scale/scale-paths.tex |
| Several rental types | capacity/ |
| Assignment of reviews across sites | routing/ and check-routing/ |
| Unequal split certificate | counts/verify.py and counts/results.txt |

Compare the equal-rent generalist check with `pair_AB_equal` and `pair_AG_equal`. The ordinary `pair_AB` and `pair_GG` runs use rents 1 and 1.2.

In §2.5, buyers can choose human production before tasks are assigned to models. At equal rents, half of each complete machine order for either task is initially assigned to each model. Only the slower half needs reassignment. At parity with human production, instruction (36 seconds) and sending (60 seconds) leave 304 seconds for AI review per reassigned task. The 544-second threshold compares specialists with generalists. Table 1 changes the rents and human supply and requires human review of every machine unit.

For feasible numerical plans use decimal arithmetic and the lower endpoints. In capacity/ use tails/results.json. Rounded display masses in optimum24.json can exceed the cap. The binding identities in the text refer to exact roots. The unequal split certificate concerns the specified partitions only.

#### Reading the results

In `routing/results.json`, `manuscript.figure2` spot-checks splitting costs in PDF Figure 3. Figure 2 shows the scale paths in `scale/scale-paths.tex`. In `scale/curves/results.json`, `tau` is the attention coefficient c (`mild` = 0.95, `steep` = 1.05). In the invoice model, τ measures delivery hours per invoice.

In `assignment/package/check-methods/results.json`, `table1` and `table2` follow the guidance and skill spread grids in `assignment/package/tables.md`, respectively. Table S1 of the supplement summarizes the conclusions. Table 1 uses selected AB rows from the second grid in `participation/exit/tables.md`. There, t measures human review hours per machine task unit.

The first participation grid uses hourly rents of 1 for A alone, 1.2 for B or G alone, and (1, 1.2) for pairs in listed order. The equal-rent comparison uses (1, 1).

Set `decimal.getcontext().prec = 110` before arithmetic on loaded `Decimal` values. Default precision can round `Q/q` to 1 at a feasible lower endpoint where `q < Q`. Only `exact_binding` gives the identity for one unit of the production plan.

### Invoice studies

The recorded environment used Linux x86-64, CPython 3.12.15, NumPy 2.5.5, Matplotlib 3.11.2 with Agg and bundled fonts, and one thread. The three test suites and checks of the saved results use the original files.

```sh
python3 -B -m unittest discover -s analysis/composition -v
python3 -B -m unittest discover -s analysis/inheritance -v
python3 -B -m unittest discover -s analysis/review -v
python3 -B -O analysis/review/crossover.py
python3 -B -O analysis/review/crossover.py --adjacent
python3 -B -O analysis/review/magnitudes.py
```

To regenerate the outputs, use a separate working copy with the three directories and their scripts, starting without the PDF files and without the six CSV files that these commands write: `results.csv`, `crossovers.csv`, `adjacent.csv` and `magnitudes.csv` in `review/`, `results.csv` in `inheritance/` and `comparison.csv` in `composition/`. Keep `detections.csv`, `tallies.csv` and `yields.csv` in `review/`, which are inputs to the repeated-review calculation. Set MPLBACKEND=Agg. Run in order.

```sh
python3 -B analysis/review/crossover.py --search
python3 -B analysis/review/crossover.py --adjacent --search
python3 -B analysis/review/magnitudes.py --write
python3 -B analysis/review/review.py
python3 -B analysis/inheritance/experiment.py
python3 -B analysis/composition/compare.py
python3 -B analysis/inheritance/figures.py
python3 -B analysis/review/plot.py
python3 -B analysis/review/counts.py
```

In the recorded environment the invoice studies passed 5, 8 and 26 tests and matched six CSVs and all four included PDF plots byte for byte. At the commit above, the third suite runs 47 tests, because it also includes 21 tests of the repeated-review calculation. Rational checks covered seven one-versus-two brackets, eight adjacent-count brackets and eight fixed-volume allocations. The brackets show sign changes between specified equal partitions. They leave uniqueness and optimal finite partitions open. The proofs in the supplement give the limiting results.

The four bundled PDF plots are byte-for-byte copies of those in the analysis at the pinned commit.

### Repeated reviews and chosen review scope

The first command recomputes the counts of flaws missed in all ten reviews, reported in §8, and the full distribution of detections and the fits, reported in Appendix F.10 of the supplement. It prints the contents of `analysis/review/discovery.json`. The [review README](../../analysis/review/README.md) lists the data sources. The second compares one firm's numerical minimum cost with the asymptotic costs in Appendix F.10 of the supplement at selected parameters. Both use only the standard library.

```sh
python3 -I -B analysis/review/discovery.py
python3 -I -B analysis/market/scope.py
```
