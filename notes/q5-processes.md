# 5. Can productivity start rising again after it falls?

The Econ Office

A team can outgrow direct updates before it is large enough to justify writing
a shared specification. Once it switches, spreading the cost of the specification
over more people can raise output per person again. We hold skills, job quality
and the set of people who must stay informed fixed at each size.

## A choice of process at fixed membership

Fix a positive integer $m$. An integrated team has $m$ identical members,
each with one hour per period. Jobs of a fixed quality are available in unlimited
supply. The team knows the time requirements and maximizes accepted jobs per
period. It can stay inactive for free. Flows are divisible and stationary.
Work on different jobs can overlap, with no additional scheduling constraints.
This steady rate does not guarantee that a single job can meet a deadline.

Each job uses one hour from its producer and $b_j$ hours from **each** of the
other $m-1$ members under process $j$. Even a member producing nothing must
receive every update. Direct updates ($D$) require less setup than a shared
specification ($S$), but cost each recipient more time. Assume
$0<a_D<a_S$ and $0<b_S<b_D<1$, where $a_j$ is total setup in person-hours
per period, split evenly. Each process in use incurs its own setup.

Let $x_{ij}$ be member $i$'s production rate under $j$, $X_j=\sum_i x_{ij}$,
and $J$ the set of processes in use. The team chooses nonnegative rates subject to

$$
\sum_{j\in J}\left[\frac{a_j}{m}+x_{ij}+b_j(X_j-x_{ij})\right]\le 1
\qquad (i=1,\ldots,m).
$$

Summing gives $\sum_{j\in J}[1+b_j(m-1)]X_j\le m-\sum_{j\in J}a_j$.
Conversely, $x_{ij}=X_j/m$ satisfies every budget whenever this inequality
holds. Thus under a single process, allowing inactivity, maximum output per
member and total output are

$$
p_j(m)=\frac{(1-a_j/m)_+}{1+b_j(m-1)},\qquad F_j(m)=m p_j(m),
\qquad z_+=\max\{z,0\}.
$$

If $m\le a_j$ there is no positive flow under $j$. For any positive mixed flow,
moving all jobs to the active process with the smallest hours per job and
dropping the other setup leaves slack in the aggregate constraint. Rebalancing
then permits strictly more output. Hence
$p(m)=\max\{p_D(m),p_S(m)\}$ and $F(m)=m p(m)$. Either pure choice works
at a productive tie. Independent subteams would change the recipients of
each update and are treated in Q7b.

## Two peaks with a single switch

**Proposition 5.1.** In addition to the parameter order above, suppose
$a_D<1$, $a_S<4$ and

$$
\begin{aligned}
p_D(2)&>\max\{p_D(1),p_D(3)\}, &
p_S(10)&>\max\{p_S(9),p_S(11)\},\\
p_D(4)&>p_S(4), &
p_S(5)&>p_D(5).
\end{aligned}
$$

These conditions describe a nonempty open set. Each process alone has one
peak. The optimum across processes has exactly two strict local maxima on
the positive integers, at 2 and 10, comparing adjacent sizes. Total output
increases strictly throughout. In the real relaxation $m\ge 1$, the two
peaks lie in $(1,3)$ and $(9,11)$.

*Proof.* Treat the formulas as functions of real $m\ge 1$. For process
parameters $(a,b)$ and $m>a$, the sign of the derivative of average product
is the sign of

$$
a(1-b)+2abm-bm^2.
$$

It changes from positive to negative at
$r=a+\sqrt{a^2+a(1-b)/b}$. There may be an initial inactive interval, or
the peak may be at the left boundary if $r\le 1$. The first two strict
comparisons force the respective turning points into the stated intervals
and select the unique maximizing integers for each process.

For $m>a_S$ in the relaxation,

$$
\frac{p_S(m)}{p_D(m)}
=\frac{m-a_S}{m-a_D}\,
 \frac{1+b_D(m-1)}{1+b_S(m-1)}.
$$

Both factors are positive and strictly increasing. The last two comparisons
therefore locate the unique switch in $(4,5)$. The direct curve is falling
there and the shared curve rising. On the integer grid, direct wins through
4 and shared from 5 onward. Neither 4 nor 5 can be a peak, even if their
values tie. The larger peak is globally optimal, or both are if equal.
For either active process,

$$
F_j'(m)=\frac{1-b_j+b_j a_j}{[1+b_j(m-1)]^2}>0.
$$

The winner at any size remains available and strictly improves in total
output at larger sizes. All restrictions are strict inequalities in
continuous functions of the parameters, so any example satisfying them
also gives an open neighborhood of examples.

Take $(a_D,b_D)=(1/4,1/13)$ and $(a_S,b_S)=(1,1/81)$. Substitution gives
$r_D=2$, $r_S=10$ and

$$
\begin{aligned}
p_D(1)=\tfrac34 &< p_D(2)=\tfrac{13}{16} > p_D(3)=\tfrac{143}{180},\\
p_S(9)=\tfrac{72}{89} &< p_S(10)=\tfrac{81}{100} > p_S(11)=\tfrac{810}{1001},\\
p_D(4)=\tfrac{195}{256} &> p_S(4)=\tfrac{81}{112},\\
p_S(5)=\tfrac{324}{425} &> p_D(5)=\tfrac{247}{340}.
\end{aligned}
$$

Here $p(5)>p(4)$, and the second peak falls short of the first by $1/400$
job per member per period. A team adding people one at a time would see
productivity fall twice after size 2 before it rose again.

## Scale shape and the power tail

In the example of Imas, Koh and Legg (2026), §2.1, pp. 3 to 5, $L$ is the
harmonic mean of the two mean task skills. At fixed composition the example gives

$$
\frac{F}{m}=L\exp\left(\frac{7m}{4(1+m)}\right)(1+m)^{\bar y_*-1}.
$$

Its log derivative is $7/[4(1+m)^2]+(\bar y_*-1)/(1+m)$, so the example
permits a rise followed by a fall, never a recovery. At $\bar y_*=1$
average product rises to a finite limit. Above one it grows without bound.
The general model separates quasiconcavity of average product along each
fixed composition (Assumption 1(iv), §3.1) from a uniform power tail for
total output (Assumption 1(v)). If $\gamma>1$, the power tail makes
average product diverge. Under (iv) it can then never decline, since
a later value above the pre-decline level would violate quasiconcavity.
If $\gamma<1$, average product vanishes. Continuity and positivity under
(i) then suffice for a finite maximizer on $[0,\infty)$, possibly at zero.
Indeed, beyond some finite scale all values are below the value at one,
so a compact interval suffices. This argument survives multiple peaks.

In Proposition 5.1, $p(4)<\min\{p(2),p(10)\}$ rules out (iv) for any
extension matching these values. Yet $F(m)\to 1/b_S$, giving exponent
$\gamma=0$ and coefficient $A=1/b_S$ along this composition. Wherever
smooth with positive output, the elasticity of total output is
$1+m p'(m)/p(m)$. It can exceed one again even though average product
eventually falls to zero. In Imas, Koh and Legg (2026), §4.3 and
Proposition 3, the supercooperation threshold concerns the AI-only tail exponent.
A local increase supplies no such classification or market prediction.

The integer model alone does not define a functional on capability measures.
If we ignore composition and extend the raw formulas to every $m>0$,
setting $F(0)=0$, total output is continuous. Average product vanishes
through $a_D$, violating strict positivity in (i). The onset at $a_D$ and
the transverse switch (the ratio has positive derivative there) violate
(ii). Equal-mass comparisons in (iii) hold with equality. The tail in (v)
is then uniform with constant coefficient and exponent, hence zero change
in the exponent under mixing.

**Proposition 5.2.** For the displayed parameter pair there is a separate
technology agreeing at all positive integers that satisfies Assumption 1
except for (iv).

*Proof.* Define the average product $g$ by

$$
g(m)=
\begin{cases}
\tfrac34+\tfrac5{26}(m-1), & 0\le m<1,\\
p_D(m), & 1\le m\le4,\\
(1-w)p_D(m)+w p_S(m), & 4<m<5,\\
p_S(m), & m\ge5,
\end{cases}
\qquad w=3u^2-2u^3,\quad u=m-4.
$$

The line matches $p_D(1)$ and $p_D'(1)$ and starts at $29/52>0$.
On the blending interval the weight increases from zero to one with
derivative $6u(1-u)$, zero at both endpoints. Both curves are positive
there. Thus $g$ is positive and continuously differentiable, agrees at
every integer by the switch calculation, and retains strict local maxima
at 2 and 10. The same three integer values still violate (iv).

For a finite nonnegative capability measure $\nu$ on $Y$, set
$m=\nu(Y)$ and $\widetilde F(\nu)=m g(m)$. Mass is weakly continuous
by testing against the constant one. Output is zero at zero and average
product extends jointly as $g(m)$ for all compositions, giving (i).
A feasible signed perturbation $\eta$ changes mass at rate $\eta(Y)$,
so the first variation at positive mass has continuous density
$g(m)+m g'(m)$ constant across capabilities, giving (ii). Equal masses
give identical outputs, proving (iii). For $m\ge5$,
$\widetilde F=81(m-1)/(m+80)$, so (v) holds uniformly with
$A=81$, $\gamma=0$ and mixing bound zero. This interpolation has no
process-choice interpretation at fractional sizes. It also supplies no
strict increase in the marginal value of coordination with size as
required by Assumption 2(ii).
