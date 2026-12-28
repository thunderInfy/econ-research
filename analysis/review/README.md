# When do two owners save hours?

The Econ Office

When only one of two developer types is available (pure) and sites share
1% of exceptions for review, splitting output equally costs 21.92 extra
hours at 2,000 jobs and saves 240.46 hours at 5,000. With both types
(mixed), the split costs extra at every volume tested.
[Figure](premium.pdf) and [results](results.csv).

| Technology | Review fraction | Jobs | One owner | Two owners | Change in hours | Change in % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Pure | 0 | 1,000 | 402.75 | 492.08 | +89.33 | +22.18 |
| Mixed | 0 | 1,000 | 97.12 | 118.95 | +21.83 | +22.48 |
| Pure | 1% | 2,000 | 1,118.57 | 1,140.49 | +21.92 | +1.96 |
| Pure | 1% | 5,000 | 3,062.31 | 2,821.85 | −240.46 | −7.85 |
| Mixed | 1% | 5,000 | 354.78 | 398.97 | +44.20 | +12.46 |
| Pure | 5% | 1,000 | 1,467.56 | 1,231.12 | −236.45 | −16.11 |
| Mixed | 5% | 1,000 | 101.60 | 123.54 | +21.94 | +21.60 |

Delivery takes $\tau=1/20$ hour per job. At exactly $e=1/100$, the pure
change is +0.056428837 hours at $Q=2422$ and −0.001117884 at $Q=2423$
(each half supplies 1211.5). At $e=1/20$ it changes sign from 268 to 269
jobs. These bracket local reversals. We do not establish a unique crossing.
At zero delivery time the pure split at 5,000 jobs and 1% still saves 5.15%.

Each owner optimizes its own library and integer site count. At 5,000 pure
jobs and 1% review, one owner runs 270 sites. Two owners run 170 each.
Even with duplication, their shallower libraries together save 256.61
development hours. They save another 151.95 reviewing other sites' exceptions
and spend 168.10 more on installation, processing and local reviews.

We measure $2F(Q/2)-F(Q)$ and divide by the **total** one-owner bill for
the percentage. A negative value rules out single ownership. A positive
value leaves other partitions open. The strongest assumption is that the
firm boundary dictates who reviews. An owner able to isolate teams while
sharing software could avoid this tradeoff. These are illustrative fixed
outputs. For the equilibrium question see Imas, Koh and Legg (2026).

## One firm's minimum

We minimize paid hours per period for a divisible, steady flow of $Q$ jobs.
Every job requires both tasks. On each task the fraction of jobs harder
than $X\ge0$ is $\exp(-X)$. Developer type $j$ covers task $d$ through
$X$ in $(\exp(X/a_{jd})-1)/2$ hours. The two types have task parameters
$(a_{j1},a_{j2})$ of $(2,1/2)$ and $(1/2,2)$. Firms can hire any number
of developers of each available type. In the pure case we label the
available type's strong task first. In the mixed case each type builds
its stronger task.

Each firm builds its own library once per period. Coverage layers are
nested, so the firm pays only the maximum build cost across its sites
for each task. Giving every site both maxima is free, reduces processing
at any lagging site and never adds reviews. Each task beyond the library's
coverage generates a separate exception, even on the same job.

Each site spends one hour installing the library and $\tau$ hours delivering
each job. Each exception takes half an hour to process and half an hour
from every local operator. A fraction $e$ of exceptions also go to every
other site in the firm for half an hour of review per operator. Each operator
supplies one hour and divides the time left after reviews among the other
duties. Staffing is divisible. Developers never review.

For development hours $z_d$ on task $d$, write $x_d=1+2z_d$. Processing
takes $h=(x_1^{-2}+x_2^{-a})/2$ hours per job with $a=1/2$ pure or $2$
mixed. At firm volume $B$, a site supplying $q$ needs
$(1+q(\tau+h))/(1-eBh-(1-e)qh)$ operators. On the feasible interval this
is strictly convex in $q$ for $e<1$ (affine at one), so equal loads suffice.
With $K$ sites, $r=e+(1-e)/K$, $t=Bh$ and $D=1-rt>0$, minimize

$$F(B)=\min \left[z_1+z_2+(K+\tau B+t)/D\right].$$

For fixed total development, equalize funded marginal reductions in $h$.
Writing $s=x_1$, mixed has $x_2=s$. Pure has
$\sqrt{x_2}=\max(1,s/\sqrt[3]{4})$, including the unfunded weak task.
For both technologies the minimum rate $H(z_1+z_2)$ satisfies
$-H'=2/s^3$. At fixed $K$ bisect for the smallest feasible $s\ge1$ satisfying

$$s^3D^2\ge 2B[1+r(K+\tau B)].$$

The left side increases above the pole. Rational bounds on the cube root
bracket the solution since raising the root raises $h$ at fixed $s$.
Lower bounds combine minimum development and minimum staffing over that
bracket. The upper bound uses a feasible allocation.

In log task depths $\log x_d$ and $\log K$, the region $rt<1$ is convex.
Expanding $1/D$ gives positive exponentials of affine terms plus a constant.
The separate $x_d/2$ and $K$ terms ensure strict convexity, preserved by
minimizing over log depths. Installation bounds counts on any sublevel.
Doubling then binary search finds the first rising adjacent pair, with
depths reoptimized. Overlapping bounds trigger refinement from 24 to 48
then 96 decimal places, with unresolved ties reported as errors. On this
grid each minimum is bounded within $10^{-16}$ hour before CSV rounding.
The closest neighbor loses by over 0.00011 hour (407 versus 406 sites
at 7,000 pure jobs without cross-site reviews).

## Reproduce from the repository root

```sh
uv run --no-project python -B analysis/review/review.py
uv run --no-project python -B -m unittest discover -s analysis/review -v
uv run --no-project --with matplotlib==3.11.2 python -B analysis/review/plot.py
```

All data come from this model. CSV suffixes `one` and `two` give market
totals, `each` gives one of two firms and `remote` counts cross-site review
hours. Changes use unrounded bills. Tests check both neighbors, reconstruct
staff hours, search both task budgets directly and check the mixed
2,000-job split against the [inheritance benchmarks](../inheritance/README.md).
Tested with Python 3.12.15.
