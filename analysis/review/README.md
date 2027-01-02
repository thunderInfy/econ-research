# Review across sites and firm counts

The Econ Office

Run all commands from the repository root. We used uv 0.13.4 and
Python 3.12.15, with Matplotlib 3.11.2 for plotting. The calculations
and tests use only the standard library.

## Figure 3. When do two firms save hours?

Firms share software internally. Each flag reaches the home site, and
the other recipients rotate uniformly among the firm's remaining sites.
The pure benchmark excludes imitation.

At 50,000 jobs a firm with one developer type (pure) flags 1% of
exceptions. If all $N$ sites read each flagged exception, splitting output
equally between two firms saves 31.16% of total hours. If $N^{3/4}$
sites read it, the split costs an extra 0.25%. With $\sqrt N$ sites
it costs an extra 12.74%. Each firm chooses its own site count and
library. With both types (mixed), the split costs extra at every
volume tested.

Let $F(Q)$ be one firm's minimum paid hours for $Q$ jobs. [Figure 3](premium.pdf)
reports the split premium $2F(Q/2)-F(Q)$ as a percentage of the full
one-firm bill $F(Q)$. A negative value rules out single ownership. A positive
value leaves other partitions open. The strongest assumption is that the
firm boundary dictates who reviews. A firm able to isolate teams while
sharing software could avoid this tradeoff. These are illustrative fixed
outputs. For the equilibrium question see Imas, Koh and Legg (2026).

Run [`review.py`](review.py) to regenerate [results.csv](results.csv),
then run the tests and draw Figure 3 with [`plot.py`](plot.py).

```sh
uv run --no-project python -B analysis/review/review.py
uv run --no-project python -B -m unittest discover -s analysis/review -v
uv run --no-project --with matplotlib==3.11.2 python -B analysis/review/plot.py
cp analysis/review/premium.pdf papers/ai-teams/figures/premium.pdf
```

## Figure 4. Limiting firm counts

[Figure 4](counts.pdf) uses pure invoice teams with task exponents
$(1/2,2)$, internal sharing, uniform rotation and no imitation. Firms
flag $\epsilon=.01$ of exceptions and delivery takes $\tau=.05$ hours
per invoice. Each flag reaches $N^\beta$ sites on average, including home.

As $\delta=\beta-1/2$ falls to zero and market output $Q$ grows without
bound, the horizontal axis gives $s=\lim\delta^2Q$ in scaled invoices
per period. [`counts.py`](counts.py) uses `benchmark` in
[`crossover.py`](crossover.py) to compute Proposition 4's limiting
cutoffs. At each $s_k$ the open circles mark the two possible firm
counts, $k$ and $k+1$. The limit leaves the winner unresolved.
The diamond lies strictly inside the
three-firm interval, $s_2<2s_1\approx812{,}685<s_3$. The plot ends at
$1{,}500{,}000$, inside the five-firm interval and before $s_5$.

Regenerate the diagram and copy it into the paper's figures folder.

```sh
uv run --no-project --with matplotlib==3.11.2 python -B analysis/review/counts.py
cp analysis/review/counts.pdf papers/ai-teams/figures/counts.pdf
```

### Finite bills for one to four equal firms

Under the same assumptions, [magnitudes.csv](magnitudes.csv) compares
$k=1,2,3,4$ equal firms in each of two markets. Both use
$\delta^2Q=800{,}000$, below the diamond in Figure 4. At $\beta=.51$
and 8 billion invoices, four firms save 10.537261 hours per million
invoices relative to three. At $\beta=.5001$ and 80 trillion invoices,
four firms cost 0.095019 extra hours per million.

At fixed scaled output, changing $\beta$ changes both the reach of
flags and the load $Q/k$ per firm. Narrower reporting outweighs the
loss of scale from adding a fourth firm only in the first market.
The finite calculations omit unequal shares and counts above four,
so they cannot establish a global minimum. One volume per exponent
also leaves the crossover location open.

Each firm handles $Q/k$ divisible invoices. Write $T_k=kF_\beta(Q/k)$
for the full market bill in paid hours per period, including delivery.
The CSV gives sites per firm and
$T_k/Q$ hours per invoice. For $D_k=T_k-T_3$, the last three columns
give $10^6D_k/Q$ hours per million invoices, $100D_k/T_3$ percent of
the full three-firm bill and $D_k$ total hours. Positive changes cost
hours and negative changes save them. All changes use unrounded bills.
Figure 3 uses the one-firm bill as its denominator.

[`magnitudes.py`](magnitudes.py) uses an approximate 60-digit `Decimal` search
to propose integer site counts. It then uses exact fractions for $Q/k$,
including thirds, and reoptimizes development at each proposed count
and both neighbors. Rational bounds certify the winning integer count
for each load, the signs and the displayed rounding.

Verify all eight saved rows with Python optimizations enabled. The
optional second command replaces the CSV and checks it again.

```sh
uv run --no-project python -B -O analysis/review/magnitudes.py
uv run --no-project python -B analysis/review/magnitudes.py --write
```

## How many sites review each flagged exception?

Delivery takes $\tau=1/20$ hour per invoice in both panels of Figure 3. The right panel
holds the flagged fraction at $\epsilon=1/100$ and varies the number of
sites $N^\beta$ that review a flagged exception. The entries below give the
percentage change in total hours for pure teams.

| Jobs | $\beta=1/2$ | $\beta=3/4$ | $\beta=1$ |
| ---: | ---: | ---: | ---: |
| 5,000 | +17.95% | +11.80% | −7.85% |
| 50,000 | +12.74% | +0.25% | −31.16% |
| 500,000 | +7.74% | −9.67% | −43.61% |

At $\beta=3/4$ the split adds 37.01 hours at 50,000 jobs and saves
234.68 hours at the next plotted point, 66,676 jobs. At 500,000 jobs
the saving reaches 17,658.64 hours. One firm runs 18,341 sites and
each half runs 9,022. A site's share of total output is $1/18341$
under one firm and $1/(2\cdot9022)$ after the split.

## Seven local reversals for pure teams

The [crossover brackets](crossovers.csv) narrow the reversal at
$\beta=.75$ to about 52,560 jobs and give six more examples down to
$\beta=.50001$. We use Sections 6–7 and Appendices F–G and H.4 of
*Specialization, Coordination, and the Size of AI Firms*.
Each firm shares software internally, without imitation. Review reaches
$N^\beta$ sites on average, including home, with uniform rotation,
$\epsilon=.01$ and $\tau=.05$. Output is divisible and site counts are
positive integers. All seven rows are model calculations.

Write $f_\beta(B)=F_\beta(B)/B$ for one firm's minimum hours per job.
In each row, $\Delta_\beta(Q)=f_\beta(Q/2)-f_\beta(Q)$ is positive at
`Q_lo` and negative at `Q_hi`.
Thus splitting equally costs hours at the lower endpoint and saves
hours at the upper one. Continuity gives a zero in between. The checks
do not identify a first or unique crossing or rank other partitions.

Both endpoints have the same optimal counts for the full firm
(`sites_one`) and **each** half (`sites_each`). The scaled columns give
$(\beta-1/2)^2 Q$ exactly. Read the outputs and scales as decimal strings.
Binary double precision can collapse the endpoints into one number.
The last two columns give $\Delta_\beta$ in hours per job to 14 significant
digits, with rounding checked against rational bounds.

### Reproduce the brackets

The first command verifies the saved CSV. The second searches from
scratch and replaces it.

```sh
uv run --no-project python -B -O analysis/review/crossover.py
uv run --no-project python -B analysis/review/crossover.py --search
```

The 60-digit decimal search starts at $Q=10$, scans by factors of ten
and bisects to adjacent 18-digit outputs. At fixed count set
$j=\sqrt[3]4$, $u=\sqrt{x_2}$ and $v=\sqrt u$. For the interior solution
$x_1=ju$, Newton's method solves

$$v^4-av^2-gv-aj/4=0,\qquad a=Br_N/2,\quad g=\sqrt{B[1+r_N(N+\tau B)]/2}.$$

We check $u>1$ and $D>0$. The sign of the optimized bill's derivative
in $\log N$ is the sign of $ND+(N+\tau B+t)t\,dr_N/d\log N$.
Doubling counts then bisecting brackets the continuous optimum.
We compare the two integer bills and pass candidate counts to a separate
rational check. The search makes no monotonicity assumption about
$\Delta_\beta$ across decades.

At each endpoint the check uses `review.fixed` to reoptimize depths for
both firm sizes at the proposed count and each immediate neighbor.
Strict convexity in log count after optimizing depths (below) makes
these comparisons sufficient. For all 84 bills the unit cost bounds
are less than $10^{-55}$ apart. Each winner's upper bound falls below
both neighboring lower bounds. Subtracting opposite bounds on unit
costs certifies both signs. These tests remain active under `-O`.

For fractional powers with denominators up to 10,000,000, use a grid of
$1/M$ with $M=10^{64}$ and bracket $\beta$ by rounding $2^{213}\beta$
down and up to integers and dividing by $2^{213}$. Read each numerator's
213 bits from low to high, starting with exponent zero and value one.
For bit $b$, replace the exponent $p$ by $(p+b)/2$ and the value $w$
by $\sqrt{wN^b}$. This gives the desired dyadic exponent after the last
bit. For $w=j/M$, use the integer square root of $jMN^b$ divided by
$M$ on the lower path and add one grid unit on the upper path. Both
steps preserve the bounds by monotonicity.

### A comparison near one half

For the pure example in Appendix H.6, solve the limiting first-order condition
$(2-3S)\epsilon c\sqrt{1-S}=\tau S^2$ on $(0,2/3)$ by bisection,
with $c=1/\sqrt8$ and $j=\sqrt[3]4$. Set $D_0=1-S$,
$x=\epsilon c/(S\sqrt{D_0})$, $y=xD_0$ and $A=2x$.
Here $R$ is the coefficient of $B^{-1/2}$ in unit cost at $\beta=1/2$.
The paper uses $R(Q)$ for market hours above delivery.

$$R=V_v(0)+V_r(0)=\frac{c}{\sqrt{x}D_0}
+A\frac{1-\epsilon}{\epsilon\sqrt y}+\frac{jx+Aj^{-2}}{\sqrt{2x}},
\qquad C_*=\left(\frac{(\sqrt2-1)R}{A\log 2}\right)^2.$$

The 60-digit calculation gives $C_*\approx406342.50342383058$.
At both endpoints, $C_*/(\beta-.5)^2$ overstates output by 53.74%
at $\beta=.51$ and 0.08% at $\beta=.50001$ after rounding.
The certificates in `crossovers.csv` establish signs for equal splits.
Appendix G proves the joint limit separately.

## When does one more equal firm save hours?

Keep the pure $(1/2,2)$ benchmark with $\epsilon=.01$ and $\tau=.05$.
Dividing $Q$ equally among $k$ firms gives market hours per job of
$kF_\beta(Q/k)/Q=f_\beta(Q/k)$.
The [eight brackets](adjacent.csv) each give a local reversal of

$$\Delta_{\beta,k}(Q)=f_\beta(Q/(k+1))-f_\beta(Q/k).$$

At the lower endpoint, $k+1$ equal firms cost more hours than $k$.
At the upper endpoint they save hours. Both endpoints of each scaled
bracket $(\beta-.5)^2Q$ round to the same integer.

| Firms | $\beta=.5001$ | $\beta=.5000001$ | Limit $s_k$ |
| --- | ---: | ---: | ---: |
| 1 vs 2 | 403,640 | 406,338 | 406,343 |
| 2 vs 3 | 694,545 | 699,186 | 699,193 |
| 3 vs 4 | 980,568 | 987,119 | 987,129 |
| 4 vs 5 | 1,265,039 | 1,273,490 | 1,273,503 |

Each finite bracket compares just two equal allocations and establishes
neither global optimality nor a first or unique crossing.

### Limiting cutoffs

Let $\delta=\beta-1/2\downarrow0$ with $\delta^2 Q\to s>0$ finite.
Using $A,R$ from the critical first-order condition above, Appendix G.2
gives the slope of relaxed unit cost in $\log B$ as
$(A+o(1))\delta-(R/2+o(1))B^{-1/2}$. For fixed $k$, integrate from
$Q/k$ down to $Q/(k+1)$. Rounding the site count costs $O(B^{-2})$
per job, hence $o(\delta)$ at either endpoint. This gives

$$\frac{\Delta_{\beta,k}(Q)}{\delta}\longrightarrow
-A\log(1+1/k)+\frac{R}{\sqrt s}(\sqrt{k+1}-\sqrt k).$$

The limit changes from positive to negative at

$$s_k=\left[\frac{R}{A}\frac{\sqrt{k+1}-\sqrt k}{\log(1+1/k)}\right]^2,
\qquad s_1=C_*.$$

Proposition 4 allows all partitions as $Q\to\infty$ and $\delta\downarrow0$
with $\delta^2 Q\to s<\infty$. With $s_0=0$, every minimum eventually has
one firm at $s=0$, $k$ firms for $s_{k-1}<s<s_k$, and either $k$ or $k+1$
at $s=s_k$ for $k\ge1$, with shares approaching equality for the realized count.

### Reproduce the eight adjacent brackets

Verify the saved rows or rerun the search and replace only `adjacent.csv`.

```sh
uv run --no-project python -B -O analysis/review/crossover.py --adjacent
uv run --no-project python -B analysis/review/crossover.py --adjacent --search
```

The search bisects to adjacent 23-digit outputs. At each
endpoint we convert $Q$ to a fraction before dividing, so even $Q/3$
is exact. We reoptimize development separately for each firm size at
the proposed integer site count and both neighbors. In all eight rows
the same pair of counts wins at both endpoints. `sites_k` and `sites_k_plus_1`
are sites **per firm**. The 96 unit cost enclosures each have width
below $10^{-55}$. The last two columns give the certified differences
in hours per job to 14 significant digits. At $\beta=.5001$ the first
bracket lies inside the earlier one for equal halves, with the same
counts.

## When all sites review flagged exceptions

The left panel of Figure 3 holds $\beta=1$ and $\epsilon=1/100$ fixed and compares
technologies. The other flag rates below use the same $\beta$.

| Technology | Flagged fraction | Jobs | One firm | Two firms | Change in hours | Change in % |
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

Each firm optimizes its own library and integer site count. At 5,000 pure
jobs and 1% review, one firm runs 270 sites. Two firms run 170 each.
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

## Bounding hours and choosing sites for `results.csv`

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

## Figure 3 data and tests

All 258 rows in `results.csv` come from this model. The CSV records the flagged fraction
as `e` and the exponent as `beta`. The right panel uses 17 log-spaced
outputs rounded to whole jobs from 5,000 through 500,000. The CSV gives
both technologies on that grid and includes zero delivery time at
selected volumes. CSV suffixes `one` and `two` give market
totals, `each` gives one of two firms and `remote` counts cross-site review
hours at the upper bound on review breadth. Changes use unrounded bills.

The tests in `test_review.py` regenerate every field of `results.csv`, check both neighboring
counts and reconstruct staff hours. They check the root bounds by raising
them to integer powers and force refinement on either side of a one-site
to two-site switch. An independent search varies both task budgets directly
using the fraction of reports from each other site. We also check the mixed
2,000-job split against the [inheritance benchmarks](../inheritance/README.md).

## How fast do repeated reviews stop finding flaws?

[`discovery.py`](discovery.py) reads public records of which review found
which flaw. It computes $s(k)$, the share of known flaws that $k$ reviews
miss, averaged over all sets of $k$ reviews, and fits four distributions of
the chance $p$ that one review finds a flaw: one common $p$, a beta, and each
of these with a mass at $p=0$. It also fits distributions on a grid with no
functional form, compares repeats of one reviewer with different reviewers,
and computes the samples a new study would need. Results and their limits are
in [`notes/review-data.md`](../../notes/review-data.md).

```sh
python3 -I analysis/review/discovery.py --write
python3 -I -B -m unittest discover -s analysis/review -p test_discovery.py
```

The first command takes about 45 seconds on four processors and rewrites
[discovery.json](discovery.json). Intervals are 95% percentile intervals from
400 draws of whole clusters (pull requests, projects or tasks). The tests
recompute the point estimates and the sources' published totals, but not the
bootstrap intervals or the simulated power.

### Data

[`detections.py`](detections.py) downloads the sources at fixed commits and
reduces them to the three files below. It needs `pdftotext`. We downloaded
them on 2 January 2027. `DIR` must be new or empty.

```sh
python3 -I analysis/review/detections.py fetch DIR
python3 -I analysis/review/detections.py build DIR
```

[detections.csv](detections.csv) has one row per flaw and reviewer. `runs`
has one character per review: 1 found, 0 not found, `.` not scored. `list`
says whether the list of flaws was made without these reviews (`external`) or
partly from them (`union`). [tallies.csv](tallies.csv) counts the flaws that
`found` of `reviews` reviews reported. [yields.csv](yields.csv) gives the
defects found by each human inspector.

| `dataset` | Source | Licence | What we changed |
| --- | --- | --- | --- |
| `validation`, `martian` | Tuhin Kanti Sharma, [tuhinkanti/papers](https://github.com/tuhinkanti/papers), `cost-of-a-bug/followups/haiku-ten-pass`, commit `7cce3ee` (28 December 2026) | data CC BY 4.0 | hits per pass turned into one row per label; labels never hit added as zeros |
| `merged` | Mohammad Hijjawi, [what-gets-past-review](https://github.com/MohammadHijjawi97/what-gets-past-review), study 2, commit `5e934f6` (30 December 2026) | MIT | the source's `same_bug` decisions reshaped |
| `patches-wrong`, `patches-correct` | the same repository, study 1, which uses data from [trustmybot/research-artifacts](https://github.com/trustmybot/research-artifacts) | MIT (both) | a `fail` verdict counts as found, a blank one as not found |
| `cross-planted`, `cross-real` | lploc94, [cross-review-bench](https://github.com/lploc94/cross-review-bench), commit `4f3def6` (26 October 2026) | results CC BY 4.0 | `bugs_found` reshaped; bugs marked `pooled` put in the `union` list |
| `firmware-real`, `firmware-false` | Ecro, [harness-bench](https://github.com/Ecro/harness-bench), commit `aac47f8` (23 August 2026) | data CC BY 4.0 | counts per group of findings only |
| `inspection` | P. Runeson and C. Wohlin (1998), [An experimental evaluation of an experience-based capture-recapture method in software code inspections](https://www.wohlin.eu/esem98.pdf), Tables 12 to 16 | copyright, no open licence | counts only; we do not redistribute the tables |

MIT notices for the reshaped records: Copyright (c) 2026 Mohammad Hijjawi;
Copyright (c) 2026 Trust My Bot. Permission is hereby granted, free of charge,
to any person obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following
conditions: The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software. THE SOFTWARE
IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A
PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
