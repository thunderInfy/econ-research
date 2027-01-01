# Who can inherit the library?

The Econ Office

Start with [full inheritance at 2,000 invoices](ownership.pdf). With three minutes of
delivery per invoice, **one firm runs 14 sites** at 164.86 hours per period.
One site would take 223.44. Open copying lets two independent firms take
seven sites each at no extra cost. If sharing stops at the firm boundary,
each firm builds a shallower library and runs ten sites. Together they
spend 29.39 more hours (17.82%). With zero delivery time the penalty is
smaller in hours (24.20) but larger as a share of the bill (57.83%).

[Efficient team counts](teams.pdf) show why a finite sample can mislead.
With zero delivery time, repeating 0.01% of each layer matches full
inheritance at every sampled output through a million jobs (47 teams
there, 0.31% more hours). With three minutes, the counts already differ
at 10,000 jobs (32 versus 33). At a million the internal split costs
559.64 hours under full inheritance, only 1.09% of total hours.
These are illustrative cost minima at fixed output. There is no empirical
calibration or equilibrium prediction. For the equilibrium question see
Imas, Koh and Legg (2026), Proposition 3.

## What the calculations measure

Each team spends $A=1$ hour on installation. At depth $z=t-1$, a fraction $1/t^2$
of its $q$ divisible jobs need an extra hour and an hour from every local
staff unit ($a=2$). Each unit supplies one hour. Staffing solves
$n=1+\tau q+(1+n)q/t^2$ and requires $q<t^2$. Developers skip reviews.
Teams repeat fraction $\rho$ of each nested layer. A sharing group pays
$(1-\rho)\max z_i+\rho\sum z_i$ for development.

In [results.csv](results.csv), staff and depth are per team. Development,
delivery floor $\tau Q$, excess above it and total hours cover the market.
The ownership plot calls these teams sites and the floor delivery. Its
operating hours above delivery are the excess minus development.
Each team supplies $1/K$ of output. Share codes apply to whole teams.

* `one` means a single firm. Internal sharing with positive common work
  requires this, since merging saves duplicate work or upgrades a team for free.
* `partitions` permits every grouping into firm shares $k_i/K$ for positive
  integers summing to $K$. This applies to open copying and in principle
  to scratch builds, where only one team wins. Adaptation rows allow open
  transfer of the common part.
* `halves` imposes two firms with equal output. Added hours and percentages
  use the unconstrained optimum under the same rule, dividing by **total**
  hours. Internal cost is twice the optimum at $Q/2$. With open copying,
  at any common depth each half independently minimizes identical local
  costs, so an even total always attains the constrained minimum. At a
  floor of 0.01 hour and 2,000 jobs, nine teams become ten under open
  copying. The split adds 0.0030 hours with open copying and 25.32
  hours with internal sharing.

The strongest assumption is that outside copying can reproduce the entire
library without adding reviews or negotiating access. The model leaves
financing and enforcement open.

## Why the search is global

For $x=t^2$ and fixed $w=q/x$, staffing is affine in $x$. Merge any
zero-depth team into another by adding their $x$ and loads. The saved
installation covers the depth increase. The new $w$ is a weighted mean,
so convexity of $w/(1-w)$ and $w^2/(1-w)$ strictly cuts the combined
exception bill. With positive depths and $\rho>0$, varying any two distinct
depth groups' $x$ in opposite directions at fixed $w_i,Q$ gives strictly
concave development and affine staffing. Thus a global minimum has equal
depths. At $\rho=0$ any shallower team can upgrade for free. Strictly convex
staffing in load then equalizes outputs.

For $q=Q/K$, $d=1+\rho(K-1)$ and $b=(\tau Q+2K)q$, minimize excess hours

$$R=K+d(t-1)+b/(t^2-q),\qquad t\ge1,\quad t^2>q.$$

The pole term expands geometrically in $q/t^2$, giving positive
exponentials in $(\log K,\log t)$ with independent slopes. Strict convexity
survives minimizing over log depth. Doubling then binary search locates
the first nondecreasing adjacent comparison, including on the even grid.
There is no count cutoff or asymptotic substitution. An odd open split
could tie only if both neighboring even totals won at the same depth.
At positive depth this is impossible since the left side of the depth
equation below increases with count and the right side never increases.
At zero depth any firm with multiple teams can merge two as above.

At each count bisect $d(t^2-q)^2=2bt$ above the pole, respecting $t\ge1$.
Rounding depth up by at most $2^{-72}$ raises hours by at most $d2^{-72}$.
Compare rational bounds, refining overlaps. For interior ties use the
discriminant of $(R+d-K-dt)(t^2-q)-b$ in $t$. Above $R+d-K>d\sqrt q$
there is always one negative root below the negative pole. The two feasible
roots meet only at the minimum, a simple discriminant zero. A polynomial
gcd detects shared minima. Retain both counts in a tie. None occurred here.

For comparison, repeating a tenth with no floor gives eight teams even at
a billion jobs. Eventually nine win. Feasibility implies $R>d\sqrt{Q/K}$,
and $d/\sqrt K$ has a strict integer minimum at nine. Taking
$t=\sqrt{Q/9}+Q^{1/4}$ there attains the bound to leading order.

## Reproduce from the repository root

```sh
uv run --no-project python -B analysis/inheritance/experiment.py
uv run --no-project python -B -m unittest discover -s analysis/inheritance -v
uv run --no-project --with matplotlib==3.11.2 python -B analysis/inheritance/figures.py
```

Tested with uv 0.13.4, Python 3.12.15 and Matplotlib 3.11.2 (plotting only).
All data come from the stated model. CSV values round to 13 significant
digits. Only tests use large-output approximations.
