# Does a market reach the efficient ownership?

The Econ Office

Our paper finds the division of jobs among firms that uses the fewest hours. This note asks what free entry delivers instead, when each firm writes its own software and sells in a market. It is scoping work. The numerics are in [`analysis/market`](../analysis/market/README.md).

Each result carries a label. **Proved** means the proof is below or in the cited part of our supplement. **Checked numerically** means we computed it at $S=10^4,10^6,10^8$. **Conjectured** means neither.

## What happened to the three guesses

| guess | outcome |
|---|---|
| G1. At $\tau=0$ and $a>\beta$, about $(1+a-\beta)/(\eta(a-\beta))$ firms in every large market | **Survives only with constant-elasticity demand**, and as the integer part. If demand is finite at a zero price, the number of firms grows without bound. For some parameters no pure equilibrium exists. |
| G2. At $\tau>0$ and $a>\beta$, the number of firms grows like $Q^{(1-p)/(2-p)}$ and shares vanish | **Survives**, for any smooth demand. With the true cost function the growth rate is proved for every pure equilibrium, and the constant is pinned to a range. Existence is checked numerically only. |
| G3. A licence needs no more hours than a merger, and strictly fewer in large markets when $\beta>0$ | **Survives**, and needs no condition on $a$. The gain comes from who reviews, though, and not from who owns. |

The most surprising proved result is Corollary 6. Take $\tau=0$, $a>\beta$ and demand that is finite at a zero price. Then the share of all hours that the market wastes tends to one.

## 1. Setting

**Costs.** As in the paper, a firm with $b$ jobs pays

$$F(b)=\min_{z\ge0,\;N\in\mathbb N,\;D>0}\Bigl\{z+\frac{N+\tau b+bH(z)}{D}\Bigr\},\qquad D=1-r_N\,bH(z),\quad r_N=\frac{1-\epsilon}{N}+\epsilon N^{\beta-1},$$

with $H(z)\sim cz^{-a}$. Write $E(b)=F(b)-\tau b$ for overhead and $f(b)=F(b)/b$. The supplement gives:

- (C1) $E$ is continuous and nondecreasing, and $E\ge1$.
- (C2) If $a>\beta$, then $E(b)\sim Lb^p$, where $p=1/(1+a-\beta)$ at $\tau=0$ and $p=2/(2+a-\beta)$ at $\tau>0$ (`app:overhead`).
- (C3) If $a>\beta$ and either $\beta<1$ or $\tau>0$, one firm is the unique cheapest allocation of every large $Q$ (`app:single`). At $(\beta,\tau)=(1,0)$ this also needs $-zH'/H>1$ eventually, which holds for mixed teams.
- (C4) If $a<\beta$, then $f\to\infty$, so $f$ attains its minimum $f_*>\tau$ at a finite output (`app:replication`).

Put $\delta=1-p$. So $\delta=\frac{a-\beta}{1+a-\beta}$ at $\tau=0$ and $\delta=\frac{a-\beta}{2+a-\beta}$ at $\tau>0$.

**Demand and firms.** The wage is 1 and demand is $S\,D(P)$. Inverse demand is $P(Q/S)$. In the leading case $D=P^{-\eta}$. There are many identical potential firms, and software is private.

**Equilibrium.** Firms choose outputs at the same time. A *Cournot equilibrium* is an output profile in which no active firm gains by changing its output or leaving, and no inactive firm gains by entering while the others' outputs stay fixed. This is entry as in Novshek (1980). In the alternative, *two-stage entry*, firms first enter and then play Cournot. We take its outcome to be the largest number of firms that can all be active without losses. Results 1, 2, 5, 7 and 8 use the first definition. Result 3 treats both.

**A caution about $F$.** The number of teams is an integer, so $F$ is only piecewise smooth, and $E\sim Lb^p$ does not imply $F'(b)\sim\tau+pLb^{p-1}$. We therefore solve the smooth benchmark first. For the true $F$ we then use only comparisons between outputs $b$ and $\lambda b$, because (C1) and (C2) do give

$$E(\lambda b)/E(b)\to\lambda^p\quad\text{as }b\to\infty,\text{ uniformly for }\lambda\text{ in compact subsets of }(0,\infty).\tag{1}$$

## 2. Smooth benchmark: $F(b)=\tau b+Kb^p$, $D=P^{-\eta}$

Here $0<p<1$ and a firm's share is $s=x/Q$.

### Result 1. Active firms are equal (proved)

*In every Cournot equilibrium all active firms produce the same output.*

*Proof.* The first-order condition and nonnegative profit are

$$P(1-s/\eta)-\tau=pKx^{-\delta},\qquad P-\tau\ge Kx^{-\delta}.$$

Together they give $Ps/\eta\ge\delta(P-\tau)$. At the market's $P$ and $Q$, the first condition says $\psi(x)=pK$ with $\psi(x)=(P-\tau)x^\delta-\frac{P}{\eta Q}x^{1+\delta}$. This $\psi$ rises until $Ps/\eta=\frac{\delta}{1+\delta}(P-\tau)$ and falls strictly afterwards. Every active firm is on the falling part, so all have the same $x$. ∎

### Result 2. Local conditions are enough (proved)

*Let $\eta\delta<1$ and let rivals produce $Q_->0$ with $P(Q_-)>\tau$. An output that satisfies the first-order condition and earns nonnegative profit is a global best response. If $\eta\delta\ge1$ and $\tau>0$, the same holds once $P(Q_-)$ is close enough to $\tau$. If $\eta\delta>1$ and $\tau=0$, a firm's profit is unbounded and there is no equilibrium.*

*Proof.* Marginal profit is $x^{-\delta}(G(x)-pK)$ with $G(x)=x^\delta\bigl(P(1-s/\eta)-\tau\bigr)$. Since $d\ln Q/d\ln x=s$ and $ds/d\ln x=s(1-s)$,

$$xG'(x)=x^\delta\{P\,\varphi(s)-\delta\tau\},\qquad \varphi(s)=\delta-\frac{(2+\delta)s}{\eta}+\frac{(1+1/\eta)s^2}{\eta}.$$

Let $\eta\delta<1$.

- If $\eta<1$, outputs with $s\ge\eta$ have negative marginal profit, and $\varphi(\eta)=-(1-\eta)<0$.
- If $\eta\ge1$, then $\varphi(1)=(1-1/\eta)(\delta-1/\eta)\le0$.

So $\varphi$ is convex, positive at $0$ and nonpositive at the right end of the relevant range. It falls until its first zero and is nonpositive after it. Where $\varphi>0$, both $P$ and $\varphi$ fall in $x$, so $P\varphi-\delta\tau$ changes sign exactly once, from positive to negative. Hence $G$ rises from $0$ and then falls, and marginal profit is negative, then possibly positive, then negative. Profit starts at $0$, falls, may rise to one local maximum, and falls again. A stationary point with nonnegative profit must be that maximum, and it is at least as good as producing nothing.

Let $\eta\delta\ge1$ and $\tau>0$, so $\eta>1$. For $s\le1$, $\varphi(s)\le\delta-ks$ with $k=(1+\delta-1/\eta)/\eta>0$. For any fixed $\sigma>0$ and $s\ge\sigma$, either $\varphi\le0$ or $P\varphi\le P(Q_-)(\delta-k\sigma)$, which is below $\delta\tau$ when $P(Q_-)$ is close to $\tau$. For small $s$, $\varphi$ is positive and falling, as before. Again there is one sign change.

If $\eta\delta>1$ and $\tau=0$, revenue grows like $x^{1-1/\eta}$ and cost like $x^{1-\delta}$, with $1-1/\eta>1-\delta$. ∎

A monopolist ($Q_-=0$, $\eta>1$, $\eta\delta<1$) has $G(x)=x^\delta(P(1-1/\eta)-\tau)$. Wherever this is positive it is decreasing, because $x^\delta P\propto x^{\delta-1/\eta}$. Its first-order condition is therefore also sufficient.

### Result 3. No delivery time: a fixed number of firms, or none (proved)

*Let $\tau=0$, $\eta\delta<1$ and $\bar n=\dfrac1{\eta\delta}=\dfrac{1+a-\beta}{\eta(a-\beta)}$.*

*(a) $n$ firms can all be active, without losses or profitable deviations by any of them, exactly when $n$ is an integer with $1/\eta<n\le\bar n$. Two-stage entry gives $\lfloor\bar n\rfloor$ firms at every $S$.*

*(b) No outsider wants to enter exactly when also $n\,b_n\ge(\bar n-1)\bar b$, where*

$$\Bigl(\frac{b_n}{\bar b}\Bigr)^{1/\eta-\delta}=\Bigl(\frac{\bar n}{n}\Bigr)^{1/\eta}\frac{1-1/(\eta n)}{p}.$$

*The $n$ that satisfy (a) and (b) are consecutive integers ending at $\lfloor\bar n\rfloor$, or there are none. The set does not depend on $S$.*

*(c) If $(1/\eta,\bar n]$ contains no integer, no Cournot equilibrium exists at any $S$. The interval has length $1/(\eta(a-\beta))$.*

*(d) For fixed $n$, $Q\propto S^{1/(1-\eta\delta)}$ and $P\propto S^{-\delta/(1-\eta\delta)}$.*

*Proof.* (a) By Result 1 outputs are equal. The first-order condition is $P(1-1/(\eta n))=pKb^{-\delta}$, which needs $n>1/\eta$. Since $Pb^\delta\propto b^{\delta-1/\eta}$ is strictly decreasing, it has one solution $b_n$. Profit is nonnegative when $P\ge Kb^{-\delta}$, that is when $1-1/(\eta n)\le p$, or $n\le\bar n$. Result 2 rules out other deviations.

(b) An entrant facing $Q_-=nb_n$ gains from some $x$ exactly when $\max_xx^\delta(S/(Q_-+x))^{1/\eta}>K$. The maximum is at $x/(Q_-+x)=\eta\delta=1/\bar n$, and its value falls in $Q_-$. Let $\bar b$ be the output at which $\bar n$ firms (treated as a real number) break even. Then $Q_-=(\bar n-1)\bar b$, $x=\bar b$ gives exactly $K$. So entry does not pay when $nb_n\ge(\bar n-1)\bar b$. Dividing the first-order condition by $\bar b$'s break-even condition gives the formula for $b_n/\bar b$. Finally,

$$\frac{d\ln(nb_n)}{d\ln n}=\frac{1}{1/\eta-\delta}\Bigl(\frac1{\eta n-1}-\delta\Bigr)>0\quad\text{for }n<\bar n+1/\eta,$$

so if $n$ passes, every larger integer up to $\bar n$ passes.

(c) follows from (a), and (d) from the first-order condition. ∎

An example for (c) is mixed teams with $a=2$, $\beta=0$ and $\eta=0.8$, where the interval is $(1.25,\,1.875]$.

The proof also shows a selection problem. When two integers pass (b), simultaneous entry has two equilibria, and G1's formula names only the larger.

### Result 4. Positive delivery time: unbounded entry (proved)

*Let $\tau>0$. The largest number of firms that can be active without losses satisfies*

$$n(S)\sim\Bigl(\frac{\tau\,Q^{\delta}}{\eta\,\delta K}\Bigr)^{1/(1+\delta)},\qquad Q\sim S\tau^{-\eta}.$$

*So $n\propto S^{\delta/(1+\delta)}=S^{(1-p)/(2-p)}$, for every $\eta>0$.*

*Proof.* With $n$ equal firms put $m=(P-\tau)b^\delta/K$ and $\kappa=Pb^{1+\delta}/(\eta KQ)$. The first-order condition is $\kappa=m-p$, and nonnegative profit is $m\ge1$, that is $\kappa\ge\delta$. The proof of Result 1 gives $P-\tau\le P/(\eta\delta n)$, so $P\to\tau$ whenever $n\to\infty$. Using $b=Q/n$, $\kappa\ge\delta$ then reads $n\le(1+o(1))\,(\tau Q^\delta/(\eta\delta K))^{1/(1+\delta)}=:(1+o(1))\,n_0$.

Conversely, evaluate $n_0$ at $Q=S\tau^{-\eta}$ and take $n=\lfloor(1-\varepsilon)n_0\rfloor$ and $b=S\tau^{-\eta}(1-t)/n$. The three terms $P-\tau\approx\tau t/\eta$, $P/(\eta n)$ and $pKb^{-\delta}$ are all of order $1/n$ when $t$ is. Marginal profit is negative at $t=0$, where $P=\tau$, and positive at $t=M/n$ with $M$ large, so the first-order condition holds at some $t=O(1/n)$. There $\kappa\to\delta(1-\varepsilon)^{-(1+\delta)}>\delta$, so profit is positive, and Result 2 makes it an equilibrium among these firms. Let $\varepsilon\to0$. ∎

With $\delta=1$, a pure fixed cost, this is the familiar $\sqrt S$.

## 3. The true cost function, $a>\beta$

### Result 5. A price floor makes entry unbounded (proved for every equilibrium; existence checked numerically)

**Assumption (floor).** *$D(\tau)$ is finite and positive, $D$ is strictly decreasing where positive, and $D$ is continuously differentiable near $\tau$ (from the right if $\tau=0$) with $-\infty<D'(\tau)<0$. If $\tau=0$, the price is zero when output exceeds $S\,D(0)$.*

This covers every smooth demand when $\tau>0$. When $\tau=0$ it covers linear and exponential demand, and excludes constant elasticity.

*Let $a>\beta$, and consider any sequence of Cournot equilibria as $S\to\infty$. Then $P\to\tau$ and $Q/S\to D(\tau)$. The ratio of any two active firms' outputs tends to one uniformly, and the number of firms satisfies*

$$\Bigl(\frac{\delta}{\bar\kappa}\Bigr)^{\frac1{1+\delta}}\le\liminf\frac{n}{n_0},\quad\limsup\frac n{n_0}\le1,\qquad n_0=D(\tau)\Bigl(\frac{S^{\delta}}{\delta L|D'(\tau)|}\Bigr)^{\frac1{1+\delta}},$$

*where $\bar\kappa>\delta$ is the larger root of $\kappa+p=(1+\delta)(\kappa/\delta)^{\delta/(1+\delta)}$. In particular every share tends to zero.*

*Proof.* Write $y=Q/S$, $M=P-\tau$ and $g=1/|D'(\tau)|$.

*Price.* An entrant with $x=\sqrt S$ must not profit, so $P(y+S^{-1/2})-\tau\le E(\sqrt S)/\sqrt S\to0$, which gives $\liminf y\ge D(\tau)$. An active firm earns $bM-E(b)\ge0$, so $M>0$ and $y<D(\tau)$. Hence $y\to D(\tau)$ and $M\to0$. Also $b\ge E(b)/M\ge1/M$, so all active outputs diverge uniformly and (1) applies to them.

*Shares vanish.* Suppose an active firm halves its output. For some $k>0$, $P(y-h)-P(y)\ge kh$ for all $0\le h\le y/2$ and large $S$, by the slope near $\tau$ and monotonicity. So $\frac b2\bigl(M+\frac{kb}{2S}\bigr)-E(b/2)\le bM-E(b)$. As $E$ is nondecreasing, $b/S\le 2M/k\to0$.

*Scaled inequalities.* Put $m=Mb/E(b)\ge1$ and $\kappa=gb^2/(S\,E(b))$. The last bound gives $\kappa=O(m)$. For fixed $\lambda$, a change of output by $(\lambda-1)b$ moves $y$ by $o(1)$, so the new price margin is at least $M-g(\lambda-1)b/S-o(b/S)$. (At $\tau=0$ and $y>D(0)$ the price is zero, which is above the linear extrapolation, so the bound still holds.) No profitable deviation and no profitable entry then give, for each fixed $\lambda>0$,

$$\lambda m-\lambda(\lambda-1)\kappa-\lambda^p\le m-1+o(1+\kappa),\qquad \lambda m-\lambda^2\kappa-\lambda^p\le o(1+\kappa).\tag{2}$$

*$m$ is bounded.* If $m\to\infty$ along a subsequence, divide (2) by $m$ and let $\kappa/m\to q$. The first inequality becomes $(\lambda-1)(1-\lambda q)\le0$ for all $\lambda$, so $q=1$. The second at $\lambda=\frac12$ becomes $\frac14\le0$, a contradiction.

*Limits.* Along a subsequence $(m,\kappa)$ converges. The first inequality in (2) is an equality at $\lambda=1$, so the derivative in $\lambda$ vanishes there, and $m-\kappa=p$. With $m\ge1$, $\kappa\ge\delta$. The second gives $m\le\min_\lambda(\lambda\kappa+\lambda^{p-1})=(1+\delta)(\kappa/\delta)^{\delta/(1+\delta)}$, with the minimum at $\lambda=(\delta/\kappa)^{1/(1+\delta)}$. Substituting $m=\kappa+p$ gives a linear function of $\kappa$ below a concave power. At $\kappa=\delta$ it holds strictly ($1<1+\delta$), and it fails for large $\kappa$. So $\kappa\le\bar\kappa$.

*Equal outputs.* Let another active firm produce $\rho b$. By the bounds on $\kappa$, $\rho$ stays in a compact set. In the limit both firms satisfy $m-\kappa=p$, so $\rho^\delta m-\rho^{1+\delta}\kappa=m-\kappa$. The left side is strictly decreasing for $\rho\ge\delta m/((1+\delta)\kappa)$. Since $\kappa\ge\delta>\delta p$, this threshold is below $1$ when computed at either firm. So both are on the decreasing branch and $\rho=1$.

*Count.* $\kappa\sim g\,b^{1+\delta}/(LS)$ and $n\sim S\,D(\tau)/b$, so $n\sim n_0(\delta/\kappa)^{1/(1+\delta)}$ with $\delta\le\kappa\le\bar\kappa$. ∎

The upper end, $n\sim n_0$, is zero profit. Two-stage entry selects it in the smooth benchmark. For exponential demand, mixed teams, $\beta=\tau=0$ and $S=10^8$, $n_0\approx970$, and the computed count is 974.

Growth exponents, $\delta/(1+\delta)$:

| | exponent of $S$ | pure, $\beta=0$ | mixed, $\beta=0$ |
|---|---|---:|---:|
| $\tau>0$ | $\frac{a-\beta}{2(1+a-\beta)}$ | 1/6 | 1/3 |
| $\tau=0$, demand finite at zero price | $\frac{a-\beta}{1+2(a-\beta)}$ | 1/4 | 2/5 |

**Not proved.** We do not show that an exact equilibrium exists. The kinks in $F$ can create small profitable adjustments of order $o(E(b))$. In all floor cases in `market.csv` a symmetric equilibrium passed a grid search over deviations, and no entrant gained.

### Corollary 6. How much the market wastes (proved)

*Let (C3) and the assumptions of Result 5 hold. Compare hours in equilibrium with the fewest hours that serve the same $Q$.*

*(a) Overhead exceeds its minimum by a factor $\sim n^\delta$, which grows like $S^{\delta^2/(1+\delta)}$.*

*(b) If $\tau>0$, wasted hours vanish as a share of all hours.*

*(c) If $\tau=0$, wasted hours are a share $1-(1+o(1))n^{-\delta}\to1$ of all hours. The market uses hours of order $S^{1/(1+\delta)}$, and the minimum is of order $S^{1-\delta}$.*

*Proof.* The planner uses one firm, with overhead $\sim LQ^p$. Equilibrium overhead is $\sim nLb^p=n^{1-p}LQ^p$. This is (a). Overhead per job is at most $M\to0$, while delivery takes $\tau$ per job, which gives (b). At $\tau=0$ overhead is all hours, which gives (c). The orders follow from $n\propto S^{\delta/(1+\delta)}$ and $b\propto S^{1/(1+\delta)}$. ∎

Part (c) is about a share. Hours per job still tend to zero in the market, and the absolute waste per job becomes small. Without delivery time there is nothing else for the waste to be small relative to. A larger $a$ makes it worse. As $\delta\to1$, market hours approach order $\sqrt S$ while the minimum approaches a constant order.

| numbers from `market.csv`, $\beta=0$ | $S=10^4$ | $10^6$ | $10^8$ |
|---|---:|---:|---:|
| pure, $\tau=0$, exponential: firms | 8 | 29 | 96 |
| waste share of all hours | 51% | 68% | 78% |
| mixed, $\tau=0$, exponential: firms | 24 | 154 | 974 |
| waste share of all hours | 88% | 96% | 99% |
| mixed, $\tau=0.05$, $\eta=0.8$: firms | 10 | 46 | 212 |
| waste share of all hours | 16% | 4.6% | 1.1% |
| waste relative to minimum overhead | 2.3 | 5.8 | 13.6 |

### Result 7. Constant elasticity at $\tau=0$ (necessary conditions proved; existence checked numerically)

*Let $a>\beta$, $\tau=0$ and $D=P^{-\eta}$ with $\eta\delta\ne1$, and consider Cournot equilibria along $S\to\infty$. For large $S$ the number of firms is an integer $n$ with $1/\eta<n\le\bar n$, outputs are asymptotically equal, and condition (b) of Result 3 holds. If no integer satisfies these conditions, or if $\eta\delta>1$, then no Cournot equilibrium exists at any sufficiently large $S$, symmetric or not.*

*Proof.* An entrant with $x=\sqrt S$ must not profit, so $(S/(Q+\sqrt S))^{1/\eta}\le E(\sqrt S)/\sqrt S\to0$. Hence $Q/S\to\infty$ and $P\to0$, and $b\ge1/P\to\infty$ for every active firm. Put $m=Pb/E(b)\ge1$ and let $s$ be the firm's share. By (1), for each fixed $\lambda>0$,

$$\lambda m(1+(\lambda-1)s)^{-1/\eta}-\lambda^p\le m-1+o(1),\qquad \lambda m(1+\lambda s)^{-1/\eta}\le\lambda^p+o(1).$$

The second at $\lambda=1$ bounds $m$, because $s\le1$. In the limit the first is an equality at $\lambda=1$, so $m(1-s/\eta)=p$. With $m\ge1$ this gives $s\ge\eta\delta$, which is impossible if $\eta\delta>1$, and otherwise leaves at most $\bar n$ firms. In the limit $m\propto b^\delta$ across firms, so the argument of Result 1 applies and shares are equal, $s=1/n$. Then $1-1/(\eta n)=p/m>0$ gives $n>1/\eta$. The limit of the entry condition is condition (b). Since $n$ is an integer from a finite set, a sequence of equilibria with $S\to\infty$ would have a subsequence on which $n$ is constant and these limits hold. This gives the last claim. ∎

Two qualifications matter.

- **The limit is a poor guide when $\beta>0$.** With pure teams, $\beta=0.25$ and $\eta=0.45$, $\bar n=11.1$. We compute six firms at all three sizes, because the local elasticity of $E$ at the equilibrium output is still 0.68 when $S=10^8$, against $p=0.8$.
- **Existence.** If $n$ satisfies (a) and (b) strictly, the power-law outputs are an approximate equilibrium of the true game. The gain from any deviation is $o(E(b))$: for $\lambda$ in a compact set by (1) and Result 2, for small $\lambda$ because $E(\lambda b)\ge k\lambda^pE(b)$ for some $k>0$ outweighs revenue of order $\lambda$, and for large $\lambda$ because $1-1/\eta<p$. An exact equilibrium is **conjectured**. In `market.csv` one is found in every such case except mixed teams with $\beta=0$ and $\eta=0.8$, where Result 7 says there is none.

*Waste at the same output.* With $n$ firms the share wasted tends to $1-n^{-\delta}$, and is constant in $S$. Treating $n=\bar n$ as a real number, it is $1-(\eta\delta)^\delta$.

### Why the two cases differ

With constant elasticity a lower price always brings in proportionally as many new buyers, so the market keeps pace with the scale economies. With a floor, demand stops responding. Output per firm is then limited by how fast the market grows, and the price margin a firm gives up by expanding falls to zero. Vives (2008) gives finiteness conditions of this kind: the inverse elasticity of demand must be bounded, and here it is unbounded at the floor, once price is measured net of delivery time.

## 4. Review costs win: $a<\beta$

### Result 8. The market is nearly efficient (proved for every equilibrium; existence checked numerically)

*Let $f$ attain its minimum $f_*$ at a finite $b_*$ with $\liminf_{b\to\infty}f(b)>f_*$; by (C4) this covers $a<\beta$. Let $D$ be continuously differentiable near $f_*$ with $D(f_*)>0>D'(f_*)$. In any sequence of Cournot equilibria, $P=f_*+O(1/S)$, outputs are bounded above and away from zero, $n$ is of order $S$, and total wasted hours are $O(1)$.*

*Proof.* An entrant with $b_*$ must not profit, so $P(Q+b_*)\le f_*$. Active firms do not lose, so $P(Q)\ge f(b_i)\ge f_*$. Inverse demand has slope $O(1/S)$ there, so $P(Q)=f_*+O(1/S)$. Then $f(b_i)\le f_*+o(1)$. This bounds $b_i$ above because $f$ is higher at large outputs, and away from zero because $f(b)\ge1/b$. With $Q\sim S\,D(f_*)$, $n$ is of order $S$. Wasted hours are at most $\sum_ib_i(f(b_i)-f_*)\le Q(P-f_*)=O(1)$. ∎

Pure teams with $\beta=1$ have 15, 628 and 61,914 firms at $\eta=0.45$, $\tau=0$, and waste of 6.5%, 0.003% and 0.0001%.

So the market fails where the paper finds that one firm is efficient, and does well where the paper finds that many are.

The boundary $a=\beta$ falls under Result 8 when some finite plan beats the large-firm unit cost (`app:boundary`). Otherwise it is open.

## 5. A planner who also chooses output

*Constant elasticity, $\tau=0$, smooth benchmark (proved).* The planner sets $P=F'(Q)$ with one firm. Since $(S/Q)^{1/\eta}Q^\delta$ is $pK$ for the planner and $pKn^\delta/(1-1/(\eta n))$ in equilibrium,

$$\frac{Q_{\text{planner}}}{Q_{\text{market}}}=\Bigl(\frac{n^\delta}{1-1/(\eta n)}\Bigr)^{\eta/(1-\eta\delta)}.$$

The condition $\eta\delta<1$ is also the planner's second-order condition. The ratio is constant in $S$ and can be large. Here output is a first-order part of the failure. For $\eta\le1$ consumer surplus is infinite, so only differences in surplus have meaning.

*Floor case, true $F$ (proved).* Both outputs are asymptotic to $S\,D(\tau)$. By moving from the market price to the floor, buyers and firms gain at most about $\tfrac12S|D'(\tau)|M^2=\frac{m^2}{2\kappa}E(b)$. That is the overhead of a bounded number of firms, while duplicated overhead is $\sim nE(b)$. So the loss is almost all duplication, and too little output is a fraction $O(1/n)$ of it.

## 6. Price competition

**Contestable market.** An entrant can choose any price $P'$ and sell any quantity up to $S\,D(P')$, before the incumbent responds and with nothing sunk. An incumbent's price is *sustainable* if it covers the incumbent's cost and no entrant can profit at that price or a lower one.

**Result 9 (proved).** *Let $f$ be strictly decreasing and $D$ continuous, and suppose the prices $P$ with $P\ge f(S\,D(P))$ have a smallest positive element $P^*$. Then one firm charging $P^*$ and serving $S\,D(P^*)$ is sustainable. It earns zero, and it serves its output with the fewest possible hours. With $D=P^{-\eta}$ and $a>\beta$, such a $P^*$ exists at every large $S$ if $\tau>0$, or if $\tau=0$ and $\eta\delta<1$.*

*Proof.* By continuity $P^*=f(S\,D(P^*))$. An entrant at $P'<P^*$ with $q'\le S\,D(P')$ has $f(q')\ge f(S\,D(P'))>P'$ and loses. At $P'=P^*$ it earns at most zero. A decreasing $f$ gives $\sum F(b_i)>F(\sum b_i)$ for any split. For existence, the set is closed within $P>0$, and it contains $P=\tau+1$ at large $S$ because $f\to\tau$. It stays away from zero: if $\tau>0$ because $f>\tau$, and if $\tau=0$ because $f(SP^{-\eta})\sim LS^{-\delta}P^{\eta\delta}$ as $P\to0$, which exceeds $P$ when $\eta\delta<1$. ∎

$f$ is strictly decreasing for $H=(1+z)^{-a}$ with $a\ge1$ at every $\beta$ (`app:othertech`), so for mixed teams. For pure teams with $\beta<a$ we have not proved it. (C3) only says that one firm is cheapest, which does not rule out an entrant who serves part of the market. If $\eta\delta>1$ and $\tau=0$, ever lower prices at ever larger volumes pay and there is no $P^*$.

Contestability is a strong assumption here. Development is the cost, and it is naturally paid before selling. If $z$ is sunk first and firms then compete in prices, a second identical firm expects no margin and stays out. The result is one firm charging a monopoly price, as in Dasgupta and Stiglitz's discussion of Bertrand competition. We have not worked this case out with the true $F$ (**conjectured**). Hours are then minimal for the output served, but output is too low.

So the ownership the market reaches depends on how firms compete. Quantity competition duplicates software, and price competition does not.

## 7. Licensing

**Contract and timing.** One developer pays $z$ hours and announces a fee $\phi$ per job. One-team licensees then enter freely and take the price as given. Each uses the same software, reviews only its own exceptions, and pays its own setup, delivery and review hours. Software quality is verifiable, copying is prevented, and review needs no one outside the licensee. The fixed part of the fee is zero, because a fixed fee would push licensees above the cheapest size.

Write $F_\beta$ for the cost function at reporting exponent $\beta$. Since $r_N=1/N$ at $\beta=0$, $F_0$ is the cost with local review.

### Result 10. A licence against a merger (proved)

*(a) The fewest total hours with one developer and one-team licensees serving $Q$ are exactly $F_0(Q)$, and $F_0(Q)\le F_\beta(Q)$ for every $Q$. They are equal at $\beta=0$.*

*(b) For $\beta>0$ and any $a>0$, $F_0(Q)<F_\beta(Q)$ at every large $Q$. At any $Q$ the inequality is strict unless one team is optimal under local review.*

*(c) For $0<\beta<a$, merged overhead divided by licensed overhead tends to infinity. The licensed exponent is $1/(1+a)$ at $\tau=0$ and $2/(2+a)$ at $\tau>0$.*

*Proof.* (a) With $N$ licensees at $q=Q/N$, total hours are $z+N\frac{1+q(\tau+H)}{1-qH}=z+\frac{N+\tau Q+QH}{1-QH/N}$, the objective of $F_0$. Equal loads are optimal by the supplement's argument for sites. As $r_N\ge1/N$, every plan feasible for $F_\beta$ is feasible for $F_0$ and costs no more.

(b) If a plan optimal for $F_\beta$ has $N\ge2$, then $r_N>1/N$ and the same plan costs strictly less under $F_0$. If it has $N=1$, its cost is the least one-team cost, which is above $F_0(Q)$ unless one team is optimal there. One team needs $QH(z)<1$, so $z\ge kQ^{1/a}$ for some $k>0$. If $\tau>0$ its overhead is also at least $z+\tau Q^2H(z)\ge k'Q^{2/(1+a)}$. Licensed overhead is $O(Q^{1/(1+a)})$ at $\tau=0$ and $O(Q^{2/(2+a)})$ at $\tau>0$, both smaller orders. So one team is not optimal at large $Q$.

(c) is (C2) at $\beta$ and at $0$. ∎

Ranking of hours at the same large $Q$ (proved, with one-firm optimality under (C3)):

| | fewest | | most |
|---|---|---|---|
| $0<\beta<a$ | licence | one merged firm | several separate libraries |
| $a<\beta$ | licence | separate libraries at the cheapest size | one merged firm |

When $a<\beta$ the gap is of the same order as all hours above delivery: separate firms pay $(f_*-\tau)Q$ in overhead, and licensing pays a smaller order.

**This is not a result about ownership.** A merged owner who tells its sites to review only their own exceptions also pays $F_0$. Our comparison assumes that common ownership brings cross-site review and a licence does not. If that review is chosen freely, nobody would choose it in this model. If it is required, for instance by liability that follows the software, it may follow the licence too. Then licences and mergers cost the same. The same caveat applies to local review in the paper, where common ownership has no cost advantage. [`review-scope.md`](review-scope.md) lets owners choose the scope and counts the losses that review prevents.

### Who gains

Let $v(z)=\min_q\frac{1+q(\tau+H(z))}{q(1-qH(z))}$ be a licensee's least hours per job. Free entry gives $P=\phi+v(z)$ and zero profit for licensees.

**Result 11 (proved up to rounding of the number of licensees).** *At any given $(P,Q)$, a developer's best profit from licensing is at least its profit from producing $Q$ itself. At fixed $(P,Q)$ the developer keeps the whole saving.*

*Proof.* Licensing profit is $(P-v(z))Q-z$. At the $z$ optimal for $F_0(Q)$, $z+v(z)Q\le F_0(Q)$, because $v$ is the least hours per job. So profit is at least $PQ-F_0(Q)\ge PQ-F_\beta(Q)$. ∎

So in this model the developer licenses whenever $\beta>0$ and the market is large. Buyers gain only if a lower marginal cost makes the developer expand, which needs an interior monopoly price ($\eta>1$ with constant elasticity) or competition among developers.

**Competing developers.** If each developer commits to a number of licensed jobs, its cost is $F_0$ up to rounding, and Results 1–7 hold with $\beta$ set to zero. Three consequences follow.

- *Constant elasticity, $\tau=0$.* The bound on developers is $\frac{1+a}{\eta a}$, which is below the bound $\frac{1+a-\beta}{\eta(a-\beta)}$ on integrated firms when $0<\beta<a$.
- *Floor.* The number of developers grows faster than the number of integrated firms would, because $\delta$ is larger. Overhead per job is of order $S^{-\delta/(1+\delta)}$ and is therefore lower. The number of firms is thus a misleading measure of waste.
- *$a<\beta$.* Without licences $n$ is of order $S$. With them, developers are bounded in number (constant elasticity, $\tau=0$) or have diverging output each (floor), while producers stay one-team firms. Software concentrates and production does not.

## 8. A better development technology

Raise $a$ with $\beta$, $\tau$ and $\eta$ fixed, and compare growth rates in $S$. The constants $K$ and $L$ also depend on $a$, so these are not statements about a fixed market. All are **proved** as statements about the formulas above.

| | constant elasticity, $\tau=0$ | floor |
|---|---|---|
| number of firms | bound $\bar n=\frac1\eta\bigl(1+\frac1{a-\beta}\bigr)$ falls towards $1/\eta$ | growth exponent $\frac\delta{1+\delta}$ rises towards 1/2 |
| price | falls faster in $S$, as $S^{-\delta/(1-\eta\delta)}$ | margin over $\tau$ falls faster, as $S^{-\delta/(1+\delta)}$ |
| waste relative to minimum overhead | bounded | grows faster, as $S^{\delta^2/(1+\delta)}$ |

At $\tau=0$ with constant elasticity and $n=\bar n$ as a real number, the waste share $1-(\eta\delta)^\delta$ rises until $\delta=1/(e\eta)$ and then falls. Its largest value is $1-e^{-1/(e\eta)}$, if that $\delta$ is below one.

So the sign of the effect of $a$ on the number of firms depends on demand. Below $a=\beta$ the market has order $S$ firms. Just above it, it has either a large constant number or slowly growing entry.

## 9. What fails or stays open

1. G1 as first stated. It needs constant elasticity down to a zero price, an integer in $(1/\eta,\bar n]$ and the entry condition. When $\beta>0$ the formula can still be far off at $S=10^8$.
2. Existence of an exact pure equilibrium with the true $F$ when $a>\beta$ or $a<\beta$.
3. The constant in Result 5 under simultaneous entry. Several growth paths may coexist.
4. Sustainability of one firm under price competition for pure teams with $\beta<a$.
5. Mixed strategies, unequal firms at finite $S$, sequential moves, product differentiation and spillovers. Each could change the number of firms.
6. The knife edges $\eta\delta=1$ at $\tau=0$, and $a=\beta$ when no finite plan is cheapest.

## 10. Is this worth a paper?

**Our answer: not as a separate paper.** It could support one proposition and a page of discussion in Section 6, or the start of a different paper about licensing and the scope of review.

**The strongest case against.** At $\tau=0$ our smooth benchmark is Dasgupta and Stiglitz (1980) with new labels. They let unit cost fall with research spending as $x^{-\alpha}$. Minimizing $x+kbx^{-\alpha}$ gives cost proportional to $b^{1/(1+\alpha)}$, which is ours with $\alpha=a-\beta$. Our derivation of their count is then $\bar n=(1+\alpha)/(\eta\alpha)$, the G1 formula. That the count does not depend on market size in their constant-elasticity example is stated by Vives (2008). Tandon (1984) has a count independent of size, a planner who wants one firm, and fewer firms with better technology, under linear demand and a different cost function. Entry beyond the social optimum when firms duplicate overhead is Mankiw and Whinston (1986). G2 is fixed-cost Cournot with exponent $\delta/(1+\delta)$ in place of 1/2. Asking whether the number of firms stays finite as markets grow is the programme of Shaked and Sutton (1983) and Sutton (1991), and Vives (2008) has finiteness conditions. A referee could fairly say that once the paper supplies $E\sim Lb^p$, everything in Sections 2 to 4 is an exercise.

What we would put on each side, in our judgment:

| piece | how much is old |
|---|---|
| fixed number of firms, integer part | Dasgupta and Stiglitz, relabelled |
| too many firms, duplicated software | Mankiw and Whinston, and Tandon |
| growth under a floor | standard mechanism; the exponent in $a,\beta,\tau$ is ours |
| waste share tending to one (Corollary 6c) | we found no earlier statement, but it follows in a few lines from a standard mechanism |
| necessary conditions without marginal cost (Results 5 and 7) | technique; useful because teams are integers |
| market efficient when $a<\beta$ | the usual competitive limit of Cournot with U-shaped average cost (Novshek 1980) |
| licence uses fewer hours than a merger | the comparison of review scope is ours; licensing itself has a large literature (Kamien and Tauman 1986; Katz and Shapiro 1986) |

**The case for.** One sentence is useful to readers of the paper: the market duplicates software in the same region where the paper says one firm is efficient, and is nearly efficient in the region where the paper says many firms are. The licensing section shows that the alternative to duplication need not be a single giant firm. Both are short.

**What would change our answer.** A model in which cross-site review is chosen, and depends on who is liable for software errors, would make Result 10 about ownership and not about an assumption. Evidence on whether AI software costs resemble the floor case or the constant-elasticity case would make Corollary 6 more than a limit. Neither exists here.

**Sources.** We read Vives (2008) and pages 395–397 of Tandon (1984). Of Dasgupta and Stiglitz (1980) we saw only the abstract page, so the mapping above is our derivation and the remark about Bertrand competition is from memory. Novshek (1980), Mankiw and Whinston (1986), Shaked and Sutton (1983), Sutton (1991), Kamien and Tauman (1986) and Katz and Shapiro (1986) are cited for their general results from abstracts, search results or memory. All of these must be read before anything here is published.

- Dasgupta, P. and J. Stiglitz (1980). Industrial structure and the nature of innovative activity. *Economic Journal* 90(358), 266–293.
- Kamien, M. and Y. Tauman (1986). Fees versus royalties and the private value of a patent. *Quarterly Journal of Economics* 101(3).
- Katz, M. and C. Shapiro (1986). How to license intangible property. *Quarterly Journal of Economics* 101(3).
- Mankiw, N. G. and M. Whinston (1986). Free entry and social inefficiency. *RAND Journal of Economics* 17(1).
- Novshek, W. (1980). Cournot equilibrium with free entry. *Review of Economic Studies* 47(3), 473–486.
- Shaked, A. and J. Sutton (1983). Natural oligopolies. *Econometrica* 51(5).
- Sutton, J. (1991). *Sunk Costs and Market Structure*. MIT Press.
- Tandon, P. (1984). Innovation, market structure, and welfare. *American Economic Review* 74(3), 394–403.
- Vives, X. (2008). Innovation and competitive pressure. *Journal of Industrial Economics* 56(3), 419–469.
