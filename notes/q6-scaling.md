# Q6. Mixed AI teams and market concentration

The Econ Office

Under the uniform tail and mixing assumptions below, the relevant
exponent is the largest one attainable by any mixture of rentable
inputs. Consider any sequence of least-cost industries with output
$Q\to\infty$. Below one, active complete firms have uniformly bounded
sizes and capacities even if average product has several local peaks.
Above one, atomistic activity eventually disappears and the ratios of
active complete firms' capacities to $Q$ converge uniformly to one.
Both claims hold up to sets of zero activity measure. At one, even
matching the limiting levels of average product at both ends leaves
the answer open.

## Which production problem?

In §2.1, Imas, Koh and Legg (2026) use harmonic-mean competence and average
product $L e^{\phi m/(1+m)}(1+m)^{\bar y_*-1}$, with $\phi=7/4$.
Here the exponent of **total** output is mean coordination $\bar y_*$.
Their §3.1, Assumption 1(iv)-(v), separates quasiconcavity of average
product from the asymptotic power law. Proposition 3 (§5.2, with the
definition in §4.3) gives vanishing maximum capacity share below one and
concentration above one for a single rentable type. It excludes equality.

The assignment problem in Imas, Koh and Legg (2026) (§7.1, Theorem 3)
optimizes how agents divide time across tasks. Its basic technology
$F^T$ has constant returns. Appendix C.1 starts with an aggregate task
economy, and C.2-C.3 (Theorem 4) relate it to industries with optimal
assignments, leaving the division across firms indeterminate. Here we
take the attainable output of an integrated team as given. It may already
include the best communication process at each size, as in Q5. A local
rise in average product says little about its tail. In Q7's time
accounting, measure output $q$ in completed jobs and normalize time
available per agent to one. If each completed job draws at least
$\tau>0$ from the total time budget $m$, then $q\le m/\tau$ excludes
a superlinear tail. The benchmark here allows technologies without
that bound.

## Activities, cost and support

Fix one period and one homogeneous good. All technologies, endowments
and prices of rentable inputs are known. Measure input in agent-periods,
output in units of the good, and costs in currency. The finite human types
$i=1,\ldots,K$ have supplies $0<\mu_i<\infty$ and reservation wages
$b_i>0$. Each of $J\ge1$ AI types is available without limit at a
fixed rent $r_j>0$. Keep these primitives fixed as output or demand
changes. Relative to Imas, Koh and Legg (2026) (§§3.1-3.3), we allow
several rents and type-specific outside options.

Let $x=(h,a)\in X$ be labelled input shares, with human
part $h$ and AI part $a$. Labels remain distinct even at identical
capabilities. Here $X$ is the simplex of nonnegative shares summing
to one. Production can depend just on the induced capability
distribution. Write $Z=\{x:h=0\}$, identifying an AI share vector
$z$ with $(0,z)$. Define

$$
d(x)=b\cdot h+r\cdot a,\qquad d_0=\min_X d>0,\qquad r(z)=d(0,z).
$$

At size $m>0$ capacity is $F(m,x)=m B(m,x)$. Set $F(0,x)=0$.
Average product $B$ is finite, positive and jointly continuous including
at zero, where $L(x)=B(0,x)$. The activity menu at total output $Q>0$
has two parts. Let $H_f,R_f$ denote human and AI inputs.

| Activity $f$ | $(H_f,R_f)$ | Output $q_f$ | Restrictions on the recipe |
| --- | --- | --- | --- |
| Complete firm $(m,x)\in\mathcal F^+$ | $mx$ | $F(m,x)$ | $m>0,\ mh\le\mu,\ F(m,x)\le Q$ |
| Atomistic activity $x\in\mathcal F^0$ | $x$ per unit intensity | $L(x)$ per unit intensity | all $x\in X$ |

A finite nonnegative Borel measure $\sigma$ on this disjoint union
counts copies of complete firms and intensities of atomistic production.
Weights may be fractional. Both restrictions on a complete firm apply
**before** multiplying by its weight. An atomistic intensity $t$
represents a mass of tiny units using total input $tx$. Its coefficient
$L(x)$ need not fit under $Q$. With $D_f=b\cdot H_f+r\cdot R_f$,
the exact-output problem is

$$
C(Q)=\inf_\sigma\left\{\int D_f\,d\sigma:
  \int q_f\,d\sigma=Q,\quad \int H_f\,d\sigma\le\mu\right\},
\qquad C(0)=0.
$$

Statements about active recipes hold $\sigma$-almost everywhere.
For $p\ge0,\ w\ge b$, support at $Q$ requires

$$
\begin{aligned}
p q_f &\le w\cdot H_f+r\cdot R_f &&\text{for every menu activity},\\
p q_f &= w\cdot H_f+r\cdot R_f &&\sigma\text{-almost everywhere},\\
(w_i-b_i)\left(\mu_i-\int H_{fi}\,d\sigma\right)&=0 &&\text{for each }i.
\end{aligned}
$$

The producer price $p$ supports this menu. Changing $Q$ also changes
the menu, so one cannot simply set $p=C'(Q)$ or equate it to inverse
demand. Integrating the inequalities and using both equalities gives
optimality and $C(Q)=pQ-(w-b)\cdot\mu$ for a supported feasible plan.

### A cost ceiling and existence

The following adapts Imas, Koh and Legg (2026) (§4.2 and Appendix A.1.1,
Lemma 1). Any AI-only activity on the menu with unit cost $u$ implies

$$
D_f/q_f\le u\qquad \sigma\text{-almost everywhere}
\tag{1}
$$

for every minimizer. Replace the entire set violating (1) by enough
weight on that AI activity to supply the removed output. Total output
and hence the menu stay fixed, human use weakly falls and any positive
mass of violations gives a strict saving. This argument needs divisible
weights and no supporting prices. With support, the same bound follows
from $D_f/q_f\le p\le u$. The proof of the subcritical part of
Proposition 3 uses this price bound with the atomistic AI option,
which gives the universal ceiling $\bar c=\min_{z\in Z}r(z)/L(z)$,
finite, positive and attained.

The same replacement lets us discard recipes costing more than $\bar c$
per unit of output before minimizing. Represent atomistic activities
by $(0,x)$. In the product topology on $[0,\bar c Q/d_0]\times X$,
the retained recipes form the compact set given by

$$
0\le m\le\bar c Q/d_0,\quad x\in X,\quad mh\le\mu,\quad
mB(m,x)\le Q,\quad d(x)\le\bar c B(m,x).
$$

Indeed $d_0 m\le\bar c Q$ for each retained complete firm. The vectors
$(B(m,x),h,d(x))$ generate a cone of totals (output, human use, cost).
A coefficient $t$ means total input, hence weight $t/m$ at positive
scale or intensity $t$ at zero. Bounded cost bounds the coefficient
sum by cost divided by $d_0$. The convex hull of the compact generators
is compact in finite dimensions, so the cone is closed, includes the
corresponding industry integrals of finite cost and implements each of
its points by a finite list. Minimizing with cost at most $\bar c Q$
therefore attains $C(Q)>0$, since $B$ is bounded on this menu.

To see support, enlarge the cone by allowing output to decrease, and
human use and cost to increase, by arbitrary nonnegative slacks. This
cone stays closed by the same cost bound on generators along converging
sequences. It contains $(Q,\mu,C(Q))$ by attainment. A point
$(Q,\mu,c')$ with $c'<C(Q)$ would require generators producing
$Q'\ge Q$ before disposal, using at most $\mu$ and costing at most
$c'$. Multiplying their coefficients by $Q/Q'$ gives exact output
$Q$ at cost below $C(Q)$. Every recipe already belongs to the same
$Q$-menu, so this plan is feasible, contradicting optimality.
Thus $(Q,\mu,C(Q))$ is a boundary point. A nonzero supporting linear
form $(-p,\lambda,\eta)$ is nonnegative on the cone and zero at that point.
The slack directions give $p,\lambda,\eta\ge0$.
If $\eta=0$, atomistic AI forces $p=0$, then $\mu_i>0$ forces
$\lambda=0$, impossible. Normalize $\eta=1$. The generator inequalities
give firm support with $w=b+\lambda$, including $p\le\bar c$, which
also covers discarded recipes. Equality at the boundary forces active
equality and human scarcity for every minimizer.

Finally, start from a finite minimizer at $Q_2>Q_1>0$. Shrink only
complete firms with $q_f>Q_1$ along their rays to output $Q_1$ each.
Continuity from zero suffices even with reversals in output. By market
fit at $Q_2$, each complete firm retains at least the fraction $Q_1/Q_2$
of its old output. Leave atomistic intensities unchanged. The resulting
output $\widetilde Q$ is at least $Q_1$. Multiply both complete-firm
weights and atomistic intensities by $Q_1/\widetilde Q$ to reach $Q_1$
exactly. Either shrinking firms or reducing weights strictly lowers
cost. In the other direction add atomistic AI, giving

$$
0<C(Q_2)-C(Q_1)\le \bar c(Q_2-Q_1).
$$

The bounds extend to $Q_1=0$. Thus cost is continuous, and allowing
overproduction with the cap set at actual output gives the same minimum.

## 6a. The two strict regimes

Retain the uniform tail and mixing bound of Imas, Koh and Legg (2026)
(Assumption 1(v), including footnote 13) on the labelled simplex. For
continuous $A>0,\ \gamma\ge0$ on $X$ and a finite $K_\gamma$,

$$
\begin{aligned}
 F(m,x)&=A(x)m^{\gamma(x)}(1+e(m,x)),&
 \sup_{x\in X}|e(m,x)|&\longrightarrow0\quad(m\to\infty),\\
 |\gamma((1-t)x+ty)-\gamma(x)|&\le K_\gamma t,&
 x,y&\in X,\quad 0\le t\le1 .
\end{aligned}
$$

Our continuity conditions are the counterpart of Assumption 1(i) on
the labelled simplex. They allow labels with identical capabilities
to affect production differently. We dispense with (ii)-(iv).
Differentiability, equal-mass capability monotonicity and quasiconcavity
play no role in Proposition 1.
Under support, each active scale still maximizes feasible average product
at its composition because $p>0$ and the bill per input is fixed.
A preferred scale maximizes average product without staffing or market
constraints, with infinity assigned if there is no finite maximum. Inferring
that a firm below every preferred scale must face a binding constraint
uses strict quasiconcavity in Appendix A.2.1, Step 2. With multiple peaks,
a small feasible expansion can lower average product.

Write $g=\max_{z\in Z}\gamma(z)$. At exact output $Q>0$,
$d\pi_Q(f)=(q_f/Q)\,d\sigma(f)$ defines a probability measure on
the full menu. It gives each set of activities its share of output.
For complete firms define the capacity share $s_f$ and write the
concentration index as

$$
s_f=q_f/Q\quad(f\in\mathcal F^+),\qquad
I_Q=\int_{\mathcal F^+}s_f^2\,d\sigma
   =\int_{\mathcal F^+}s_f\,d\pi_Q .
$$

Market fit gives $0<s_f\le1$, so $0\le I_Q\le\pi_Q(\mathcal F^+)\le1$.
Each activity weight multiplies the square once. Atomistic production
contributes zero to the index.

**Proposition 1 (mixed teams).** The following limits hold for every
sequence of exact cost minimizers as $Q\to\infty$.

1. If $g<1$, sizes and capacities of active complete firms are bounded
   independently of $Q$. The essential supremum of $s_f$ (zero on
   an empty active menu of complete firms) and $I_Q$ tend to zero.
   Continuity of $\gamma$ suffices in place of the mixing bound.
2. If $g>1$, set

   $$
   \begin{aligned}
   \alpha&=1/g, &G&=\{z\in Z:\gamma(z)=g\},\\
   c&=\min_{z\in G}r(z)A(z)^{-\alpha}, &M&=\{z\in G:r(z)A(z)^{-\alpha}=c\}.
   \end{aligned}
   $$

   Then $C(Q)=(c+o(1))Q^\alpha$ and $I_Q\to1$. In fact, for every
   $\varepsilon>0$, eventually all active production, up to null sets,
   uses complete firms with $s_f>1-\varepsilon$ and normalized AI
   shares within $\varepsilon$ of $M$.

**Proof.** Put $H=\sum_i\mu_i$. For any staffable firm of size $m>H$
the human fraction $\ell=\sum_i h_i$ satisfies $\ell\le H/m$.
Write $x=(1-\ell)z+\ell y$ with $z\in Z$ the normalized AI mix
and $y$ a human mix (immaterial at zero human share). In particular
$\|x-z\|_1\le2H/m$. Aggregate staffing alone would give no such bound
on a firm operated at a tiny weight.

*Below one.* Uniform continuity gives $\gamma(x)\le g+\delta<1$
for all sufficiently large staffable firms, choosing
$\delta=(1-g)/2$. The uniform tail and bounded $A$ imply
$B(m,x)=O(m^{g+\delta-1})\to0$ uniformly there. Thus
$D_f/q_f\ge d_0/B(m,x)\to\infty$. Apply (1) with $\bar c$ to bound
active size, then continuity on a compact size interval to bound
capacity. Now $I_Q\le\operatorname{ess\,sup}_{\mathcal F^+}s_f\to0$.
This extends Appendix A.2.3, Lemma 2. For instance, the one-type
technology $F(m,x)=m(1+m)^{g-1}$ with $0\le g<1$ and dearer humans
uses only atomistic AI at minimum cost, since $B$ falls strictly.

*Above one, feasible upper bound.* Compactness and continuity give
$M\ne\varnothing$ and $0<c<\infty$. Fix $z_*\in M$. The map
$m\mapsto F(m,z_*)$ starts at zero and tends to infinity, so for each
$Q$ it reaches $Q$. Any such $m_Q$ diverges as $Q\to\infty$
by boundedness on compact intervals. Evaluating the tail at a crossing
gives $m_Q=(Q/A(z_*))^\alpha(1+o(1))$. One complete AI firm of weight
one fits exactly. Its unit cost is

$$
u_Q=r(z_*)m_Q/Q=(c+o(1))Q^{\alpha-1}.
$$

Thus $C(Q)\le u_Q Q$, and (1) holds with $u_Q$ even for activities
supplying only a fraction of the market.

*Uniform lower bound.* For every staffable large firm,

$$
0\le(\gamma(x)-g)_+\log m\le K_\gamma H\,\frac{\log m}{m}\to0.
\tag{2}
$$

The tail gives

$$
\frac{D_f}{q_f^\alpha}
=d(x)A(x)^{-\alpha}
  \exp\{\alpha(g-\gamma(x))\log m\}
  (1+e(m,x))^{-\alpha}.
\tag{3}
$$

Take any sequence of staffable firms with $m\to\infty$. Pass to a
subsequence along which $z\to z_0\in Z$, hence $x\to z_0$.
If $\gamma(z_0)<g$, the exponent gap stays positive and bounded away
from zero, so (3) diverges. If $\gamma(z_0)=g$, (2) bounds the
exponential from below by $1-o(1)$. The liminf in (3) is at least
$r(z_0)A(z_0)^{-\alpha}\ge c$. A sequence violating a uniform lower
bound $c-\varepsilon$ for arbitrarily large sizes would contradict
one of these cases. The same bound applies at sufficiently large
capacity, since bounded sizes give bounded capacities.

For any fixed distance $\delta>0$ from $M$, the lower bound improves
to $c+\kappa_\delta$ for some $\kappa_\delta>0$ at all sufficiently
large sizes with $\operatorname{dist}_1(z,M)\ge\delta$. Indeed the
compact part of $G$ at that distance has a strictly positive cost gap
if nonempty. If empty, every subsequential limit there has exponent
below $g$. This is where optimizing over moving mixtures differs from
the single AI ray in Appendix A.2.3, Lemma 3.

*From costs to capacities.* Atomistic activities and complete firms of
size at most one have unit costs at least $d_0/\max_{[0,1]\times X}B>0$.
For $m>1$ and $q_f\le T$ with fixed $T>0$, unit cost exceeds
$d_0/T$. As $u_Q\to0$, (1) excludes all these activities eventually.
In particular active capacities and sizes diverge uniformly, so the
large-firm bound applies throughout the active menu. For almost every
active firm,

$$
c-o(1)\ \le\ \frac{D_f}{q_f^\alpha}
\ \le\ u_Q q_f^{1-\alpha}
= (c+o(1))s_f^{1-\alpha}\ \le\ c+o(1).
\tag{4}
$$

The strict gap away from $M$ now excludes any fixed positive distance
from that set. Since $1-\alpha>0$, (4) forces $s_f\to1$ uniformly
up to null sets. Also $D_f\ge(c-o(1))Q^{\alpha-1}q_f$ by market fit.
Integration matches the cost upper bound. With atomistic output gone,
$\int s_f\,d\sigma=1$ over complete firms, so

$$
0\le 1-I_Q=\int_{\mathcal F^+}s_f(1-s_f)\,d\sigma
\le\operatorname{ess\,sup}_{\mathcal F^+}(1-s_f)\to0 .
$$

The total weight of complete firms also tends to one, since
their capacity shares converge uniformly to one and integrate to one.
$\square$

### What the assumptions buy

For one AI type the coefficient reduces to $r A(z)^{-1/g}$, as in
Imas, Koh and Legg (2026) (Appendix A.2.3, Lemma 3, Step 1). The proof
there bounds an integrated concentration deficit. Here (1) with a
market-sized entrant yields (4) activity by activity. Without market
fit, a vanishing weight $Q/F(m,z_*)$ on arbitrarily large firms
would drive fixed-output cost to zero for $g>1$. With indivisible
counts, the replacement argument for (4) could fail.

The index measures capacity of integrated production units. For example,
let $F(m,x)=m(1+m)^{g-1}$, $g>1$, with equally priced AI types and
dearer humans. Output and average product increase strictly. The unique
size producing $Q$ maximizes feasible average product, and every AI
mix there has the same minimum unit cost. Any probability distribution
over those mixes at that size is optimal, with $I_Q=1$. Thus even
exact concentration need not pick one recipe. Q7 considers an owner
who can replicate integrated teams independently. The index places no
restriction on who owns them (compare Appendix B.1 on firm counts).

**Why maximize on the simplex?** In the first-moment model of
Imas, Koh and Legg (2026) (Assumption 2 and Appendix A.2.1, "Coordination
and the tail"), the exponent depends only on scalar mean coordination
and is nondecreasing in it. Indeed, scale depends only on size and
that mean, and the output ratio at higher versus lower coordination
increases with size at fixed competence. A smaller exponent at higher
coordination would send the ratio to zero. Thus an interior mix cannot
strictly beat both endpoints on exponent, although rents and levels
still matter for $c$. Averaging alone without the ordering does not
give this conclusion. With two AI competence profiles $(1,2),(2,1)$,
for instance, let $\gamma(x)=9\bar y_1\bar y_2/20$ and
$F(m,x)=m(1+m)^{\gamma(x)-1}$, where bars denote input means.
The pure exponents are $9/10$, while the equal mix gives $81/80$.
This technology has a uniform tail with $A=1$ since $\gamma$ is
bounded, and the mixing bound follows from bounded derivatives on the
compact simplex. It lets competence affect scaling.

### What breaks if the exponent is merely continuous?

Only the uniform vanishing in (2) is needed from the mixing bound.
Without that rate, both the coefficient and concentration can fail.
The following construction gives a large productivity gain from one
human at a sequence of sizes $n_k$. For $b_* n_k<m\le2b_* n_k$,
staffing limits the human share to $1/m$, so the gain over an
AI-only team of the same size falls to a factor of $1+o(1)$
uniformly as $k\to\infty$.

Take one AI type and one human type with supply one, both costing one
per input. Let $t\in[0,1]$ be mean coordination rescaled to the unit
interval, with AI at zero and humans at one, so $t$ is human share.
Set $n_1=4,\ n_{k+1}=n_k^{k+1},\ a_k=\log 4/\log n_k$, and $b_*=21/20$.
Define a nondecreasing continuous function $D$ with $D(0)=0$.
On $[1/(b_* n_k),1/n_k]$ let it rise from $a_{k+1}$ to $a_k$
using $3u^2-2u^3$ on the rescaled interval $0\le u\le1$. Keep it
constant between rises and at one above $1/n_1$. Thus $D$ is
continuously differentiable away from zero, and
$D(1/n_k)\log n_k=\log4$.

To retain differentiability at pure AI for each finite size, let
$\chi(s)$ be zero through $1/2$, one from $1$ on, and use the
same increasing interpolation between. Set

$$
F(m,t)=m(1+m)^{1+D(t)\chi(e^m t)} .
$$

Average product starts at one and increases strictly in size. Production
is nondecreasing in mean coordination and continuously differentiable
in mass and mean at positive mass, including near $t=0$ where the
extra term is locally zero. Hence it has a continuous first
variation there by the chain rule. The uniform tail has $A=1$,
$\gamma(t)=2+D(t)$. Indeed $D(t)\log(1/t)$ is bounded since on
$[1/(b_*n_k),1/(b_*n_{k-1})]$ it is at most $a_k\log(b_*n_k)$
for $k\ge2$. Wherever $\chi(e^m t)<1$, this gives $D(t)=O(1/m)$,
so the cutoff changes log output by $O(\log(1+m)/m)=o(1)$.
Replacing $1+m$ by $m$ in the power also gives uniform relative
error $o(1)$. Thus even with Assumption 1(i)-(iv), continuity in (v)
does not give (2). The mixing bound fails since $n_k a_k\to\infty$.

Write $n=n_k$ and target $Q_k=F(n,1/n)+F(n,0)\sim5n^2$. Two
complete teams of weight one fit, using the single human in the first
and AI elsewhere. The first produces $(4+o(1))n^2$ by construction.
Here $g=2,\ c=1$, but $C(Q_k)\le2n$, so
$\limsup C(Q_k)/\sqrt{Q_k}\le2/\sqrt5<1$.

In fact every staffable firm with $m\le2b_* n$ produces at most
$(4b_*^2+o(1))n^2$. To check this bound, split sizes as follows.

* Through $b_*\sqrt n$, $D\le1$ gives $O(n^{3/2})$ output.
* For $b_*\sqrt n<m\le b_* n$, staffing gives $t\le1/m$, hence
  $D(t)\le a_k$ since $n_{k-1}\le\sqrt n$. Output is at most
  $b_*n(1+b_*n)^{1+a_k}\sim4b_*^2 n^2$.
* For $b_* n<m\le2b_* n$, the same argument gives
  $D(t)\le a_{k+1}=a_k/(k+1)$. Since $a_{k+1}\log n\to0$,
  output is at most $2b_*n(1+2b_*n)^{1+a_{k+1}}\sim4b_*^2 n^2$.

Since $4b_*^2=4.41<0.9\cdot5$, any complete firm with $s_f\ge0.9$
eventually costs more than $2b_* n$. Total cost at most $2n$
bounds their combined weight by $1/b_*$, hence their output share
$W\le1/b_*$ by market fit. Thus every minimizer satisfies
$I_{Q_k}\le W+0.9(1-W)\le0.9+0.1/b_*<1$ for all large $k$.

### When demand generates growing output

As in Imas, Koh and Legg (2026) (§§3.2 and 4.2), take continuous
Lipschitz inverse demand $P$, strictly decreasing while positive,
zero from $D_0>0$ onward. Let $P_N(Q)=P(Q/N)$ and choose **any**
efficient output

$$
Q_N^*\in\arg\max_{0\le Q\le ND_0}
\left\{\int_0^Q P(v/N)\,dv-C(Q)\right\}.
$$

Continuity gives existence. Strict cost increase rules out larger outputs.
Every efficient industry minimizes cost at its output and has support
when output is positive. Suppose some fixed AI-only recipe has unit
cost $u<P(0)$. The standing condition $\bar c<P(0)$ uses atomistic
AI (Appendix A.2.3). A finite recipe also works (Appendix E.2), and
exists automatically when $g>1$ and $P(0)>0$. Choose $v_0>0$
with $P(v_0)>u$. For large $N$ the recipe fits at $Nv_0$, so
replicating it and comparing surpluses gives

$$
P(0)Q_N^*\ \ge\ \int_0^{Q_N^*}P(v/N)\,dv-C(Q_N^*)
\ \ge\ N\int_0^{v_0}(P(v)-u)\,dv>0 .
$$

Hence $Q_N^*$ grows at least linearly, including at $g=1$ under this
viability condition. Support at an arbitrary output alone supplies no
growth condition. For the original economy, Theorem 1 and Appendix
A.1.2 connect supported efficiency to equilibrium via replacement
contracts. Our conclusions use supported efficiency directly and do
not require a separate implementation theorem for several AI types.

The continuity counterexample also works for efficient industries.
Take $N_k=Q_k/D_0$ with any such demand positive on $[0,D_0)$.
Then $Q_{N_k}^*\le Q_k$, so $C(Q_{N_k}^*)\le2n_k$. Comparing efficiency
to serving $Q_k$ gives

$$
N_k\int_{Q_{N_k}^*/N_k}^{D_0}P(v)\,dv\le C(Q_k)\le2n_k=o(N_k).
$$

Hence $Q_{N_k}^*/Q_k\to1$. The strict gap $4b_*^2<0.9\cdot5$ and
the cost bound still imply $I_{Q_{N_k}^*}\le0.9+0.1/b_*<1$ for
large $k$ along this demand sequence.

## 6b. Equal exponents and matched limiting productivities

**Proposition 2 (unit exponent).** Take one AI type at rent $r$, a
common human reservation wage $b>r$, and $P(0)>2r$ under the demand
assumptions above. For fixed $\theta\ge0$, let

$$
B_\theta(m)=1+\tfrac12(\theta m-1)e^{-m},\qquad
F(m,x)=mB_\theta(m).
$$

For $\theta=0$, every least-cost industry at $Q>0$ has $I_Q=1$. For fixed
$\theta>0$, every least-cost industry at sufficiently large $Q$
has $I_Q=q_*/Q\to0$, where $q_*$ is the capacity at peak average
product. Both conclusions apply along all efficient demand expansions.

**Proof.** Independently of composition, $B_\theta(0)=1/2$,
$B_\theta(m)\ge1/2$ and $B_\theta(m)\to1$. Thus $A=\gamma=1$
uniformly and the mixing constant is zero. The technology is smooth
in mass, with continuous first variation $B_\theta(m)+mB_\theta'(m)$
per added unit of any capability. Equal-mass dominance holds weakly.
Since

$$
B_\theta'(m)=\tfrac12(1+\theta-\theta m)e^{-m},
$$

average product is strictly quasiconcave in both cases. This verifies
all of Assumption 1, even the shape restriction. The strict coordination
effect of Assumption 2(ii) is absent. Atomistic AI costs $2r$ per
output, so the demand comparison applies.

At every feasible size, AI alone attains the lowest input price $r$.
Every positive human share costs strictly more for the same output.
Let $m_*$ denote the unique peak $1+1/\theta$ if $\theta>0$,
with $q_*=m_* B_\theta(m_*)$. In that case
$B_\theta(m_*)=1+\theta e^{-m_*}/2>1$. For $Q\ge q_*$, this
size fits the market and uniquely maximizes feasible average product.
Its required weight is $Q/q_*$, giving $I_Q=(Q/q_*)(q_*/Q)^2$.

For $\theta=0$ at any $Q>0$, or for $\theta>0$ at $0<Q<q_*$,
take the unique crossing $m_Q$ of $F=Q$ on the rising part of
average product. It exists by strict increase of output there and
unbounded output for $\theta=0$. Smaller scales, including zero, have
lower average product. Any larger scale with at least as high average
product has output strictly above $Q$, hence cannot fit even at
fractional weight. The crossing therefore uniquely maximizes feasible
average product. Its weight is one and $I_Q=1$.

In each case let $\widehat m$ be the indicated maximizing size.
The stated AI plan meets exact output and both staffing constraints.
At $p=r/B_\theta(\widehat m)$, $w_i=b$, each activity's revenue
is at most its input bill, with equality only for this AI recipe.
Human scarcity holds with zero premiums. Thus cost is $pQ$, and
integrating the strict inequalities excludes any other recipe from
every minimizer. $\square$

In this family, the difference is whether a finite team beats
the limiting average product or productivity keeps rising toward it.
Other cases allow ties. With $B\equiv1$ and the same inputs, both
atomistic AI and a complete AI firm of capacity $Q$ cost $rQ$ to
serve the market. Mixing them realizes every index in $[0,1]$.
The matched examples isolate a boundary left open by Proposition 3.
The mixed-type extension and the stronger bound (4) are direct
adaptations of the cost comparisons above. Priority beyond the cited
results has not been established.
