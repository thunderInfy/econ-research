# Replication for Specialization, Coordination, and the Size of AI Firms

From the repository root, run

```sh
python3 -IB analysis/robustness/run.py
```

Use CPython 3.12 with assertions enabled, UTF-8 and a writable temporary directory. We tested on Linux x86-64 with CPython 3.12.3. The runner needs only the standard library and works offline without TeX or the manuscript.

The runner verifies the file list and hashes in `analysis/robustness/SHA256SUMS`, copies scripts and fixed inputs to a new temporary directory and runs each study in turn. It starts with all 19 output paths absent, compares the regenerated files byte for byte, checks that inputs stayed unchanged and removes the temporary copies. Success ends with `PASS` and exit status zero. Keep logs and caches outside `analysis/robustness/`. Missing, extra or changed files fail verification. Python versions, math libraries and line endings can affect the byte comparisons.

## When can humans match the cost of AI?

The runner includes this check. To run it alone from the repository root, use

```sh
python3 -IB analysis/robustness/participation/handoff.py
```

Buyers can choose direct human work before dispatch. Half of each remaining order for either task starts at each model. At unit hourly rents, models with rates (9, 1) and (1, 9) deliver at a cost of `c = 1/9 + min(k, 8/9)/2` per unit, where k measures paid AI hours per transfer. Each human specialist has 0.4 hours, rates (6, 1) or (1, 6) and outside pay of 1 per hour.

The hourly offer `6c` reaches 1 at 400 seconds per transfer. Subtract 36 seconds of instruction and 60 of sending to get **304 seconds of AI review**. With harmonic output and inverse demand `max(2 − Q/4, 0)`, each task sells `8 − 8c` units. Even the minimum of 32/9 exceeds the specialist's capacity of 2.4, so rentals always fill a positive balance.

The script uses exact fractions. At 303 seconds neither human works, at 304 each may work any amount from 0 to 0.4 hours, and at 305 both work 0.4 hours. At 3,104 seconds the slower model can match the cost locally and further review costs leave the delivered price unchanged. The check prints its result without writing a file.

## Finding the results

All examples are synthetic. The scripts specify the parameters. Benchmarks follow [Imas, Koh and Legg (2026), v1](https://arxiv.org/abs/2611.05417v1), especially Example 1, §7.1 and Appendices C and D (consulted 29 December 2026). Paths in this table start in `analysis/robustness/`.

| Question | Computation and evidence |
| --- | --- |
| Which files move? When does guidance pay? | In `assignment/package/`, `experiment.py` solves 144 cases in `results.json`. The independent solution in `check-methods/results.json` uses `table1` and `table2` for the guidance and skill spread grids in `tables.md` (minutes). |
| When do generalists catch up? | In the same directory, `review_only.py` holds instruction and sending at 36 and 60 seconds. See `review_only.json` and `seconds.md` for the roster tie at 544 seconds of review, the 624-second example and the transfer tie at 3,104. `assignment/review_seconds_check.py` checks both desks' budgets, including three more tied plans. |
| Which rental menus leave work for humans? | In `participation/exit/results.json` from `study.py`, use `results` and then `hours` for the range. Both `pair_A` and `pair_AA` allow [0.4, 0.8]. The planner gives one allocation. Compare `pair_AB_equal` and `pair_AG_equal` with GG from `participation/equal_rents.py`, which checks output and hours to 1e-60. The first grid in `participation/exit/tables.md` charges 1 for A alone, 1.2 for B or G alone and (1, 1.2) for pairs, including GG. |
| What if humans must review machine work? | Drop file origins and use one (6, 6) human with 0.8 hours. The second grid uses `AB` and `review_*` at rents (1, 1.2). Here t measures human hours per machine unit. The grid adds 0.05 and 0.06 to the paper's cases. `participation/verifier/` checks 35 cases and 70 table cells across the study. The 16 regressions are separate. |
| What does team size change? | `scale/curves/curves.py` writes `results.json` and `paths.svg`. Use `variations` for fixed mixes and `paths.worlds` for four machine paths at Q = 100. Here `tau` is attention c (mild 0.95, steep 1.05). None of the eight Q = 10 fixed mixes can be repeated within supply. `scale/verifier/` checks the numbers and SVG. `scale/plot-scale.py` turns the JSON into the paper's `scale/scale-paths.tex`. |
| What do several rentals cost at fixed output? | In `capacity/tails/results.json` use Q = 10 and 1000, `cheap_A=false`, zero `log_power` and the `separated` and `coupled` rules. Profiles differ from the participation study. `capacity/check-tails/` contains the independent solution, audit and comparison. |
| Who reviews outside flags? | In `routing/results.json` from `routing.py`, use `matched` for eight sites and one owner. At 25% the receiver with zero load still needs staff. With positive loads the limit is an infimum. In `check-routing/`, `verify.py` produces `initial.json` and `audit.py` compares against the routing results to produce `results.json`. |
| Can an unequal split save hours? | In `counts/results.txt` from `counts/verify.py`, the last two intervals bound savings from moving 44 invoices. The bounds compare three partitions over a narrow bracket. The optimal split and firm count remain open. |

## Precision and scope

* Assignment uses fractions and a gap limit of 1e-22. The review-only gaps are zero. Participation allows a 2e-9 surplus gap, 3e-6 in planner comparisons and 5e-7 for printed cells.
* For scale and rental plans read JSON with `json.loads(text, parse_float=decimal.Decimal)` and convert numeric strings directly with `decimal.Decimal`. Set `decimal.getcontext().prec = 110` before arithmetic to avoid rounding Q/q to one. At a binding market, the lower mass yields q < Q and needs Q/q copies. Only `exact_binding` gives identities at the true root. Scale brackets have width below 1e-24. The independent comparison uses scaled error below 5e-14. Rental brackets and residuals use relative bounds below 1e-38. These high-precision checks do not give formal interval proofs.
* `capacity/tails/optimum24.json` is for display only. Rounding can violate market fit. `forbidden_controls` intentionally fail feasibility. Files under `provenance/` and `archive/` serve only as regression inputs. Tests deliberately reproduce old violations and check that the current plans avoid them.
* Routing bounds six minimum bills to intervals of width 101 × 10⁻¹² hours. Allocations are numerical estimates. The independent audit compares 412 fields and checks 85 roundings. The count check uses outward bounds and exact fractions, with a strict savings test above 1.3 × 10⁻¹¹ hours.

## Invoice studies in this checkout

These studies run separately. Here τ is delivery time per invoice. Each linked guide gives the commands for regenerating the tables and plots from the repository root.

* [Composition](../composition/README.md) uses `compare.py` for single-site productivity, imitation and `productivity.pdf`.
* [Inheritance](../inheritance/README.md) uses `experiment.py` and `figures.py` for local review, sharing and `ownership.pdf`.
* [Review](../review/README.md) uses `review.py` and `plot.py` for equal splits and `premium.pdf`, `counts.py` for limiting cutoffs and `counts.pdf`, `crossover.py` for adjacent counts and `magnitudes.py` for fixed volumes. The key `manuscript.figure2` in `routing/results.json` checks selected splitting costs. The finite brackets establish sign changes between specified equal partitions and leave uniqueness open.

The recorded plotting environment used Linux x86-64, uv 0.13.4, CPython 3.12.15, NumPy 2.5.5 and Matplotlib 3.11.2 with Agg, bundled fonts and one thread. To check the three suites with the standard library, run

```sh
python3 -IB -m unittest discover -s analysis/composition -v
python3 -IB -m unittest discover -s analysis/inheritance -v
python3 -IB -m unittest discover -s analysis/review -v
```

These numerical checks exclude the analytical proofs and the TeX build.
