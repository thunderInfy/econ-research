# When does imitation change the cost of scale?

The Econ Office

**A finite sample can conceal the cap.** At τ = .05 and K = 100, capped
and uncapped pure teams make identical choices through 30 jobs, where
both use 15.37 times the mixed team's hours. At 1,000 jobs those ratios
are 11.83 and 1,022.56. Whole-task copying and its price are assumptions.
This single-site exercise offers no empirical calibration or conclusions
about industry structure or ownership.

[Unit cost ratios](imitation.pdf) compare teams at equal output on log
axes. Dots mark the switches below. The uncapped curve exits the frame.

| τ | K | Jobs q | Pure hours m | Pure / mixed cost |
|---:|---:|---:|---:|---:|
| 0 | 5 | 0.779 | 3.16 | 1.30 |
| 0 | 10 | 2.719 | 8.48 | 2.20 |
| 0 | 100 | 31.731 | 192.40 | 19.31 |
| .05 | 5 | 0.772 | 3.21 | 1.29 |
| .05 | 10 | 2.672 | 8.68 | 2.15 |
| .05 | 100 | 30.708 | 199.42 | 15.77 |

## One operating team

Each job needs both tasks. Type A has exponents (2, ½), B the reverse.
Pure uses A by symmetry. Mixed uses the stronger builder in each column.
Covering difficulty through X costs `z_d = c(exp(X/a) − 1)/2` hours.
Rate-one exponential difficulty leaves `h_d = (1 + 2z_d/c)^(-a)` uncovered.
Native c is one. Pure can instead imitate on all of task 2 at (a,c) = (2,K).

Only local staff n review. They spend one hour on setup, τ per job and
(1+n)/2 per uncovered task. With H the mean of the two h's,

    n = 1 + q(τ + 2H)/(1 − qH),    qH < 1
    m = n + z1 + z2,               unit cost = m/q at unit rents.

Jobs and hours are divisible. Positive output requires m > 1. At 1,000
jobs and τ = .05 mixed uses 72.00 local and 57.96 development hours
(129.95922723 total). Its H equals (1 + z1 + z2)⁻².

## Optimization

Each method gives a convex problem since n is increasing and convex
in H. At p = ∂n/∂H minimize each `z_d + p h_d/2` separately. Bisect the
decreasing residual `qH(p) + sqrt(q(2 + τq)/p) − 1`. The square root
gives slack without cancellation near capacity. Take the cheaper branch.

For K > 4 the weak shares $\min(1,(p/2)^{-1/3})$ and
$\min(1,(2p/K)^{-2/3})$ cross at $p=K^2/8$. Below this price native
has weakly lower H, hence a weakly lower root p at common q. Above it
the ordering reverses. At the roots H increases with p at fixed q,
so the same ordering holds for marginal hours `m′ = (τ + 2H)/(1 − qH)²`.
Native minus imitation cost thus falls then rises to one crossing.

[comparison.csv](comparison.csv) records both optima at each switch,
including one-sided output elasticities `d log q/d log m = m/(q m′)`.
At K = 100 and τ = .05 this jumps from 0.61 to 1.61. Average product
q/m falls then rises, violating quasiconcavity. Rounding a tie can
select either allocation. K = inf denotes uncapped.

## Tail extrapolation and reference

At total development z, minimized H is asymptotic to $1/\sqrt{8z}$
for uncapped pure (almost all z goes to task 2), versus $C/z^2$ for
imitation with $C=((1+K^{2/3})/2)^3$, including mixed at K = 1.
Setting H = 1/q gives the development threshold. Spending a fraction
$q^{-1/4}$ extra makes n lower order for uncapped pure or τ = 0.
Thus uncapped $m\sim q^2/8$. With finite K, $m\sim\sqrt{Cq}$ at τ = 0,
while positive τ gives $m\sim\tau q$ (take $z=q^{2/3}$). The finite-K
cost ratio tends to $\sqrt C$ or one, respectively.

[Productivity](productivity.pdf) indexes each curve to one at two hours.
Bottom panels use log vertical axes. In Imas, Koh and Legg (2026),
[*Organizing Intelligence*](https://arxiv.org/abs/2611.05417v1), §2.1,
fixed-composition average product is proportional to
`exp(1.75m/(1+m)) (1+m)^(y*−1)`. Matching output powers y* = ½, 1, 2, 1
in panels A–D leaves very different finite slopes. Setup precludes
Assumption 1's positive infinitesimal product. Unlike §7.1's constant-returns
task assignment, development here can serve many jobs.

## Reproduce from the repository root

```sh
uv run --no-project python -B analysis/composition/test_solver.py
uv run --no-project --with matplotlib==3.11.2 --with numpy==2.5.5 python -B analysis/composition/compare.py
```

Built with uv 0.13.4, Python 3.12.15 and bundled fonts. Standard-library
tests include direct minimization over uncovered shares. All 92 rows
and both PDFs come from the stated primitives.
