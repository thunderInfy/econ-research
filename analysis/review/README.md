# When do two owners save hours?

The Econ Office

At 50,000 jobs a firm with one developer type (pure) flags 1% of
exceptions. If all $N$ sites read each flagged case, splitting output
equally between two firms saves 31.16% of total hours. If $N^{3/4}$
sites read it, the split costs an extra 0.25%. With $\sqrt N$ sites
it costs an extra 12.74%. Each firm chooses its own site count and
library. With both types (mixed), the split costs extra at every
volume tested.
[Figure](premium.pdf) and [results](results.csv).

We measure $2F(Q/2)-F(Q)$ and divide by the **total** one-owner bill for
the percentage. A negative value rules out single ownership. A positive
value leaves other partitions open. The strongest assumption is that the
firm boundary dictates who reviews. An owner able to isolate teams while
sharing software could avoid this tradeoff. These are illustrative fixed
outputs. For the equilibrium question see Imas, Koh and Legg (2026).

## How many sites review each flagged case?

Delivery takes $\tau=1/20$ hour per job in both panels. The right panel
holds the flagged fraction at $\epsilon=1/100$ and varies the number of
sites $N^\beta$ that review a flagged case. The entries below give the
percentage change in total hours for pure teams.

| Jobs | $\beta=1/2$ | $\beta=3/4$ | $\beta=1$ |
| ---: | ---: | ---: | ---: |
| 5,000 | +17.95% | +11.80% | −7.85% |
| 50,000 | +12.74% | +0.25% | −31.16% |
| 500,000 | +7.74% | −9.67% | −43.61% |

At $\beta=3/4$ the split adds 37.01 hours at 50,000 jobs and saves
234.68 hours at the next plotted point, 66,676 jobs. At 500,000 jobs
the saving reaches 17,658.64 hours. One owner runs 18,341 sites and
each half runs 9,022. A site's share of total output is $1/18341$
under one owner and $1/(2\cdot9022)$ after the split.

## When all sites review flagged cases

The left panel holds $\beta=1$ and $\epsilon=1/100$ fixed and compares
technologies. The other flag rates below use the same $\beta$.

| Technology | Flagged fraction | Jobs | One owner | Two owners | Change in hours | Change in % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Pure | 0 | 1,000 | 402.75 | 492.08 | +89.33 | +22.18 |
| Mixed | 0 | 1,000 | 97.12 | 118.95 | +21.83 | +22.48 |
| Pure | 1% | 2,000 | 1,118.57 | 1,140.49 | +21.92 | +1.96 |
| Pure | 1% | 5,000 | 3,062.31 | 2,821.85 | −240.46 | −7.85 |
| Mixed | 1% | 5,000 | 354.78 | 398.97 | +44.20 | +12.46 |
| Pure | 5% | 1,000 | 1,467.56 | 1,231.12 | −236.45 | −16.11 |
| Mixed | 5% | 1,000 | 101.60 | 123.54 | +21.94 | +21.60 |

At exactly $\epsilon=1/100$, the pure
change is +0.056428837 hours at $Q=2422$ and −0.001117884 at $Q=2423$
(each half supplies 1211.5). At $\epsilon=1/20$ it changes sign from 268 to 269
jobs. These bracket local reversals. We do not establish a unique crossing.
At zero delivery time the pure split at 5,000 jobs and 1% still saves 5.15%.

Each owner optimizes its own library and integer site count. At 5,000 pure
jobs and 1% review, one owner runs 270 sites. Two owners run 170 each.
Even with duplication, their shallower libraries together save 256.61
development hours. They save another 151.95 reviewing other sites' exceptions
and spend 168.10 more on installation, processing and local reviews.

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
from every local operator. The firm flags a fraction $\epsilon$ of each
site's exceptions. A flagged case reaches $N^\beta$ sites on average,
including its source. We rotate the extra reviews uniformly across the
other sites in the firm. Every operator at a receiving site spends half
an hour on the case. The exponent controls how many sites receive a
report. Every operator still reviews every local exception. Each operator
supplies one hour and divides the time left after reviews among the other
duties. Staffing is divisible. Developers never review.

For development hours $z_d$ on task $d$, write $x_d=1+2z_d$. Processing
takes $h=(x_1^{-2}+x_2^{-a})/2$ hours per job with $a=1/2$ pure or $2$
mixed. For $N>1$, the fraction of exceptions from any other site that
reach a given site is $w_N=\epsilon(N^\beta-1)/(N-1)$. Set $w_1=0$.
At firm volume $B$, a site supplying $q$ needs
$(1+q(\tau+h))/(1-w_N Bh-(1-w_N)qh)$ operators. This is strictly convex
in feasible $q$ for $w_N<1$ (affine at one), so equal loads suffice.
Then $r_N=(1-\epsilon)/N+\epsilon N^{\beta-1}$, $t=Bh$ and $D=1-r_Nt>0$.
With one site $r_1=1$. At $\beta=0$ only local reviews remain.

$$F(B)=\min \left[z_1+z_2+(N+\tau B+t)/D\right].$$

For fixed total development, equalize funded marginal reductions in $h$.
Writing $s=x_1$, mixed has $x_2=s$. Pure has
$\sqrt{x_2}=\max(1,s/\sqrt[3]{4})$, including the unfunded weak task.
For both technologies the minimum rate $H(z_1+z_2)$ satisfies
$-H'=2/s^3$. At fixed integer $N\ge1$ bisect for the smallest feasible $s\ge1$ satisfying

$$s^3D^2\ge 2B[1+r_N(N+\tau B)].$$

## Bounding hours and choosing sites

For $\beta=1/2$ or $3/4$, take the integer square root of $NS^2$ or
two successive integer square roots of $N^3S^4$, respectively. The
result is $\lfloor S N^\beta\rfloor$. Dividing by $S$ gives the lower
bound. Add $1/S$ for the upper bound unless the root is exact. This
brackets $r_N$ by rationals. At $\beta=0,1$ the rate is exact.

The left side of the depth condition increases above the pole.
Increasing $r_N$ lowers $D$ and raises the right side. Increasing the
cube root in the pure formula raises $h$ weakly at fixed $s$. Bisect
with both roots rounded down for the left endpoint of the depth
bracket and both rounded up for the right. Bound development below at
the left depth with the upper cube root. Staffing increases in $h$
and $r_N$, so bound it below at the right depth with both roots rounded
down. The right depth with both roots rounded up gives a feasible bill
even at the upper review rate. We use that bill for the reported hours.

In log task depths $\log x_d$ and $\log N$, the region $r_Nt<1$ is convex
since $r_Nt$ is a sum of exponentials of affine functions with positive weights.
Expanding $1/D$ gives positive exponentials of affine terms plus a constant.
The separate $x_d/2$ and $N$ terms ensure strict convexity, preserved by
minimizing over log depths. Installation bounds counts on any sublevel.
Doubling then binary search finds the first rising adjacent pair, with
depths reoptimized. If adjacent bills overlap we increase $S$ from
$10^{24}$ to $10^{48}$ then $10^{96}$ and recompute the root and depth
bounds. Unresolved counts or overlapping ownership bills raise errors.
Each reported firm minimum lies within $10^{-16}$ hour before CSV rounding.
At $\beta=1$ every neighbor loses by over 0.00011 hour (closest at 407
versus 406 sites for 7,000 pure jobs without cross-site reviews).
At the two intermediate exponents the smallest gap exceeds 0.0000019
hour (4,422 versus 4,421 sites at 118,569 pure jobs and $\beta=3/4$).

## Reproduce from the repository root

```sh
uv run --no-project python -B analysis/review/review.py
uv run --no-project python -B -m unittest discover -s analysis/review -v
uv run --no-project --with matplotlib==3.11.2 python -B analysis/review/plot.py
cp analysis/review/premium.pdf papers/ai-teams/figures/premium.pdf
```

All 258 rows come from this model. The CSV records the flagged fraction
as `e` and the exponent as `beta`. The right panel uses 17 log-spaced
outputs rounded to whole jobs from 5,000 through 500,000. The CSV gives
both technologies on that grid and includes zero delivery time at
selected volumes. CSV suffixes `one` and `two` give market
totals, `each` gives one of two firms and `remote` counts cross-site review
hours at the upper bound on review breadth. Changes use unrounded bills.

The standard-library tests regenerate every field, check both neighboring
counts and reconstruct staff hours. They check the root bounds by raising
them to integer powers and force refinement on either side of a one-site
to two-site switch. An independent search varies both task budgets directly
using the fraction of reports from each other site. We also check the mixed
2,000-job split against the [inheritance benchmarks](../inheritance/README.md).
Tested with Python 3.12.15.
