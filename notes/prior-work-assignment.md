# Prior results on assignment and buyer entry

The Econ Office

Published allocation results give the cutoff and an optimum with at most one split. For Q1, the useful comparison is how task imbalance and skill margins jointly limit the loss from specialization. For Q4, the sales bound already appears in discrete choice. The question is which buyer histories clear the market at both observed prices while preserving the value distribution.

## Q1. How much does assignment improve a team?

Let worker $i$ have one divisible hour and positive rates $(a_i,b_i)$. Write $F(x,y)=2xy/(x+y)$ for the harmonic mean of task totals and $F^*$ for its optimum.

[Imas, Koh and Legg (2026)](https://arxiv.org/pdf/2611.05417v1#page=79), §7.1, Lemma 4 and its proof (pp. 79–80), Theorem 4(ii) (p. 92), give the supporting task prices. Since $F_y/F_x=(x/y)^2$, workers with $a_i/b_i>(x^*/y^*)^2$ do task one. Those below the cutoff do task two. Only ties can split.

Treat hours as divisible goods and the two tasks as recipients with additive utilities. [Bogomolnaia et al. (2017 revision)](https://arxiv.org/pdf/1608.01540v2#page=4), Lemma 1(a), p. 4, proof §6.1.1, represents **every efficient utility vector** by an acyclic allocation. Two shared hours would form a four-edge cycle. The harmonic optimum is efficient, so this preserves both totals even with repeated ratios. [Sandomirskiy and Segal-Halevi (2022)](https://arxiv.org/pdf/1908.01669v3#page=10), Corollary 2.4 and Lemma 2.5, pp. 10–11, give the ratio rule and a constructive sharing bound. With identical workers, several can split at another optimum.

### How well do simple rules perform?

These guarantees are deductions for Q1.

- Equal time produces $F(\sum a_i,\sum b_i)/2$. Each sum caps one optimal coordinate, so equal time guarantees half the optimum. Rates $(1,\epsilon),(\epsilon,1)$ approach equality as $\epsilon\downarrow0$. Appendix C, p. 93 of [Imas, Koh and Legg (2026)](https://arxiv.org/pdf/2611.05417v1#page=93) gives the normalization and the feasibility inequality $F_{\rm equal}\le F^*$. The reverse factor follows immediately from [Huang et al. (2025)](https://arxiv.org/pdf/2504.13430v1#page=33), Appendix C.1, Lemma 27, p. 33. Uniform division gives each recipient its all-goods value divided by the number of recipients, even with unequal totals.
- Each worker choosing their own higher rate maximizes $x+y$. If the resulting totals are $X\ge Y$, the guarantee is $F(X,Y)/F^*\ge 4XY/(X+Y)^2$ by the arithmetic mean bound. It can be zero even with large individual advantages if all favor one task. For $Y>0$, let $k$ be the minimum $a_i/b_i$ among those assigned to the larger task, relabeled task one. The rule maximizes $x+t y$ for every $1\le t\le k$. Put $t=\min\{k,(X/Y)^2\}$. Maximizing the harmonic mean under that one budget gives

  $$
  F^*\le \frac{2(X+tY)}{(1+\sqrt t)^2}.
  $$

  Thus $k\ge(X/Y)^2$ suffices for optimality. Below that threshold, equality in the bound is possible with rates $(X,X/k)$ and $(c,Y)$, $0<c<Y$. Assign the first worker to task one initially, then transfer time until $x/y=\sqrt k$. At $k=1$ this uses a tie.

- If distinct leaders each work a full hour on their respective task and the other workers are idle, their output guarantees $1/n$ of optimum for $n$ workers. Each coordinate is at least $1/n$ of its feasible maximum. This factor is tight in the limit. Give one worker rates $(R,1-\epsilon)$, another $(1,1)$ and the rest $(1,1-\epsilon)$. Spending $1/\sqrt R$ of the first hour on task one and all remaining time on task two approaches $2n$ as $R\to\infty$ then $\epsilon\downarrow0$, while the leaders approach 2. Distinct leaders alone give no size-independent guarantee.

Two close comparisons use different objectives. [Liew and Zhang (2008)](https://www.ie.cuhk.edu.hk/fileadmin/staff_upload/soung/Journal/LiewZhangTWireless08.pdf#page=4), Theorems 2–3 and Property 1, pp. 3449–50, optimize **sum of logs** across wireless users. Their solution improves weakly on equal airtime for each user and uses a first-power throughput ratio in (8)–(9). [Bertsimas, Farias and Trichakis (2012)](https://web.mit.edu/~dbertsim/www/papers/Fairness/On%20the%20Efficiency-Fairness%20Trade-off.pdf#page=6), pp. 2239–40, 2243, Theorems 1–2, include the harmonic optimizer at $\alpha=2$. For equal individual maxima they bound losses in the sum and minimum at fair allocations. Q1 evaluates harmonic output at the sum maximizer.

## Q2–3. Whose time does delegation use, and when does switching pay?

[Kelly (1997)](https://www.statslab.cam.ac.uk/~fpk1/elastic.pdf#page=3), corrected text, §2, pp. 2–4, (7)–(9), prices routes that consume several scarce resources jointly. A used route has minimum summed shadow cost. Replace binary link use by hours per accepted unit, including review, and marginal utilities by the gradient of concave final output. The same optimality conditions support divisible activities.

[Ide and Talamàs (2025)](https://www.journals.uchicago.edu/doi/full/10.1086/737233), §III.A, require $h$ units of solver time per referral, giving $hn(z)(1-z)=1$ for workers of knowledge $z$. Each autonomous AI copy uses one compute unit. Q2 can specify which participants spend time at each step. Parallel copies add capacity. On a serial job, successive durations add even when different participants work.

For additive costs and taskwise qualification, use the offline problem in [Borodin, Linial and Saks (1992)](https://www.cs.toronto.edu/~bor/Papers/optimal-online-algorithm-for-metrical-task-systems.pdf#page=2), pp. 746–47. Models are states and infeasible tasks cost infinity. Minimize over initial states to make the first choice free. If path $P$ costs $C(P)$ plus $h$ per switch, the gain over the best single model at cost $C_0$ is identically $\max_P[C_0-C(P)-hk(P)]$ for $k(P)$ switches. A quality constraint on the whole path may require tracking additional state.

[Demirer et al. (2026, v2)](https://arxiv.org/pdf/2606.15960v2#page=31), (10), Proposition 3, pp. 30–31, already optimize manual steps versus AI chains with multiplicative success probabilities by dynamic programming. [Parashar et al. (2026, v1)](https://arxiv.org/pdf/2610.19292v1#page=8), p. 8, (3) and Figure 4, derive a break-even call count for switching down under cache pricing. Q3 isolates specialization at fixed quality and rentals. Constant fees abstract from direction and context length.

## Q4. Who gets the freed specialist slots?

**Market expansion can coexist with switching.** [Imas, Koh and Legg (2026)](https://arxiv.org/pdf/2611.05417v1#page=10), Figure 4, column 1 and Table 4 (p. 105), already illustrate AI serving a previously empty niche. Aggregate market demand leaves individual histories open.

The closest capacity comparison is [Farronato and Fradkin (2022)](https://andreyfradkin.com/assets/airbnb_welfare_paper.pdf#page=30), p. 1805 (9), Table 6, panel B and pp. 1811–13. They distinguish substitution at observed hotel prices from removing Airbnb and letting hotels respond. On high-occupancy nights they report 33 million hotel rooms sold both with and without Airbnb at displayed precision. Their [Appendix Table E19](https://andreyfradkin.com/assets/airbnb_welfare_paper_appendix.pdf#page=38) reports that 87% of Airbnb bookings on those nights would not have become hotel bookings under reoptimization. These are model counterfactuals with differentiated demand and rising hotel costs near capacity. Rounded totals cannot establish exact replacement.

[Bellégo and Enache (2026)](https://onlinelibrary.wiley.com/doi/full/10.1002/jae.70016), §4.3, Result 3, find no expansion from a strictly inferior entrant within a nest as within-nest substitution becomes perfect. Inferiority there concerns mean utility. In Q4 a cheaper service of lower quality is strictly preferable for basic jobs because excess quality has no value.

[Bratu, Harjunen and Saarimaa (2023)](https://doi.org/10.1016/j.jue.2022.103528), §3, pp. 2–3, trace moves into new housing back through successive origin units. A mover can leave others in the old home. In [Q4, Proposition 1](q4-entry.md#4a-market-clearing-and-buyer-histories), each basic client switching to cheaper AI vacates exactly one slot. With $H$ slots filled twice, no exits and only high-standard clients using specialists afterward, each vacancy admits one new high-standard buyer. Total entry equals AI sales $A$ by counting. If occupancy changes, net entry equals $A$ plus the change in occupied slots.

**The upper bounds are familiar.** [Capéau, De Sadeleer and Maes (2026)](https://doi.org/10.1007/s00355-025-01597-8), Proposition 3, (48)–(49) ([v4, p. 29](https://arxiv.org/pdf/2303.02645v4#page=29)), give sharp transition bounds from marginal discrete choices under stable tastes and price changes. For a permissible switch, (49) caps its probability by the smaller marginal. Here the same arithmetic applies with a newly available offer. Among eventual customers, the before rows (specialist, none) and after columns (specialist, AI) both have margins $(H,A)$. The off-diagonals coincide and range from zero to $\min(H,A)$ before imposing clearing.

Let $s$ be the switcher mass. With the value marginal $\mu$, restrict to $v\ge p_1$, where $r<p_1<p_0$ are the AI, new specialist and old specialist prices. The top and middle bands split by requirement as follows.

| Value | High | Basic |
|---|---:|---:|
| $v\ge p_0$ | $H-s$ | $s$ |
| $p_1\le v<p_0$ | $s$ | $M-s$ |

Here $M=\mu([p_1,p_0))$. This is the same two-by-two bound with margins $(H,M)$, as in [Imai and Lu (2005 draft)](https://imai.fas.harvard.edu/research/files/coarse.pdf#page=7), §2.2, (2)–(3). The price thresholds reveal the margins. A compatible overall high-standard share cannot distinguish these tables.

**What remains for [Q4, Proposition 2](q4-entry.md#4b-what-prices-and-volumes-identify)** is equilibrium feasibility and attainment. Strict crossing excludes $s=0$. With sales and prices alone every $0<s\le\min(H,A)$ works. With the required local support and top mass, $0<M\le A<M+\mu([r,p_1))$ permits every $0<s\le\min(H,M)$. Constant type fractions within each band preserve the entire atomless marginal and both crossings, including at the upper endpoint.

We found no exact match for the conditional skill bound, the two-leader guarantee or the joint equilibrium and marginal restrictions. Both Q1 bounds take short arguments. Coverage of scheduling and rationed services is incomplete. All cited results were checked in full texts, using the linked versions for page and theorem numbers.
