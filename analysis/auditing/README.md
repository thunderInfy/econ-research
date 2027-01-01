# Auditing extension: numerics

The Econ Office

In our paper every operator at a receiving site reviews the exceptions flagged at other sites, and one firm is bounded in size once β exceeds a. The auditing extension is a proposal that lets a firm pay a setup cost and hire dedicated auditors instead. It claims that the threshold then falls from a = β to a = β/(1+β). Here we compute the extension's cost functions directly and compare them with its claims. The last section checks what it says about our paper.

## Summary

- We found nothing that contradicts the extension's theorems. Growth exponents, leading constants and the critical-case limit all match, and in the partitions one owner wins wherever the extension says it eventually should.
- With pure technology, K = 100 hours and β between 1/2 and 1, auditing starts to pay at 800 to 7,700 jobs, in firms using about 470 to 2,000 hours. That is a plausible size. The firm is then spread over 81 to 454 sites with about three operating hours each or less, which is harder to believe.
- With mixed technology auditing starts at 130,000 jobs or more and saves at most 0.9% of hours at K = 100, τ = 0.05. The extension is right there but nearly irrelevant.
- The asymptotic exponents are a poor guide at realistic sizes. At 1,000 to 1,000,000 jobs the local slopes are well below them.
- If a share ρ of the checks cannot be delegated, the old threshold a = β returns, as claimed, but the cheapest firm can be enormous: 76 million jobs at β = 3/4 and ρ = 0.01, against 37,160 without auditors.
- At the critical value a = β/(1+β), which the extension leaves open, our numbers point to one owner. We have not proved this.

K and λ do not appear in our paper and we have no data on them. The grids below are illustrative, so every cutoff is conditional on them.

## Model and method

A firm serves B jobs at N sites and spends z hours on development. X = B·H(z) exceptions remain, with H(z) ~ c·z^(-a). The two organizations cost

```text
F_D = min  z + (N + τB + X)/D_D,       D_D = 1 - X/N - εX(N^β - 1)/N
F_S = min  z + K + (N + τB + X)/(1 - X/N) + λεX(N^β - 1)
```

and the firm takes the cheaper, F. λ is the auditors' time per check relative to the operators' half hour. In the hybrid a fraction ρ of the checks stays with operators: ρε replaces ε in D_D, and auditors do the remaining 1-ρ. K is a number of hours paid once per firm in each production period.

We use the paper's pure technology (a = 1/2) and mixed technology (a = 2), ε = 0.01, and τ = 0.05 or 0. With pure technology and β ≤ 1, a is never below β/(1+β). To reach that region we add H = (1+z)^(-1/4) with β = 1, written "a = 1/4". H = (1+z)^(-1/3) with β = 1/2 ("a = 1/3") gives a second critical case. Neither added curve is in the paper. Unless stated otherwise, K = 100, λ = 1, ρ = 0 and τ = 0.05.

**Minimization.** For fixed N the first-order condition in z has one root, which we bracket. For the search over integer N, expand 1/D as a power series. Hours become a sum of positive powers of N and the development variables, plus constants, provided λε ≤ 2. That sum is convex in logarithms and remains so after minimizing over development, so the first rise in N marks the global minimum. Above 200,000 sites we search real N and round. The tests compare the solver with a much wider grid of N and z, with a dense grid around the solution, with every N up to 1,499 in three cases, and with the separate solver in `analysis/review`.

**Two facts that do not depend on the grids.**

1. Let λ ≤ 1. At the same z and N, F_D exceeds F_S - K by at least (1-λ)εX(N^β - 1) ≥ 0, because 1/D_D - 1/D_S = εX(N^β - 1)/(N·D_D·D_S), N + τB + X ≥ N, and both D's are at most one. So K is the only reason a small firm would keep review with its operators.
2. Let G(b) = F(b) - τb. If G(b)/b > G(Q)/Q for every b < Q, then any division of Q has ΣG(b_i) > Σb_i·G(Q)/Q = G(Q). One owner is then strictly optimal for divisible output. `falling.csv` applies this test on a grid of 16 sizes per doubling.

## a. When auditing is adopted

`adoption.csv` scans 1 to 10^12 jobs at ten sizes per decade for 672 combinations of technology, β, τ, λ, ρ and K. There is exactly one switch to auditing in 664 of them. The other 8 do not switch by 10^12 jobs; all are mixed with τ = 0, β ≤ 1/2, and high K or λ. The extension warns that a unique cutoff does not follow from its theorems. We saw no case with several, though a scan can miss a narrow one.

Pure technology, λ = 1, ρ = 0, τ = 0.05. Hours and sites are those of the distributed firm at the cutoff. The savings are at K = 100.

| β | cutoff jobs, K = 10 | K = 100 | K = 1000 | hours, K = 100 | sites, K = 100 | saving at 10× cutoff | at 100× |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.25 | 4,168 | 48,723 | 549,137 | 7,890 | 1,718 | 1.5% | 2.0% |
| 0.50 | 909 | 7,730 | 63,798 | 1,957 | 454 | 8.9% | 16% |
| 0.60 | 583 | 4,410 | 32,340 | 1,323 | 303 | 15% | 29% |
| 0.75 | 332 | 2,135 | 13,158 | 825 | 177 | 28% | 54% |
| 0.90 | 208 | 1,155 | 6,038 | 572 | 109 | 45% | 79% |
| 1.00 | 158 | 809 | 3,830 | 470 | 81 | 56% | 89% |

Savings compare one firm with auditors to one firm without; an industry without auditors would split instead, which section c accounts for.

If a person works about 2,000 hours a year, the K = 100 cutoffs are firms of roughly 0.25 to 4 person-years. At K = 100 and β ≥ 3/4 auditing arrives before the distributed firm reaches its cheapest size (2,135 against 37,160 jobs at β = 3/4; 809 against 1,724 at β = 1). Raising λ from 0.5 to 4 moves the β = 3/4 cutoff from 1,937 to 4,480 jobs. Setting ρ to 0.1 or 0.5 moves it to 2,311 or 3,606.

Mixed technology is different. At K = 100 the cutoff is 131,293 jobs at β = 1, 418,834 at 0.75, 2.25 million at 0.5 and 30.2 million at 0.25. The saving at 10 or 100 times the cutoff is 0.9% at most at β = 1, and about 0.04% and 0.002% at β = 0.5 and 0.25.

## b. Growth of overhead

The extension claims F_S - τB ~ C·B^p with p = (1+β)/(1+a(1+β)) at τ = 0 and p = max{2/(2+a), (1+2β)/((1+a)(1+β))} at τ > 0. `slopes.csv` gives the local slope of log(F_S - τB) from 10^3 to 10^17 jobs. K is included; `slope_without_K` removes it and differs noticeably only below about 10^5 jobs.

| technology, τ | β | 10^3 | 10^6 | 10^10 | 10^17 | claimed p | level / claimed level at 10^17 |
|---|---|---:|---:|---:|---:|---:|---:|
| pure, 0.05 | 0.25 | 0.607 | 0.755 | 0.792 | 0.7997 | 0.8000 | 1.002 |
| | 0.50 | 0.611 | 0.779 | 0.855 | 0.8874 | 0.8889 | 1.009 |
| | 0.75 | 0.633 | 0.892 | 0.948 | 0.9512 | 0.9524 | 1.027 |
| | 0.90 | 0.664 | 0.952 | 0.980 | 0.9810 | 0.9825 | 1.104 |
| pure, 0 | 0.25 | 0.568 | 0.666 | 0.676 | 0.724 | 0.769 | 1.72 |
| | 0.50 | 0.572 | 0.703 | 0.807 | 0.8528 | 0.8571 | 1.036 |
| | 0.75 | 0.592 | 0.827 | 0.917 | 0.9327 | 0.9333 | 1.004 |
| | 0.90 | 0.621 | 0.898 | 0.965 | 0.9741 | 0.9744 | 1.001 |
| mixed, 0.05 | ≥ 0.5 | 0.211 | 0.478 | 0.4998 | 0.5000 | 0.5000 | 1.00 |
| mixed, 0 | 0.50 | 0.112 | 0.278 | 0.334 | 0.353 | 0.375 | 1.41 |

The slopes drift upward toward the claim. Where a gap remains at 10^17 it closes further out: the tests take five cases to 10^80 jobs, where the level is within 1% of the claimed constant times B^p. Those sizes check the algebra and have no economic meaning. A slope fitted between 10^3 and 10^6 jobs would reject the formula, so p should not be quoted as an elasticity for actual firms.

**Critical case, a = β/(1+β).** `critical.csv` confirms that hours per job fall to the finite limit the extension gives.

| case | τ | claimed limit | pattern of the excess over limit × B |
|---|---|---:|---|
| pure, β = 1 | 0.05 | 0.195136 | positive, local exponent near 0.50 |
| pure, β = 1 | 0 | 0.070711 | positive, local exponent near 0.75 |
| a = 1/3, β = 1/2 | 0.05 | 0.201397 | positive, local exponent near 0.67 |
| a = 1/3, β = 1/2 | 0 | 0.087721 | positive, local exponent near 0.82 and rising |

Convergence is slow: in the first row hours per job are still 0.2043 at 10^6 jobs. The extension says ownership in this case depends on the next-order term. Here that term is positive and grows more slowly than B, which favors one owner. This is numerical evidence up to 10^12 jobs for two technologies.

## c. Number of owners

`partitions.csv` divides Q jobs among firms by dynamic programming, each firm choosing its cheaper organization. At Q = 2,000 the calculation is exact for whole jobs. At larger Q loads are multiples of Q/500 or Q/1000, so the results are approximate. If the smallest firm in an optimal division is under five grid steps, the grid is setting its size and we leave the fields blank, shown here as "fine": the true division has very many owners. The 500- and 1000-step grids agree where both resolve.

Owners without auditors → owners when auditors are available, with the saving in total hours:

| case | Q = 2,000 | 10^4 | 10^5 | 10^6 | 10^8 |
|---|---|---|---|---|---|
| pure, β = 0.25 | 1→1, 0 | 1→1, 0 | 1→1, 0.7% | 1→1, 1.7% | 1→1, 2.3% |
| pure, 0.50 | 1→1, 0 | 1→1, 1.3% | 1→1, 9.6% | 1→1, 16.9% | 1→1, 31.4% |
| pure, 0.55 | 1→1, 0 | 1→1, 3.4% | 1→1, 14.0% | 1→1, 24.4% | 5→1, 43.6% |
| pure, 0.60 | 1→1, 0 | 1→1, 6.1% | 1→1, 19.7% | 1→1, 33.8% | 55→1, 52.7% |
| pure, 0.75 | 1→1, 0 | 1→1, 19.5% | 3→1, 43.9% | 27→1, 56.1% | fine→1 |
| pure, 0.90 | 1→1, 12.1% | 2→1, 39.9% | 22→1, 56.7% | fine→1 | fine→1 |
| pure, 1 (critical) | 1→1, 24.7% | 6→1, 48.2% | 56→1, 59.9% | fine→1 | fine→1 |
| a = 1/3, β = 0.5 (critical) | 1→1, 4.4% | 1→1, 13.7% | 1→1, 29.1% | 2→1, 47.7% | fine→1 |
| a = 1/4, β = 1 (below critical) | 52→2, 32.7% | fine→9 | fine→84 | fine→fine | fine→fine |

- **Between the thresholds** (pure, 1/2 < β < 1) only auditing concentrates output. The largest share is 100% at every Q computed.
- **Below the critical value** firms stay bounded, as claimed. At a = 1/4, β = 1 and Q = 2,000 the largest share is 50.1%. One firm would cost 1.4% more there, 21% more at 10^4 and 97% more at 10^5.
- **Just past a = β** (pure, β = 0.51) the distributed optimum has 1, 5 and 55 owners at 10^9, 10^10 and 10^11 jobs. With auditors it is one owner throughout, saving 39% to 46%. Auditing is adopted at 7,284 jobs, long before distributed review would split at about 2.6 billion. For fixed K and λ the gradual split regime near the threshold never appears, as the extension says it may not.
- **Mixed, β = 1** has one owner with or without auditors, and saves 0.9% at 10^6.
- With τ = 0 the pattern is the same and auditing saves more. At β = 3/4 and 10^6 jobs it takes 15 owners to one and saves 72%.

**More on one owner.** The falling-overhead test supports these results without the coarse partition grid. For K = 1, 10 and 100, overhead per job falls at every step from 1 to 1.7×10^10 jobs in every case with a ≥ β/(1+β). At K = 1000 there are exceptions. With pure technology, β = 1 and τ = 0.05, two equal firms without auditors are cheaper than one firm of either kind between about 2,400 and 4,100 jobs. So as output grows, the industry goes from one owner to more than one and back to one. At τ = 0 the window is about 3,400 to 4,700. The extension's result is asymptotic and allows this, but concentration need not rise monotonically with output.

## d. When some checks cannot be delegated

Any ρ > 0 restores the boundary a = β. Owners at ρ = 0.1 / ρ = 0.5, with auditors available:

| pure β | 10^4 | 10^5 | 10^6 | 10^8 |
|---|---|---|---|---|
| ≤ 0.50 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |
| 0.60 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 13 |
| 0.75 | 1 / 1 | 1 / 1 | 1 / 8 | 63 / fine |
| 0.90 | 1 / 1 | 1 / 7 | 9 / 71 | fine / fine |
| 1.00 | 1 / 2 | 3 / 18 | 29 / fine | fine / fine |

At β = 0.51, ρ = 0.5 first splits by 10^11 jobs (11 owners, one firm costing 0.26% more); ρ = 0.1 still has one owner there.

Auditing still saves hours after splitting returns: at 10^6 jobs and β = 3/4 it saves 47.9% at ρ = 0.1 and 21.9% at ρ = 0.5. What changes is the size of firms. `sizes.csv` gives the firm size with the fewest hours per job, in jobs:

| pure β | no auditors | ρ = 0.5 | 0.1 | 0.01 | 0.001 | 0 |
|---|---:|---:|---:|---:|---:|---:|
| 0.55 | 22.1M | 100M | 3.3B | 7.4×10^11 | 3.3×10^14 | > 10^16 |
| 0.60 | 1.84M | 7.46M | 180M | 2.7×10^10 | 8.8×10^12 | > 10^16 |
| 0.75 | 37,160 | 124,843 | 1.55M | 75.7M | 9.07B | > 10^16 |
| 1.00 | 1,724 | 5,717 | 34,731 | 405,033 | 4.27M | > 10^16 |

The theorem therefore changes discontinuously at ρ = 0 while firm sizes do not. When ρ is small, firms can be far larger than any market and the bound has no practical effect. For β ≤ 1/2, hours per job are still falling at 10^16 for every ρ. At a = 1/4, β = 1 the cheapest size is finite even at ρ = 0: 1,146 jobs, against 38 without auditors.

## e. Auditors' and the largest site's share of hours

One auditing firm, percent of firm hours (`shares.csv`):

| pure β, τ = 0.05 | 10^3 jobs | 10^4 | 10^6 | 10^8 | 10^10 |
|---|---:|---:|---:|---:|---:|
| auditors, 0.25 | 0.2 | 0.3 | 0.3 | 0.2 | 0.1 |
| auditors, 0.50 | 0.6 | 1.5 | 3.6 | 4.7 | 4.3 |
| auditors, 0.75 | 2.0 | 5.9 | 16.0 | 18.7 | 17.2 |
| auditors, 1 | 5.2 | 14.6 | 26.5 | 28.4 | 28.6 |
| largest site, 0.75 | 0.57 | 0.14 | 0.007 | 0.0005 | 0.00004 |
| largest site, 1 | 0.59 | 0.16 | 0.012 | 0.0012 | 0.0001 |

At τ = 0 auditors reach about 49% at 10^10 jobs for both β = 3/4 and β = 1. With mixed technology and τ = 0.05 they stay under 0.1%.

The largest operating site's share goes to zero, as the extension claims. The audit group's does not in the critical case or at τ = 0. At 10^6 jobs and β = 3/4 auditors use about 2,200 times the hours of one operating site. If they are counted as one team, the firm contains one very large team, so "large firm, small teams" holds for operating sites only. The extension assumes the audit group can grow at constant cost per check and needs no review or coordination of its own.

## What to tell the extension's readers

None of these contradicts a theorem. They limit how the results should be described.

1. Convergence is slow, so exponents describe sizes beyond any market.
2. Gains for mixed technology are negligible at our parameters.
3. Concentration can fall and then rise with output when K is large.
4. Any nondelegable share restores bounded firms in theory, often at irrelevant sizes.
5. The audit group itself can keep a fixed share of the firm's hours.
6. The escape from bounded size rests on a constant labor cost per outside check. The supplement (`papers/ai-teams-supplement/review.tex:365-381`) shows that for a < β no routing rule gives arbitrarily large cost-minimizing firms while every operator at the receiving site reviews.

We did not test the extension's variant in which the nondelegable share falls with the number of sites, or its variant without local coordination.

## Reproduce

Run all commands from the repository root. The calculations and tests use only the standard library of Python 3.12.

```sh
uv run --no-project python -B analysis/auditing/experiments.py adoption slopes critical shares sizes falling --jobs 3
uv run --no-project python -B analysis/auditing/experiments.py partitions --jobs 3
uv run --no-project python -B -m unittest discover -s analysis/auditing -v
```

The partitions took about 15 minutes with two processes on a busy machine. The tests take about 40 seconds. They regenerate `slopes.csv`, `critical.csv` and `shares.csv` in full and selected rows of the other tables, and `tools/check.py` runs them.

## What the extension says about our paper

**The Section 4.2 passage is there, as a pointer.** Section 4.2 is "Review and Capacity", and its last sentence is at `papers/ai-teams/model.tex:116-118`:

> \supref{app:model} proves the proposition and treats two variations, imitation (Figure~\ref{mod:fig}) and review by only some of a site's operators.

The treatment is in the supplement, `papers/ai-teams-supplement/development.tex:147-177`, "Rotating Reviewers Within a Site". It begins "Suppose a rule requires \(n^\alpha\) units of staff to review each exception, where \(0\le\alpha\le1\)" and ends "Elsewhere we use \(\alpha=1\)." There the site's own operators take turns reviewing. Nobody is hired only to review, and the rule is not applied across sites. We found no dedicated review staff in either document, so the auditing extension is a different change to the model.

**Other statements.** Line numbers are in `papers/ai-teams/` unless another file is given.

| Statement about the paper | Text | Verdict |
|---|---|---|
| Title, status, 14 pages | `main.tex:13-14` | Correct |
| Every operator at the receiving site reviews; the source site is counted once | `ownership.tex:45-47` | Correct |
| Half an hour to process, half an hour per reviewing operator, one setup hour, τ ≥ 0 | `model.tex:64-71` | Correct |
| A fixed fraction 0 < ε < 1 is reviewed across sites, by uniform rotation | `ownership.tex:10-15` | Correct |
| A flagged exception is reviewed at N^β sites on average, 0 ≤ β ≤ 1 | `ownership.tex:34-38` | Correct |
| Equations (7) and (8), the slack and the firm's cost | `ownership.tex:52-66` | Correct; the paper's slack equals D_D |
| Equal loads across sites | `ownership.tex:49-51`; supplement `review.tex:38-39` | Correct; when slack is exactly one, all allocations tie |
| Proposition 3: one firm for a > β, bounded firms for a < β, M at a = β | `ownership.tex:91-112` | Correct |
| Overhead exponents under distributed review | `ownership.tex:121-129`; supplement `review.tex:119-180` | Correct |
| Pure technology: bounded exactly when β > 1/2 | `ownership.tex:145-150` | Correct |
| Pure technology at β = 1/4: "concentration" | `ownership.tex:145-150` | Understated; the paper has a single firm eventually |
| Mixed technology concentrates at every β | `ownership.tex:149-150` | Understated; the paper has one firm at every output |
| β = 1/2 is the paper's critical case | `ownership.tex:203-209` | Correct |
| Designating a site can save hours but can also bound firm size | `ownership.tex:233-242`, `250-261` | Correct |
| Quality is fixed, so more review only adds hours | `discussion.tex:32` | Correct |
| Review by every operator is plausible for shared software and hard to justify for one customer | `discussion.tex:57-59` | Correct |
| Section 7 firm counts: strict separation and what the cutoffs depend on | `counts-body.tex:58-116` | Correct |
| Baseline ε = 0.01, τ = 0.05; pure and mixed miss rates in Section 4.1 | Sections 4.1 and 6.3, Figure 3 | Correct |
| Costs do not fall as β rises | follows from N^β | True, but we did not find it stated in the paper |
| Other organizational responses are excluded | `ownership.tex:223-261` | Partly; Section 6.5 varies the routing, as the extension acknowledges elsewhere |

The proposition, section and appendix numbers it cites also match the current papers.
