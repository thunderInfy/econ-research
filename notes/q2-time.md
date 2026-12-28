# Q2. Who codes, who delegates, and when do copies help?

The Econ Office

## 2a. One time budget per participant

In §2.1 of Imas, Koh and Legg (2026), Table 1 and Figure 1, competence is
the harmonic mean of average coding and writing skills. A separate factor
scales output per worker with size and mean coordination. The general
scale restrictions in §3.1, Assumption 1(iv) and (v), impose quasiconcave
average product at fixed composition and a uniform power tail. The
first-moment representation is an additional restriction (Assumption 2).

Our starting point is the constant-returns technology $F^{\mathrm T}$ in
§7.1. There the firm already divides time optimally. Appendix A.4,
Lemma 4 (BEST-TASK), gives positive, unique task totals and values an
agent by the best marginal product across tasks. Appendix C interprets mean
skills as equal time up to output units under constant returns. Sections
C.1 to C.3 add resource costs and market clearing. We keep the team fixed
and let several participants contribute to one accepted task unit.

### Methods and quality

Take finitely many people or instances $i$ with $T_i>0$ hours each in a
common accounting period. Task $d=1,\ldots,n$ has a nonempty finite menu
$M_d$. Each method $m\in M_d$ delivers a unit of fixed quality. Code
must pass a specified test suite and documentation must match the current
interface. The team knows all requirements and hours. A method specifies
who does each part, including any instructions, checks and corrections
needed for acceptance. Its hours per accepted unit are

$$
a_{idm}=a^{\rm production}_{idm}+a^{\rm delegation}_{idm}
        +a^{\rm review}_{idm},\qquad
a_{idm}\ge 0,\quad \sum_i a_{idm}>0 .
$$

Role hours are nonnegative and disjoint for a given participant. A joint
call uses time from each attendee. Exclude methods that fail the test.
All accepted units within a task are interchangeable. We assume constant
coefficients and divisibility, with no further constraints on sequencing
or setup. The team chooses quantities $q_{dm}$ to solve

$$
\max_{q\ge 0} L(z),\qquad z_d=\sum_{m\in M_d}q_{dm},\qquad
u_i(q)=\sum_{d,m}a_{idm}q_{dm}\le T_i .
$$

Here $L$ measures final output. We use the symmetric CES aggregator
$L(z)=(\sum_d z_d^\rho/n)^{1/\rho}$, $\rho<1$, with the geometric mean
at $\rho=0$ and continuous boundary values.
For coding and documentation write $(X,Y)=(z_1,z_2)$ and take $\rho=-1$,
so $H(X,Y)=2XY/(X+Y)$ and $H(0,0)=0$. We charge coordination once in
$a$. We omit the separate scale factor introduced before Proposition 7
in §7.1. No money changes hands in this optimization.

### Proposition 2a. The value of a method

An optimum exists and has a unique, strictly positive vector of task
totals. A feasible plan is optimal exactly when its totals are positive
and, at $p=\nabla L(z)$, there are values $\lambda_i\ge 0$ satisfying

$$
\sum_i\lambda_i a_{idm}\ge p_d
\quad\text{for every method, with equality if }q_{dm}>0,
\qquad
\lambda_i(T_i-u_i(q))=0 .
$$

Each $\lambda_i$ measures final output per hour of capacity. The left
side prices everyone needed for an accepted unit, so a method that
saves coding hours can lose if it ties up a busy reviewer. A binding
budget can have zero value. Several methods may tie even if the plan
uses only one of them.

**Proof.** Each quantity is bounded by some $T_i/a_{idm}$ with positive
denominator. The feasible set is compact and convex. Running one method
per task at a sufficiently small positive level gives a positive vector
$w$. Continuity gives existence. For $\rho\le 0$ any missing task gives
zero output. For $0<\rho<1$, mix a plan missing a task with weight
$\epsilon$ on the plan producing $w$. The missing term in $\sum z_d^\rho$
gains $(\epsilon w_d)^\rho$, while losses on positive terms are at most
of order $\epsilon$. Thus every task has positive output at an optimum.

At positive $z$, put $\omega_d=z_d^\rho/\sum_j z_j^\rho$. Differentiating
gives $p_d=L\omega_d/z_d$ and, for direction $v$,

$$
v^\top \nabla^2 L(z)v
=-(1-\rho)L(z)\left[
\sum_d\omega_d(v_d/z_d)^2-
\left(\sum_d\omega_d v_d/z_d\right)^2\right].
$$

This also holds at $\rho=0$ with uniform weights. The variance is
nonnegative, vanishing only in radial directions. Hence $L$ is concave
(extend by continuity), strictly along segments between nonproportional
positive vectors. Two such optima would improve by averaging. Distinct
proportional positive vectors differ in value by homogeneity.

At an optimum, moving toward any feasible $q'$ has nonpositive directional
derivative $p\cdot(z'-z)$, where $z'$ denotes the alternative totals.
Thus $q$ solves the linear program maximizing
$p\cdot z'$ over the same budgets. Its dual minimizes $\sum_i\lambda_i T_i$
subject to the displayed method inequalities and nonnegativity. Finite
linear programming duality and complementary slackness give the claimed
conditions. Conversely, they imply

$$
L(z')\le p\cdot z'\le\sum_i\lambda_i T_i=p\cdot z=L(z)
$$

by concavity and homogeneity. The same upper bound at new capacities
$T'$ is $\lambda\cdot T'$, so the values support the output function
even at a kink. Slack time has zero value. For instance, if every method
uses two participants in equal hours, only the smaller budget limits
output. At equal budgets either one can carry the entire shadow value.

Scaling every budget by the same positive factor scales attainable totals
and optimal output by that factor. Changing the team may change the
menu. Converting these time values into wages requires a market model.
Imas, Koh and Legg (2026) establish equivalence of output and aggregate
assignments under their task technology (§7.1, Theorem 3). Their two
equilibrium wage sets coincide exactly when least cost is differentiable
at efficient output (Appendix C.3, Theorem 4(iii)).

### Check against free assignment

Remove delegation and review and retain one solo method per participant
and task. Let participant $i$ make $a_i,b_i>0$ units of code and
documentation per hour, respectively. The two columns for $i$
are $e_i/a_i$ and $e_i/b_i$, where $e_i$ is the unit vector. Then
$X=\sum_i a_i t_{iX}$ and $Y=\sum_i b_i t_{iY}$ with
$t_{iX}+t_{iY}\le T_i$. This is Q1. Both marginal products are positive,
so all time is used and $\lambda_i=\max\{p_Xa_i,p_Yb_i\}$. Since

$$
(p_X,p_Y)=\frac{2}{(X+Y)^2}(Y^2,X^2),
$$

$i$ codes full time if $a_i/b_i>(X/Y)^2$, writes full time below the
cutoff, and can split at equality. Among tied participants, fix their
total code output and fill it in any order, splitting at most the last
coder. Their foregone writing per unit of code is identical. In
particular, mirror specialists $(9,1),(1,9)$ with $c>0$ productive
hours each give $X=Y=9c$ at the optimum and $5c$ each under equal time.
Any overhead already deducted in $c$ is excluded from the columns.
With $N$ participants and one hour each, equal time yields
$H(X,Y)=(N/2)H(\bar a,\bar b)$, accounting for the normalization in
Appendix C.

### When the best coder reviews someone else's work

Give participants $A,B$ an hour each. Their solo rates are $(a,u)$ and
$(b,v)$, with $a>q>b>0$ and $u>v>0$. A fifth method lets $B$ produce
code at rate $q$ with $d>0$ hours of delegation and review by $A$ per
unit. We assume guidance reduces rework. Solo rates include self-checks.
Assume $dq<1$. Have $B$ code for the full hour under guidance and $A$
spend the remaining $1-dq$ hours writing. Put

$$
X=q,\quad Y=u(1-dq),\quad R=(Y/X)^2,\qquad
\lambda_A=u p_Y,\quad \lambda_B=p_Y q(R-du).
$$

The two active methods satisfy $\lambda_A/u=p_Y$ and
$d\lambda_A+\lambda_B/q=p_X$. The strict inequalities

$$
aR<u,\qquad bR<q(R-du),\qquad v<q(R-du)
$$

exclude solo coding by $A$, solo coding by $B$ and solo writing by $B$,
respectively. Both values are positive. Proposition 2a proves optimality,
and every optimum must exhaust both budgets using only the two active
methods by equality in its upper bound. This determines the plan uniquely.

For example, take $(a,u)=(5/2,3)$, $(b,v)=(3/4,1/2)$, $q=2$ and
$d=1/6$, half for instructions and half for review. Then $X=Y=2$,
$R=1$, and $q(R-du)=1$. All three inequalities hold strictly and persist
under small changes. The fastest solo coder writes for forty minutes and
spends twenty guiding and checking the code.

## 2b. A deadline for one job

Now require one indivisible code change and one documentation update of
fixed quality. We minimize completion time. Both inputs are ready at time
zero in the independent case. Each instance can do one task at a time.
We know the processing times and have enough contracted time for either
route. Starting a second copy is immediate. Imas, Koh and Legg (2026)
flag the value of speed separately from the scale estimate they discuss
in §7.2, footnote 38.

### Proposition 2b. Completion time and context

Let the tasks take $x,y\ge 0$ minutes on either instance. A solo instance
delivers after $T_s=x+y$. Two identical copies starting together, one per
task, require a final merge of $\delta\ge 0$ additional minutes after both
finish. Their time is $T_p=\max\{x,y\}+\delta$. Copies save time exactly
when $\delta<\min\{x,y\}$ and tie at equality. On a strictly serial chain
with identical processing times across instances and nonnegative delays
at transfers, a single instance is fastest, possibly tied.

For a transfer, let $s$ be the sender's observed state in a nonempty
finite set $\Omega$. The recipient needs action $f(s)$ and knows
$z=g(s)$. Both parties know $z$, the functions and the possible states.
With one noiseless binary message of fixed length across all states and
zero error, the minimum length in bits is

$$
\ell^*=\left\lceil\log_2\max_{z\in g(\Omega)}
|\{f(s):g(s)=z\}|\right\rceil .
$$

**Proof.** Solo processing cannot overlap. Parallel processing cannot
finish before the longer task, and simultaneous starts attain that bound
before merging. Subtraction gives $T_s-T_p=\min\{x,y\}-\delta$. In a
chain each step needs the preceding result. For step times $t_j$ and
delays $d_j$ after steps in the transfer set $I$, the lower bound
$\sum_j t_j+\sum_{j\in I}d_j$ is attained by starting every step as
soon as possible. Keeping one instance removes all transfer delays.
A transferred route ties exactly if all its delays vanish.

For any given $z$, distinct required actions must receive distinct
messages, since the recipient would otherwise take the same action in
two states requiring different ones. At length $\ell$ there are $2^\ell$
messages. Conversely, agree on an enumeration of the possible actions
for each $z$ and send the zero-based index padded to $\ell^*$ bits.
One action in every information set requires no bits. This attains the
bound.

For deadline $D$, route $j$ qualifies iff $T_j\le D$. Below the smaller
time neither qualifies. Between the two times (including the smaller)
only the faster qualifies. At or above the larger both qualify. With
a zero task time even a free merge cannot give a strict gain. If a faster
processor reduces both times by a factor $r>1$, the solo time becomes
$(x+y)/r$ and the extra gain from parallelism at that speed is
$\min\{x,y\}/r-\delta$ for fixed merge time.

Under active-time billing, solo processing costs $(x+y)/60$ instance-hours.
The parallel route bills $(x+y+b)/60$ if the merge uses $b$ billed
instance-minutes. A passive delay can have $b=0$, while a merge occupying
both copies has $b=2\delta$. Reserving both through delivery instead bills
$2T_p/60$. The deadline alone does not determine the bill.

If each transfer incurs setup $\tau\ge 0$ minutes even for an empty
message and transmits at $B>0$ bits per minute, its delay is
$\tau+\ell^*/B$ with no overlap or other processing. We treat the cost
and time of acquiring $z$ as sunk. Refining the recipient's information
can only shrink each set of possible actions. For example, if the
documentation must identify one of four API versions, a recipient with
the current version needs zero bits and one with no version information
needs two. Either recipient can share the sender's training. Swapping
project access reverses the ranking at common setup and transmission
rates. Shared training alone therefore gives no ranking of handoff costs
between people and copies. If context has to be acquired for this job,
its acquisition belongs in the comparison.
