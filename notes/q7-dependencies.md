# 7. Who has to spend time on each job?

The Econ Office

## 7a. Required updates and team size

Imas, Koh and Legg (2026) already optimize time allocation in §7.1.
Theorem 3 and Appendix C.1 to C.3 (Theorem 4) relate their task technology
$F^{\mathrm T}$ to a competitive task economy.
A firm's task measures sum to its input measure, and a constant-returns
aggregator combines task outputs. At fixed composition the resulting
average product is constant (Appendix A.4, Lemma 4). Pooling preserves
resource cost and weakly raises output (Lemma 5). The later extension
in §7.1 before Proposition 7 multiplies $F^{\mathrm T}$ by a scale factor
$S(m,\bar y_*)/m$.

Here each accepted job requires time from a specific group of colleagues.
Joining teams can change that group, so a pooled team may be unable to keep
the old assignments. We derive output directly from the hours required.

As in Q5, $m$ identical members each have one hour per period. Jobs have
fixed quality, flows are divisible, and different jobs can be in progress
at once. All requirements are known. For now fix one process with total
setup $a\ge0$ person-hours per period, shared equally. Each job takes
$t>0$ hours from its producer and $b>0$ hours from each required recipient.
These charges exhaust the work on the job. The team can stay inactive
without setup. If $m\le a$ it cannot produce a positive flow.

Write $R_i$ for the set of $d(m)$ distinct members other than $i$ who must
receive updates on every job produced by $i$. Arrows run from producer to
recipient. On the feasible integer size domain $\mathcal M$, require
$0\le d(m)\le m-1$ integral. With $m>a$, put $c=1-a/m$. Given the graph,
the team chooses rates $x_i$ in jobs per period to solve

$$
F(m)=\max_{x_i\ge0}\sum_{i=1}^m x_i
\quad\text{subject to}\quad
t x_i+b\sum_{k:\ i\in R_k}x_k\le c
\quad (i=1,\ldots,m).
$$

This is one budget per person across both roles. The feasible set is
closed, contains zero and lies in $[0,c/t]^m$, so the maximum exists.
Each feasible vector specifies time shares for production and incoming
updates in a steady flow. If updates must follow production, recipients
can process the previous period's work in a pipeline. A deadline for one
job would require additional timing constraints.

**Proposition 7.1.** For every such graph,

$$
p(m)=\frac{F(m)}{m}\le \frac{(1-a/m)_+}{t+b\,d(m)}.
$$

Equality holds if each member also receives updates from exactly $d(m)$
producers. If $d(m)\to\infty$ along an unbounded feasible domain and some
size is productive, average product attains a positive maximum at a finite
size, even on unbalanced graphs. With balanced graphs, fixed degree $d$
and $a>0$, no finite maximizer exists on an unbounded domain.

*Proof.* Summing the constraints counts each job once for its producer
and once per recipient, giving $(t+b\,d(m))\sum_i x_i\le m-a$ for $m>a$.
On a balanced graph $x_i=c/(t+b\,d(m))$ exhausts each budget. Such a
graph exists for every admissible pair $(m,d(m))$. Number members modulo
$m$ and have each producer update the next $d(m)$ members. Each recipient
then hears from the preceding $d(m)$ producers. Opposite arrows are
allowed. For $m=1$ the only degree is zero. With $t=1$ and $d(m)=m-1$
we recover Q5 process by process.

When the degree diverges the bound tends to zero. Beyond some finite
size it falls below the average product of any one fixed productive team.
Maximizing over the remaining finite set suffices, with ties possible.
For constant $d$ the natural domain is $m\ge d+1$. Under balance the
formula increases strictly once $m>a$ if $a>0$ and tends to $1/(t+bd)$
from below. With zero setup every feasible size ties. On a nonempty
bounded domain a maximum always exists, and if all sizes are inactive
they tie at zero.

### One recipient per job

For $m\ge2$ a directed cycle attains $F(m)=mc/(t+b)$ when $m>a$.
Now require every leaf to update the same hub, whose own jobs go to one
designated leaf. Let $h$ be hub production, $L$ total leaf production and
$k=m-1$. Every job uses the hub's time, so

$$
t h+bL\le c
\quad\Longrightarrow\quad
h+L\le \frac{c}{\min\{t,b\}}.
$$

This holds even if most members stop producing. Total throughput stays
bounded as $m$ grows and average product vanishes despite constant outdegree.
Thus this graph also gives a finite maximizing size whenever some size
is productive, by the same finite-set argument.

We can solve the reallocation problem exactly. The leaf budgets allow
$h\le c/b$ and $tL\le kc-bh$. These conditions suffice for the leaves,
since the designated leaf can produce up to $(c-bh)/t$ and each other
leaf up to $c/t$. Thus at $0\le h\le\min\{c/t,c/b\}$ we maximize

$$
h+\min\left\{\frac{c-th}{b},\frac{kc-bh}{t}\right\}.
$$

For $m=2$ this is the cycle. For $m\ge3$ the solution follows from the
two lines.

* If $t\ge b$ and $kb\ge t$, the hub bound $c/b$ is attained with
  $h=0$, $L=c/b$. At $t=b$ any feasible split exhausting the hub ties.
* If $t\ge b$ and $kb<t$, the aggregate bound $mc/(t+b)$ is attained
  by exhausting both constraints. Take
  $h=c(t-kb)/(t^2-b^2)$ and $L=c(kt-b)/(t^2-b^2)$. Both are nonnegative
  and $h\le c/t\le c/b$.
* If $t<b$, the hub constraint implies
  $h+L\le c/b+(1-t/b)h$. Set $h=c/b$ and assign
  $L=c(1-t/b)/b$ to a leaf other than the designated one. This fits
  since $tL\le c$ and attains the bound at the largest feasible $h$.

Thus balance suffices for equality in the hours bound, although a small
unbalanced team can also achieve it. If recipients are freely chosen
subject to the same degree, the cyclic construction always achieves the
bound. No rerouting can improve on it.

### Which processes remain available?

The finite-size argument needs an upper bound on the best feasible
process. For a finite menu of pure processes whose degrees all diverge
and whose recipient costs are fixed and positive, the largest of their
bounds vanishes. Even splitting jobs among them cannot avoid at least
$\min_j\{t_j+b_j d_j(m)\}$ hours per job, which diverges too. For an
infinite menu this last conclusion needs a uniform bound from below
that tends to infinity.

Suppose both Q5 processes can also operate with just one freely chosen
recipient per job at their original setup and recipient costs. At
$m\ge2$ the optimum is

$$
\max_{j\in\{D,S\}}\frac{(1-a_j/m)_+}{1+b_j}.
$$

Each term is attainable on a cycle. All-member updates cost weakly more,
and the aggregate argument in Q5 rules out gains from mixing. Once
positive this envelope increases strictly. In the Q5 illustration it goes
from $3/4$ at size one (no recipients) to $13/16$ at two and keeps rising.
Even adding the option for direct updates alone suffices there. From size
two onward its average product is at least $13/16$, above the best
all-member shared value $81/100$. The two peaks rely on the communication
requirement. If no recipient is needed at all, the lowest setup with
$t=1$ gives $(1-a_D/m)_+$.

## 7b. What limits output and what limits ownership?

**Proposition 7.2.** Suppose each member supplies at most $H<\infty$
hours per period and every feasible plan producing $q$ accepted units
requires at least $\tau q$ aggregate person-hours, with $\tau>0$ uniform
over sizes, compositions, methods and mixtures. Then $F(m)\le Hm/\tau$.
Along any unbounded sequence admitting $F(m)\sim A m^\gamma$ for
$0<A<\infty$, necessarily $\gamma\le1$.

Now fix a repeatable input mix and let $F(n)$ denote maximum integrated
output at each feasible positive integer size $n\in\mathcal M$ for that mix.
Each team must have this same mix. Any restrictions on team sizes from
indivisible types are included in $\mathcal M$.
Assume at least one feasible size, independent production across copies,
additive output, and no scarce complementary inputs. An owner can put
at most $m$ inputs into any integer collection of such teams, paying each
team's own setup. If $V(m)$ is the maximum total output, then

$$
\lim_{m\to\infty}\frac{V(m)}m
=p^*:=\sup_{n\in\mathcal M}\frac{F(n)}n .
$$

*Proof.* The same hours must satisfy $\tau q\le Hm$ for every feasible
plan. This bound survives optimization and rules out a diverging ratio
$F(m)/m$. In the graph model $H=1$ and the producer alone supplies a
floor $t$ if common across methods.

For replication, write the chosen sizes as $n_1,\ldots,n_K$ with
$\sum_\ell n_\ell\le m$. The empty collection is allowed. There are
only finitely many integer partitions up to $m$, so a best one exists.
Every partition yields at most $p^*\sum_\ell n_\ell\le mp^*$, where
$p^*\le H/\tau$. For each fixed feasible $n$, making
$\lfloor m/n\rfloor$ copies leaves fewer than $n$ inputs idle. Counting
even those inputs in the denominator gives

$$
\frac{V(m)}m\ge
\frac{n\lfloor m/n\rfloor}{m}\frac{F(n)}n.
$$

The first factor tends to one. Taking the lower limit first and then the
supremum over $n$ proves the claim, including when no size attains $p^*$.
If a size attains it, every multiple of that size achieves equality.
If none does, every finite positive budget yields strictly less per
available input, since its best partition is finite.

### What the exponent can tell us

With fixed output units, superlinear growth would require unbounded
hours per member on average or a failure of the uniform time floor.
With bounded hours, time per unit must tend to zero along plans achieving
such growth. For example, with one hour each, no setup or updates,
and producer time $t(m)=m^{-\delta}$ for $\delta>0$, feasible throughput
is exactly $m^{1+\delta}$. This changes the time floor. On balanced
graphs of fixed degree with positive setup, integrated output is
$(m-a)/(t+bd)$ for $m>a$. Its exponent is one even though every
productive team can improve average product by expanding. For balanced
$d(m)\sim C m^\delta$ with $C>0$ and $0<\delta\le1$, Proposition 7.1 gives
$F(m)\sim m^{1-\delta}/(bC)$. Divergence alone need not give a power
tail. Taking $d(m)=\lfloor\log m\rfloor$ on balanced graphs gives
$F(m)\sim m/(b\log m)$,
whose ratio to $m^\gamma$ tends to infinity for $\gamma<1$ and to zero
for $\gamma\ge1$.

The hours bound applies even to size-dependent choices of mix. It neither
establishes the uniform power approximation in Assumption 1(v) nor supplies
market feasibility or supporting prices. Q6 allows technologies outside
this bound. In Imas, Koh and Legg (2026), §5.2, Proposition 3(i) and
Appendix A.2.3, Lemma 2, the subcritical argument uses bounded capacities
at bounded unit cost and growing equilibrium output. Here, for example,
suppose each input costs at least $w>0$ per period and each active
team's cost per unit of output is at most $B\in(0,\infty)$. Then
$wm\le B F(m)$ gives $p(m)\ge w/B$. Uniform convergence of average
product to zero would then bound active sizes and capacities,
so their shares vanish if market output diverges. These are conditional
comparisons. The graph alone supplies neither cost ceiling nor demand.
Proposition 3's supercritical case is excluded by our uniform time floor,
and its two cases leave the unit exponent open.

### Holding teams fixed and changing owners

At positive $p^*$, replication gives $V(m)\sim p^*m$ even if integrated
output is bounded. For Q5's example, two independent size-two teams
produce $4p(2)>4p(4)$, a direct failure of the pooling comparison for
an integrated team. One owner can keep both teams independent.

Suppose an efficient size $n$ exists with $F(n)>0$. Take $K$ copies
producing $Q=K F(n)$ and hold technology and conduct fixed across owners.
With separate owners the sum of squared owner output shares is $1/K$.
With a single owner it is one. Both arrangements use the same inputs
and deliver the same output. An ownership prediction needs some further
reason why common control changes opportunities or incentives.

Imas, Koh and Legg (2026) use activity weights $\sigma$ over complete
firm recipes, allowing fractional weights (§3.3 and Appendix B.1).
Their index in §5.2, Proposition 3(ii), at $Q>0$ is

$$
\int_{\mathcal F^+}\left(\frac{q_f}{Q}\right)^2\,d\sigma(f),
$$

where $\mathcal F^+$ contains positive-scale recipes and $q_f$ is one
complete firm's capacity. Keeping each team as the recipe, weight $K$
on the common recipe gives $1/K$ under either ownership arrangement.
Treating a portfolio of teams as one complete firm would change the
recipe and the object measured. The integer replication result makes no
claim about equilibrium under fractional activity weights.
