# Q3. How much of a human team's cost advantage survives?

The Econ Office

Imas, Koh and Legg (2026) explicitly include specialized AI models in
the definition of the capability envelope (§2.2, discussion of two human
types). Their economy rents unlimited copies of one machine type (§3.1).
In the first regime of §2.3, Figure 4, column 1, complementary human
teams retain work after AI enters. Section 5.3, Proposition 4(ii), gives
sufficient conditions for human employment based on average product,
feasibility and input costs. Here we let the buyer choose a different
model at each step and ask how cheaply they can complete one job.

## One accepted job at fixed prices

Keep Q2b's serial dependence. For example, first change the code, then
document the actual behavior. Each of $n\ge 1$ steps uses one model
from a nonempty finite menu. A path $P=(m_1,\ldots,m_n)$ specifies the
models in order. The buyer knows the processing requirements, prices and
the set $\mathcal P$ of paths meeting the same acceptance tests. Exclude
incompatible handoffs and any route missing a required deadline, using
elapsed time including delays. At least one model must qualify to do
the entire job alone (a constant path). Hold $\mathcal P$ fixed
throughout the fee comparison.

The buyer minimizes dollars per accepted job. Let $c_{jm}\ge 0$ be the
known cost of using eligible model $m$ at step $j$, independent of its
predecessor. For an hourly rental $r_m$ and $t_{jm}$ billed minutes this
includes $r_m t_{jm}/60$ plus any other step expenses. Include all
required checks and corrections. Charge a separate $h\ge 0$ dollars for
each change of model, covering transfer expenses once. The first model
starts free of switching fees. Varying $h$ changes no duration or quality.
Production cost, switch count, the single-model benchmark and gross
saving are respectively

$$
\begin{aligned}
C(P)&=\sum_{j=1}^n c_{j m_j}, &
k(P)&=\sum_{j=2}^n \mathbf 1\{m_j\ne m_{j-1}\},\\
C_0&=\min_{P\in\mathcal P:\, k(P)=0}C(P), &
S(P)&=C_0-C(P).
\end{aligned}
$$

A model that writes code quickly may fail the tests or require costly
review. Even with identical review, a higher hourly rate can outweigh
the time saved.

For the human comparison take $C_H$ to be the minimum over a nonempty
finite menu of qualifying human plans. Price each participant's total
billed hours across roles at that person's fixed wage and add other expenses,
including transfers once. Hold this menu and its prices fixed. If no
human plan qualifies, there is no finite human cost lead to measure.

## Proposition 3a. The switch fee and the human lead

Write $\mathcal P_+=\{P\in\mathcal P:k(P)>0\}$ and

$$
h^*=\max_{P\in\mathcal P_+}\frac{S(P)}{k(P)},
\qquad \max\varnothing=-\infty .
$$

The cheapest AI cost $A(h)=\min_{P\in\mathcal P}[C(P)+h k(P)]$ is
strictly below $C_0$ exactly when $h<h^*$. If $h=h^*\ge 0$, the best
single models tie with exactly the switching paths attaining that ratio.
Above the threshold only best single models minimize cost. For any two
fees $h_1<h_2$, every optimum at $h_2$ uses at most as many switches as
every optimum at $h_1$.

The human lead in dollars, positive when humans cost less, is

$$
\Delta(h)=A(h)-C_H=(C_0-C_H)-G(h),\qquad
G(h)=\max_{P\in\mathcal P}\{S(P)-h k(P)\}.
$$

Thus $\Delta$ rises weakly from $\min_P C(P)-C_H$ at zero to $C_0-C_H$
at sufficiently high fees. If $C_0>C_H$, the signed fraction of the
original lead remaining is $1-G(h)/(C_0-C_H)$. Humans retain a strict
lead when $G(h)<C_0-C_H$, tie at equality and lose above it. If humans
already cost at least $C_0$, allowing switches cannot give them a lead.

**Proof.** Finiteness gives attainment, and a cheapest constant path
contributes zero to $G$. Subtracting each bill from $C_0$ proves the
identity. A switching path beats $C_0$ iff its ratio exceeds $h$.
At $h^*=0$ a switch can tie only at zero. If every switch has negative
savings, all lose even at zero. With no switching path (in particular
when $n=1$), $A(h)=C_0$ at every fee.

Let $P_i$ minimize at $h_i$, with costs $C_i$ and counts $k_i$.
Adding $C_1+h_1k_1\le C_2+h_1k_2$ and
$C_2+h_2k_2\le C_1+h_2k_1$ gives
$(h_2-h_1)(k_2-k_1)\le 0$. The minimum of these finitely many affine
bills is continuous, piecewise linear and concave. It is nondecreasing
because each slope is nonnegative. Subtracting fixed $C_H$ gives the stated
bounds and comparison.

If all models have identical costs on each step, every path costs
$C_0$ before fees. A feasible constant path then weakly dominates every
switch, strictly at positive fees. This applies to identical copies
at equal prices and rates with the same checks. It leaves room for the
elapsed-time gains on independent tasks in Q2b.

## Proposition 3b. When do specialist savings on each step suffice?

Suppose there are just two models $A,B$, two steps and all four paths
qualify. Model $A$ is strictly cheaper on the first step and $B$ on
the second. Relative to the step minima, write the extra costs as

| Model | Code | Documentation |
|---|---:|---:|
| $A$ | $0$ | $b$ |
| $B$ | $a$ | $0$ |

Here $a,b>0$ are differences in accepted cost. The strict gain condition
is exactly $h<\min(a,b)$. With more steps this test on individual gaps
is neither necessary nor sufficient. With additional models the best
constant path can also change.

**Proof.** Subtract the sum of step minima from all bills. The constant
paths cost $b,a$, the specialist order $AB$ costs $h$, and $BA$ costs
$a+b+h$. The comparison follows, with both constants optimal above
threshold if $a=b$. A tie on either step lets one constant model attain
both minima, as does a common weak winner. More generally, with all
sequences feasible, free switching gives a strict gain iff no model
minimizes cost at every step. Selecting a minimizer at each step attains
the sum of minima, and a constant path attains it exactly in the excluded
case.

For longer chains keep all sequences feasible. At each step
the more expensive model costs $g>0$ extra. If the cheapest sequence
is $AABB$, each constant path costs $2g$ extra and one switch attains
the step minima. No switching path can save more than $2g$ before fees,
so $h^*=2g$. A fee strictly between $g$ and $2g$ pays for itself.

If the cheapest sequence is $ABA$, the best constant $AAA$ pays $g$
extra. A one-switch path must lose at least one step, while $ABA$ saves
$g$ with two switches. Thus $h^*=g/2$. A fee strictly between $g/2$
and $g$ passes every individual comparison and still loses.

Finally, add a generalist $J$ to the two-step table with extra costs
$u,v\ge 0$ and allow all pairs. The best switching production cost
still attains the sum of minima. The best constant premium is now
$\min(a,b,u+v)$, exactly the new threshold since all switches have
count one. A generalist can beat both constant specialists even if it
loses to one on each step. Now allow $J$ to undercut the old minima.
If $J$ weakly beats both models on both steps, its constant path
attains the new minima, so no switch can improve on it. Strict dominance
on both steps makes that path uniquely optimal even at zero fee.

### Illustration

Suppose step minima are 4 and 6 dollars, $a=b=5$, $u=v=1$ and the
human team costs 11 dollars. The constant specialists cost 15 each,
the generalist costs 12, and the specialist sequence costs $10+h$.
Then $A(h)=\min(12,10+h)$ and $\Delta(h)=\min(1,h-1)$. At a fee of
one dollar humans and AI tie. At two dollars the generalist ties the
specialist sequence. At three dollars both specialist gaps still exceed
the fee, yet the generalist wins and humans retain a one-dollar lead.

## What the buyer can take to Q4

For a uniform fee the minimum qualifying AI cost is
$\min_{P\in\mathcal P}[C(P)+h k(P)]$. Under a different tariff, let
$B(P)$ total the known bits sent at model changes, using Q2b's lengths
when its information assumptions hold. A price $\beta$ per bit gives
$C(P)+\beta B(P)$ if there is no fixed fee. A zero-bit path with
$S(P)>0$ beats the constant benchmark for every finite price. Otherwise
strict improvement holds iff $\beta<\max_{B(P)>0}S(P)/B(P)$ with the
same empty-set convention. The proof compares bills path by path as
above. The monotonicity argument now orders total bits. A path with
more switches can send fewer bits. With both charges, add both terms
and keep each expense in only one of them.

These comparisons hold at fixed input prices and fixed eligibility.
If a deadline or access to context changes, rebuild the feasible set.
Q4 needs a pricing rule, capacity and buyer choices to turn costs into
offers and sales. No equilibrium wage, selling price or human employment
share follows from the cost lead alone.
