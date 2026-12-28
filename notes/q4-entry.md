# Q4. Who buys for the first time?

The Econ Office

A buyer who needs a specialist can gain access even when AI fails that buyer's quality test. A former client with a simpler job may switch to AI, freeing a slot. With all slots filled and no exits, AI sales count first-time buyers exactly. How many of those buyers use AI is a separate question.

Imas, Koh and Legg (2026) already show a previously unserved niche opening to AI (§§2.1 to 2.3, Figure 4, column 1). Their example has inverse demand $0.3(1-Q/(200N))$ on the positive branch, with $N=1$ in the niche and a deep market in the large-$N$ limit. Human labor initially goes to the deep market. In the minimal AGI calculation, AI matches average standalone human competence and coordination. AI-only firms serve the niche and all fourteen humans still work in the deep market. Table 4 in Appendix E.4 reports niche output of $65.259$ at a demand price of $0.202112$. Appendix E.2 distinguishes internal prices from demand prices and cautions that the calculations do not prove convergence to the displayed allocations.

We replace the single aggregate demand schedule per market in §3.2 of Imas, Koh and Legg (2026) with linked buyer histories and two quality requirements in one market. We take the available services as given. Assumption 1 restricts production and scale, and Assumption 2 adds a representation in terms of mean capabilities. The allocation in §7.1 and Appendix C divides factor time across tasks to produce a final good. Neither exercise assigns buyers to suppliers by quality requirement. Here $r$ prices a completed AI job, whereas §3.2 uses $r$ for machine rental.

## 4a. Market clearing and buyer histories

Follow the same atomless population of finite mass, first with specialists alone and then with AI available too. Each buyer has one potential job per period, a fixed value $v\ge 0$ in money and a fixed requirement, basic or high. Buyers know their own characteristics, posted prices and which services qualify. They maximize $v$ less price over qualifying offers and can abstain for zero. Extra quality earns no premium. There are no switching costs. Entry means buying only in the second period.

One slot completes one job of either kind. Specialists offer all $H>0$ slots per period at any relevant price and charge a common price. AI can complete any mass of basic jobs at the posted price $r\ge 0$ and cannot qualify for high standards. Prices are per job. Count only completions that meet the buyer's requirement. Equilibrium fills the slots, serves all AI orders and respects individual choices, allowing any clearing split between equally good offers.

Let $B(p)$ and $T(p)$ be the masses with $v\ge p$ among basic and high-standard buyers respectively, and write $D=B+T$. Assume the value distribution has no atoms, so participation ties have zero mass and demands are continuous. Suppose $T(0)>H$ and each demand below crosses $H$ strictly, meaning above $H$ at every lower price and below $H$ at every higher price.

$$
D(p_0)=H,\qquad T(p_1)=H.
$$

Continuity and vanishing tails give existence, and strict crossing gives uniqueness. Assume $B(p_1)>0$, hence $0<p_1<p_0$. The price $p_1$ clears the slots with high standards alone.

**Proposition 1 (prices, sales and transitions).** The specialist price after AI entry and the mass of AI orders are

$$
p(r)=\min\{p_0,\max\{p_1,r\}\},\qquad
A(r)=
\begin{cases}
B(r) & 0\le r<p_1,\\
D(r)-H & p_1\le r\le p_0,\\
0 & r>p_0.
\end{cases}
$$

There are no exits. Total entry is $A(r)$. In the main case $0<r<p_1$, write $A=A(r)$ and $s=B(p_0)$. Up to null sets the histories are

| Requirement | Value | Before | After | Mass |
|---|---|---|---|---|
| Basic | $v\ge p_0$ | Specialist | AI | $s$ |
| Basic | $r\le v<p_0$ | None | AI | $A-s$ |
| High | $v\ge p_0$ | Specialist | Specialist | $H-s$ |
| High | $p_1\le v<p_0$ | None | Specialist | $s$ |

Everyone else abstains twice. Thus $s$ is both the mass switching to AI and the mass entering through specialists. The remaining $A-s$ enter directly through AI.

*Proof.* At a specialist price $p<r$ the slots face demand $D(p)$, requiring $p=p_0$. At $p>r$ they face $T(p)$, requiring $p=p_1$. At $p=r$ the necessary and sufficient condition is

$$
T(r)\le H\le D(r).
$$

This holds precisely on $[p_1,p_0]$. Allocate $H-T(r)$ basic buyers to specialists and the rest of the willing basic buyers to AI. Atomlessness permits the split. This proves the price and volume formulas, with specialist volumes $T(p(r))$ high and $H-T(p(r))$ basic. Without strict crossing, the same demand tests apply but a flat segment at $H$ can support several prices.

The cheapest qualifying price for each group weakly falls, so every former buyer still buys. For $r<p_1$ all former basic clients strictly prefer AI because the specialist premium buys them no extra value. High-standard entrants number

$$
T(p_1)-T(p_0)=H-T(p_0)=B(p_0).
$$

This gives the histories above and extends to $r=0$.

At a price tie $p_1\le r\le p_0$, put $b=B(r)-B(p_0)$ and $d=T(r)-T(p_0)$. The $b+d=A(r)$ entrants include $d$ high-standard buyers who must take slots. If $z$ old basic buyers switch, the slots they vacate must admit these $d$ and another $z-d$ basic entrants. Hence

$$
d\le z\le\min\{B(p_0),b+d\}.
$$

Every such split works. Choose $z$ former basic clients for AI and $z-d$ new basic clients for specialists. The other $b+d-z$ entrants use AI. At $r=p_1$ all old basic clients switch since $d=B(p_0)$. At $r=p_0$ no one switches or enters. Above $p_0$ the initial allocation persists. $\square$

### What the count measures

For any pair of allocations starting without AI, let $S_0,S_1$ count occupied slots, $E$ entrants and $X$ exits. Counting buyers both by history and by supplier gives

$$
E-X=S_1+A-S_0,\qquad E=A\ \Longleftrightarrow\ S_0-S_1=X.
$$

With unchanged occupancy, equality requires and follows from zero exits. Fixed capacity alone is insufficient. For instance, give specialists a reservation price $c\in(p_1,p_0)$, allowing them to leave slots idle at $c$. For $r<p_1$, all $H$ sell initially, but only $T(c)<H$ sell afterward at $c$. Lower prices attract no supply and higher prices cannot fill capacity. Nobody exits, yet entry falls short of AI sales by $H-T(c)$.

In the main case spending changes by $rA-(p_0-p_1)H$. The count alone gives no sign for that change. Buyers weakly gain under the stated preferences, but valuing the gains and computing total surplus require values and resource costs. Slots measure jobs. Employment would require a staffing model.

### From transfer fees to sales

For a fixed, finite, nonempty menu of paths $P$ that meet the basic requirement only, let $C(P)$ be production cost per completion at fixed input prices, excluding fees for $k(P)$ transfers at $h\ge 0$ each. Suppose suppliers can repeat any path at constant unit cost with unlimited inputs, using no specialist slots. With free entry, price taking, interchangeable qualifying services and no other costs or markups, the competitive supply offer is

$$
r(h)=\min_P\{C(P)+h k(P)\}.
$$

Any higher price invites profitable supply, any lower price cannot support positive sales, and at the minimum any quantity breaks even on a minimizing path. At zero sales this is an available offer, not an observed transaction price. The production comparison in Q3 alone does not imply these market conditions.

Lowering $h$ weakly lowers the offer and weakly raises sales. A path with no transfers may keep the minimum unchanged. Even a strictly cheaper offer leaves sales unchanged above $p_0$. For a price cut within $[p_1,p_0]$, extra sales equal the mass of both groups in the newly affordable value interval. Below $p_1$ only basic buyers count. Split a cut across boundaries and add these nonnegative increments. Sales stay flat exactly when every applicable increment is zero.
