# Q1. Optimal specialization and the cost of simple assignments

The Econ Office

Splitting every hour equally between coding and writing guarantees more than half of attainable output. Sending everyone to their own stronger task can deliver an arbitrarily small fraction, even with both tasks staffed. For two workers with equal hours and distinct task leaders, giving each task to its fastest worker also guarantees more than half of the optimum.

What if we see the scores on each task but lose track of which scores belong to the same worker? Our [companion note](q1-prices.md) asks how many jobs the best compatible team can finish when each job requires one unit of every task.

## 1a. Optimal assignment

### Technology and units

A planner knows the roster, rates and hours. Worker $i$ produces $x_i>0$ units of coding or $y_i>0$ units of writing per productive hour. The two outputs use fixed, comparable units in the final good. Changing one task's units without adjusting the aggregator changes the problem, including what counts as a worker's stronger task.

Each of finitely many workers has one divisible hour, or more generally a fixed endowment $h_i$ of productive hours after coordination. Drop zero endowments. If nobody remains, output is zero and efficiency ratios are undefined. Otherwise put

$$
A_i=h_i x_i,\qquad B_i=h_i y_i,\qquad
r_i=\frac{x_i}{y_i}=\frac{A_i}{B_i},\qquad
A=\sum_i A_i,\quad B=\sum_i B_i.
$$

Choose the coding fraction $t_i\in[0,1]$ of each endowment. Writing takes the rest. Contributions add within tasks, and switching is free. Maximize final output

$$
H(X,Y)=\frac{2XY}{X+Y},\qquad
X=\sum_i A_i t_i,\qquad Y=\sum_i B_i(1-t_i).
$$

Set $H(0,0)=0$. Idling cannot help at a positive optimum. The roster and any overhead are fixed throughout the maximization. There is no hiring, pricing or choice of team size.

### What the paper establishes

Imas, Koh and Legg (2026), [*Organizing Intelligence*](https://arxiv.org/abs/2611.05417), §2.1, Table 1 and Figure 1 (pp. 3 to 5), use $L=H(\bar x,\bar y)$ on **mean skills**. Output per worker is $L$ times a size and coordination factor $e^{\phi m/(1+m)}(1+m)^{\bar y_*-1}$, where $m$ is headcount, $\bar y_*$ is mean coordination and $\phi=7/4$. The example rewards a balanced team relative to isolated specialists. It cannot distinguish rosters with the same mean skills at the same size and mean coordination.

The general technology in §3.1, Assumption 1 (p. 17), restricts average product at fixed composition to be quasiconcave in scale and imposes a uniform power tail, among other conditions. It does not require averaging skills. Assumption 2 (p. 19) adds a representation by means and derivative restrictions. Proposition 1 (p. 29) uses that stronger assumption for size bounds, as does the affine bid formula (BID, p. 38). Proposition 3 (p. 33) instead separates tail exponents below and above one.

The model here is the two-task, $\rho=-1$ case of the constant-returns assignment problem $F^{\mathrm T}$ in §7.1 (pp. 46 to 47), with input masses measured in hours. Appendix A.4, Lemma 4 and its proof (pp. 79 to 81, TASK-SET and BEST-TASK) already establish positive unique optimal task totals and assignment by marginal value times productivity for general CES tasks. Theorem 3 and Appendix C.3, Theorem 4(ii) (pp. 47 and 92), connect optimal assignments to competitive allocations. Appendix C.2 (p. 91) explains why the task technology can violate Assumption 2 and why its unit exponent falls outside Proposition 3.

The later extension in §7.1 (p. 48, before Proposition 7) multiplies $F^{\mathrm T}$ by $S(m,\bar y_*)/m$. Any common positive factor fixed across assignments preserves their ranking and efficiency ratios. Here coordination time is already deducted in $h_i$. We charge it once. If the assignment itself changes overhead, the following cutoff need not apply.

### Proposition 1. Cutoff and splits

An optimum exists and its totals $(X^*,Y^*)$ are unique and positive. A feasible assignment with positive totals is optimal **if and only if**, at its own ratio $s=X/Y$,

$$
t_i=
\begin{cases}
1 & r_i>s^2,\\
0 & r_i<s^2,\\
\text{any share in }[0,1] & r_i=s^2.
\end{cases}
$$

There is always an optimum with at most one worker splitting time. Every optimum has that property unless at least two workers tie at the cutoff and the tied group supplies positive amounts of both tasks.

**Proof.** Continuity on a compact box gives existence. Equal time gives positive output, while either empty task gives zero. At positive totals, the derivative with respect to $t_i$ is

$$
\frac{2B_iY^2}{(X+Y)^2}(r_i-s^2).
$$

The signs give necessity, including the one-sided conditions at the endpoints. For sufficiency, for any $s>0$ and feasible totals $(U,V)$,

$$
\frac{2(U+s^2 V)}{(1+s)^2}-H(U,V)
=\frac{2(U-sV)^2}{(1+s)^2(U+V)}.
\tag{1}
$$

The cutoff maximizes $U+s^2 V$ worker by worker, and $(X,Y)$ makes the gap in (1) zero. Any other optimum must have the same linear value and satisfy $U=sV$, which pins down both totals. A worker who produces one more unit of writing gives up $r_i$ units of coding. When coding is plentiful, the team values that extra writing at $s^2$ units of coding and may want even a fast coder to write. This is an internal tradeoff, with no market price implied.

Only the cutoff group $T$ can split. With $s_*=X^*/Y^*$, its total coding contribution $D$ is fixed by $X^*$ and the strict coders. Its writing contribution is $\sum_{i\in T}B_i-D/s_*^2$. Thus we can consolidate any splits by filling coding capacities in any order within $T$ until $D$ is reached. At most the last worker used for coding splits. At $D=0$ or $D=\sum_{i\in T}A_i$ nobody in the group splits. Strictly between these endpoints, giving every tied worker share $D/\sum_{i\in T}A_i$ splits them all optimally. An entirely unsplit optimum exists exactly when some subset of $T$ has coding capacities summing to $D$, including the empty subset. $\square$

**Computation.** Sort $r_1\ge\cdots\ge r_n$, breaking ties arbitrarily. Form prefix sums $P_j=\sum_{i\le j}A_i$ and suffix sums $Q_j=\sum_{i>j}B_i$. Scan the following candidates.

1. After $j$ full coders, $0<j<n$, accept $(P_j,Q_j)$ if $r_j\ge(P_j/Q_j)^2\ge r_{j+1}$.
2. For marginal worker $j$, put $k=\sqrt{r_j}$. Set all earlier shares to one and later shares to zero. Solve $P_{j-1}+A_j t_j=k[Q_j+B_j(1-t_j)]$, giving

$$
t_j=\frac{k(Q_j+B_j)-P_{j-1}}{A_j+kB_j}.
$$

Accept if $0\le t_j\le1$. Endpoints may duplicate a candidate. Consolidation in sorted order ensures a candidate exists, and the cutoff proves every accepted candidate optimal. The scan is linear after sorting.

### Identical workers, copies and mirror specialists

For identical rates $(x,y)$, the cutoff requires $X/Y=\sqrt{x/y}$ since both tasks must be staffed. The aggregate fraction of productive hours spent coding and output per productive hour are respectively

$$
\tau=\frac{\sqrt y}{\sqrt x+\sqrt y},\qquad
f(x,y)=\frac{2xy}{(\sqrt x+\sqrt y)^2}.
$$

Everyone can use $\tau$, or the team can consolidate. One AI with $u$ productive hours produces $u f(x,y)$. Two identical copies with $v$ hours each produce $2v f(x,y)$ in total, $v f(x,y)$ per copy. At $v=u$ parallel copies double output in the same elapsed period by doubling productive hours. At $2v=u$ total output is unchanged. Forcing one copy onto each task gives $v H(x,y)$, optimal only if $x=y$.

For mirror specialists $(a,b),(b,a)$ with $a>b>0$ and $c>0$ productive hours each, full specialization gives $(X,Y)=c(a,a)$. The cutoff is one, strictly between their ratios. Two generalists $(g,g)$ with $d>0$ hours each need only balance aggregate time.

| Team | Optimal task totals | Final output | Per agent | Per productive agent-hour |
| --- | --- | --- | --- | --- |
| Mirror specialists | $c(a,a)$ | $ca$ | $ca/2$ | $a/2$ |
| Generalists | $d(g,g)$ | $dg$ | $dg/2$ | $g/2$ |

The specialists win in total exactly when $c/d>g/a$, with equality giving a tie. Over one paid hour each, $0<c,d\le1$ and the per-agent column also gives output per paid agent-hour. Even if $a>g$, enough time lost to coordination can leave the specialists behind in total. A single generalist AI with one productive hour produces $g/2$, so the corresponding comparison for the pair of specialists is $ca$ against $g/2$.

## 1b. How good are simple rules?

For a rule producing $(U,V)$ define efficiency $E=H(U,V)/H^*$ and fractional loss $1-E$, where $H^*=H(X^*,Y^*)$. The scan gives the exact denominator. Equivalently, (1) and the cutoff give

$$
H^*=\frac{2\sum_i\max\{A_i,s_*^2 B_i\}}{(1+s_*)^2},
\qquad
E=\frac{UV(1+s_*)^2}{(U+V)\sum_i\max\{A_i,s_*^2 B_i\}}.
\tag{2}
$$

Thus the following guarantees require less information than computing the exact loss. All comparisons hold productive hours fixed across assignments.

### Proposition 2. Sharp efficiency guarantees

1. **Equal time** gives $E_{\rm eq}=AB/[(A+B)H^*]>1/2$. It is optimal exactly when $x_i=y_i$ for every worker. The supremum loss is $1/2$.
2. **Own stronger task** assigns each worker full time to the higher rate, resolving exact ties either way. An empty task gives zero efficiency. Otherwise relabel tasks so that the assigned totals are $U\ge V>0$, with coding abundant. Put $R=U/V$ and $q=\min_{i:t_i=1}r_i$ in these labels. The rule is optimal exactly when $R\le\sqrt q$. For $R>\sqrt q$ its sharp guarantee is

$$
E_{\rm own}\ \ge\ \frac{R(1+\sqrt q)^2}{(R+1)(R+q)}
=1-\frac{(R-\sqrt q)^2}{(R+1)(R+q)}.
\tag{3}
$$

3. **Task leaders.** Give each task to a different worker who leads on that task, with two workers and equal productive hours. Label the larger total $U$ as before. Let $b$ be the coding leader's writing rate divided by the writing leader's writing rate. The rule is optimal exactly when $b\le1/R$. When it fails, efficiency equals the right side of (3) at $q=R/b$. Given only $R$, the sharp guarantee is

$$
E_{\rm lead}\ \ge\ \frac12+\frac{\sqrt R}{1+R}.
\tag{4}
$$

The infimum over distinct strict leaders is $1/2$. For either specialization rule the exact efficiency is $2UV/[(U+V)H^*]$, with $U$ the sum of assigned coding capacities and $V$ the sum of assigned writing capacities.

**Proof for equal time.** The totals are $(A/2,B/2)$. At any optimum $X^*<A$ and $Y^*<B$ because both tasks use time and rates are positive. Hence $H^*<H(A,B)$, twice equal-time output. Optimality with everyone splitting requires every $r_i=(A/B)^2$. Their $B_i$-weighted mean is $A/B$, forcing $A/B=1$. The converse follows from the cutoff.

For the mirror pair equal time gives $c(a+b)/2$, a shortfall of $c(a-b)/2$ and fractional loss $(a-b)/(2a)$. Sending $b/a$ to zero proves sharpness. With $(9,1),(1,9)$ the outputs are $5c$ and $9c$. Equal time loses $4/9$ of the optimum, while specialization raises output by $80\%$ relative to equal time. Against two $(5,5)$ generalists the specialists win if $c/d>5/9$.

This comparison uses the normalization in Imas, Koh and Legg (2026), Appendix C, opening paragraph (p. 90) and final paragraph (p. 93). Under constant returns the mean-skill technology gives $F=H(A,B)$ with hours as masses. Equal time yields $F/2$ (in general $F/n$ for $n$ tasks). Their inequality $F\le 2F^{\mathrm T}$ follows from feasibility of equal time. Our strict reverse comparison $F^{\mathrm T}<F$ follows from positive rates and the two time uses. With one hour each, the introductory competence score of five for either pair is per worker before scaling. Five is also the pair's **total** equal-time output in task units.

**Proof for own strengths.** Every writer has $r_i\le1\le R^2$. The cutoff therefore reduces to $q\ge R^2$. If this fails, the assignment still maximizes the linear objective $X+qY$, since all coders have $r_i\ge q$ and writers have $r_i\le q$. Applying (1) with $s=\sqrt q$ gives

$$
H^*\le\frac{2(U+qV)}{(1+\sqrt q)^2}.
$$

Division gives (3). Equality requires keeping $X+qY$ maximal and reaching $X/Y=\sqrt q$. Only workers of ratio $q$ can move at constant linear value. Shifting $z$ units of their coding output to obtain $z/q$ more writing gives $U-z=\sqrt q(V+z/q)$. Hence equality holds precisely when

$$
\sum_{i:t_i=1,\ r_i=q} A_i \ \ge\ \frac{U-\sqrt q\,V}{1+1/\sqrt q}.
$$

For any $R>\sqrt q$ and $q\ge1$, take one-hour workers $(R,R/q)$ and $(1/p,1)$ with $p>1$, assigning the first to coding. If $q=1$ this specifies the tie choice. All coding capacity can move at constant linear value, so (3) is sharp even with two workers.

Even a fixed strict edge on both tasks gives no positive uniform guarantee. Take $N$ copies of $(q,1)$ and one $(1,q)$, all with one hour and the same fixed $q>1$. Here $R=N$. The same transfer among coders attains (3) for $N>\sqrt q$, and efficiency tends to zero. Equal time therefore beats specialization by individual strength for large $N$, while specialization wins for the mirror pair at $N=1$.

Near the cutoff the loss is small. If $R\le(1+\epsilon)\sqrt q$ for $\epsilon\ge0$, loss is at most $(\epsilon/(1+\epsilon))^2$. For $R>\sqrt q$ this follows from (3) since the denominator exceeds $R^2$, and below the cutoff the loss is zero.

For tied workers, the test applies to each chosen full-time assignment. To choose the best such resolution, minimize $|U-V|$ among attainable assignments, since $U+V$ is fixed and $H$ increases as the gap shrinks. If ties may split, use their time to balance totals if possible, otherwise put all tied capacity on the short side. Balance then satisfies the cutoff, and in the unbalanced case the full-time test still applies.

**Proof for task leaders.** Divide capacities by $V$. The rows are $(R,b)$ and $(e,1)$ with $0<b\le1$ and $0<e\le R$. Equal hours make the rate comparisons valid for capacities. The writer has $r_2=e\le R\le R^2$. The coder needs $q=R/b\ge R^2$, yielding the stated test. When it fails, $R\le q<R^2$ and the same linear bound applies because $e\le q$. It binds because the sole coder supplies all $U$ at ratio $q$. The right side of (3) increases with $\sqrt q$ up to $R$ (the derivative has the sign of $R-\sqrt q$). Substitution of $q=R$ gives (4).

For $R>1$, take $e=1/2$ and $b$ approaching one from below. Once $b>1/R$, shifting the first worker along the same linear frontier attains (3), so efficiencies approach (4) with strict leaders. At $b=1$ the bound is attained if the second worker gets the tied writing task. At $R=1$ all such assignments are optimal. Taking $R$ arbitrarily large proves the unconditional infimum. $\square$

For example, with $(3,1/2),(2,1)$ both workers prefer coding by their own rates. The distinct leaders staff both tasks, yet $1/2>1/3$ so a split improves on them. If one worker strictly leads both tasks, taking both one-hour maxima from that person requires two hours. Ties across workers permit the leader rule whenever one can select different maximizers. Equal hours matter. With rates $(2,1),(1,2)$ and remaining hours $1,\delta$, the leaders' output tends to zero as $\delta\downarrow0$, while the first worker alone can split and deliver $f(2,1)>0$.

### Corollary. Rounding one split

Consolidate first. If worker $j$ splits at $t\in(0,1)$, put $u=A_j/X^*$ and $v=B_j/Y^*$. Holding all other shares fixed, the better full-time endpoint loses at most $uv\,t(1-t)\le uv/4$ of optimal output. Thus if each of the worker's capacities is at most $\eta$ times the corresponding optimal total, loss is at most $\eta^2/4$.

**Proof.** A change $\Delta$ in the share preserves $X+s_*^2Y$, with $u=s_*v$ by the cutoff. Substitution in (1) gives fractional loss

$$
\frac{uv\,\Delta^2}{1+(u-v)\Delta}.
$$

At $\Delta=-t,1-t$ both denominators are positive. Weight the two numerators and denominators separately by $1-t,t$. The weighted denominator is one and the weighted numerator is $uv\,t(1-t)$. The smaller ratio cannot exceed this ratio of sums. For $0<\eta\le1$, take a one-hour worker $(\eta,\eta)$ and a mirror pair with $a=1-\eta/2$ and $0<b<a$. Specializing the pair and splitting the first worker equally gives optimal totals $(1,1)$ by the cutoff. Both endpoints lose exactly $\eta^2/4$. With just one worker both endpoints give zero. $\square$

The sorted construction, split characterization and sharp rule comparisons are refinements relative to Imas, Koh and Legg (2026). We make no priority claim beyond that comparison. Delegation and review would make time available for production depend on the chosen workflow. The bounds here compare assignments on the same fixed budgets.
