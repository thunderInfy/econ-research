# Can faster AI service leave fewer customers served?

The Econ Office

Suppose accountants already use AI to prepare both complex and simple tax returns. An upgrade saves time on both, especially on complex returns. The fee for a complex return falls. Can the fee for a simple return rise enough that fewer people get their taxes done professionally?

Yes. New customers with complex returns can bid up the hourly wage. Even after the time saving, each new customer may take as much of an accountant's day as several departing customers used to take. The number served can fall even if accountants work more hours.

In [*Q4. Who buys for the first time?*](q4-entry.md) (§4a, Proposition 1), we start without AI. Specialists fill the same number of slots before and after AI arrives. AI uses no slots, so its sales equal the increase in customers even if some former clients switch to AI.

A simple bound survives if AI needs supervision. At one hour per job, specialists serve $H$ customers in $H$ hours. If they still use $H$ hours and no job takes more than one, they must serve at least $H$. Here both assisted services already have customers and take less than an hour per job, so the initial count exceeds $H$.

## Who pays more?

We follow a fixed population of finite mass. Each buyer has one potential job per period, a fixed requirement and a fixed money value $v\ge0$. Direct service takes one specialist hour and qualifies for everyone. High-standard buyers ($T$) require direct service. Each basic group $j=1,2$ can also use its own AI-assisted service. Its hours per job fall from $s_j$ to $u_j$, with $0<u_j<s_j<1$. Other resource costs stay at $r\ge0$ per assisted job.

Everyone takes prices as given. With free entry and constant returns, suppliers charge unit cost. At wage $w$ and hours per assisted job $c=s$ or $u$, the cheapest qualifying prices are

$$
p_T=w,\qquad p_j=\min\{w,r+c_jw\}.
$$

Extra quality has no value. Buyers in group $i\in\{1,2,T\}$ take the cheapest qualifying offer if $v-p_i\ge0$ and otherwise abstain for zero. Each group's values are atomless, so demand $D_i(p)$, the mass with $v\ge p$, is continuous and participation ties have zero mass.

Fix specialist supply at $H>0$ hours. We require positive clearing wages $w_0,w_1$ before and after the upgrade. At both dates all orders are filled and each assisted service sells a positive quantity at a strict discount, $r+c_jw<w$. Wherever both discounts hold, hours demanded are

$$
L_c(w)=D_T(w)+\sum_{j=1}^2 c_jD_j(r+c_jw).
$$

For $(c,t)=(s,0),(u,1)$ we require strict crossings for all sufficiently small $\delta>0$,

$$
L_c(w_t-\delta)>L_c(w_t)=H>L_c(w_t+\delta).
$$

As wages rise, participation weakly falls and basic buyers can switch only from direct to assisted service. Hours demanded therefore never increase, even allowing any split at an offer tie. Each strict crossing gives a globally unique clearing wage.

## When can the customer count fall?

Write $a_j=s_j/u_j$ and label groups so $a_1\ge a_2$. Let $Q_0,Q_1$ count customers across all groups. Fix $H,r,s,u$. **Some admissible demand system gives $Q_1<Q_0$ if and only if $a_1>a_2$ and $u_1>s_2$.** The job with the larger percentage saving must still take longer than the other took before. Over all demand systems satisfying the assumptions above,

$$
\inf\frac{Q_1}{Q_0}=
\begin{cases}
s_2/u_1 & \text{if } a_1>a_2 \text{ and } u_1>s_2,\\
1 & \text{otherwise}.
\end{cases}
$$

**The wage interval.** Let $x_i,y_i$ denote old and new sales. Filling all old orders would save specialists $S=\sum_{j=1}^2(s_j-u_j)x_j>0$ hours. At $w_0$ the upgrade deepens both discounts. The wage rises exactly when $L_u(w_0)>H$. Equivalently, at the old wage the extra orders must take more than $S$ hours with the upgraded AI,

$$
\sum_{j=1}^2 u_j[D_j(r+u_jw_0)-x_j]>S.
$$

For $m=w_1/w_0$, the price change for group $j$ is $u_jw_0(m-a_j)$. If $m\ge a_1$, nobody's price falls, so orders use at most $H-S$ hours, contradicting clearing. If $m\le a_2$, both basic groups weakly expand. Clearing gives $y_T-x_T=S-\sum_{j=1}^2u_j(y_j-x_j)$, so

$$
Q_1-Q_0=S+\sum_{j=1}^2(1-u_j)(y_j-x_j)>0.
$$

Identical percentage improvements therefore always raise the count at fixed hours.

**Entry and exit.** If $a_2<m<a_1$, group 1 pays less while group 2 and high-standard buyers pay more. Among buyers with values between their group's prices, those in group 1 start buying and those in groups 2 and $T$ stop. Thus $E=y_1-x_1$ counts entrants and $X=x_2-y_2$, $Y=x_T-y_T$ count exits. On retained jobs specialists save $R=(s_1-u_1)x_1+(s_2-u_2)y_2>0$ hours. Each exit frees the full time the job used to take. Hence

$$
u_1 E=R+s_2 X+Y,\qquad
u_1(Q_1-Q_0)=R+(s_2-u_1)X+(1-u_1)Y.
$$

Each high-standard exit frees more than enough time for one entrant. If $u_1\le s_2$, the count strictly rises even at equality since $R>0$. If $u_1>s_2$, only group 2 exits can reduce the count, and $X\le Q_0$ gives $Q_1/Q_0>s_2/u_1$. Thus neither infimum is attained.

**Sharpness.** Suppose $a_1>a_2$ and $u_1>s_2$. Choose $a_2<m<a_1$. For small $\epsilon>0$ use these shares of $H$ in group order $(1,2,T)$.

$$
\text{Old}\quad(\epsilon,1-3\epsilon,2\epsilon)
\qquad
\text{New}\quad(1-2\epsilon,\epsilon,\epsilon).
$$

Divide hours by time per job to get sales. Group 1 expands and the others shrink for $\epsilon<1/(3+a_2)$. As $\epsilon\to0$, totals approach $H/s_2$ and $H/u_1$, so the count falls for sufficiently small $\epsilon$.

To approach $Q_1/Q_0=1$ for any technology pair, choose $1<m<a_2$. Again in order $(1,2,T)$ use

$$
\text{Old}\quad(\epsilon,\epsilon,1-2\epsilon)
\qquad
\text{New}\quad(2\epsilon,2\epsilon,1-4\epsilon).
$$

Both basic groups expand, high-standard sales fall and both totals approach $H$.

In either construction $w_0>\max_j r/(1-s_j)$ ensures strict discounts at both wages, with $w_1=mw_0$. Each group buys more at its lower price. For each group, draw straight lines from $(0,M)$ through both observations in increasing price order to zero at a higher price. Keep demand zero thereafter. Taking $M>H/\min_j u_j$ gives a fixed finite population with values uniform within each segment. Demand declines strictly around both observations, so both markets clear with strict crossings.

## Surplus and access

Total surplus equals the value of completed jobs less labor costs and $r$ per assisted job. At fixed $H$, repeating all old orders saves $S$ hours. At new prices, buyer surplus would then change by $w_0H-w_1(H-S)=w_1S-H(w_1-w_0)$. Buyers can do at least as well by adjusting participation. Specialist earnings change by $H(w_1-w_0)$ at unchanged labor cost. Total surplus thus rises by at least $w_1S>0$, though departing buyers lose. Summing individual changes works even for unbounded values. Continuing customers' values cancel, and those who enter or exit have values between two finite prices.

**A made-up example with elastic supply.** Groups 1 and 2 bring complex and simple returns, respectively. Let $r=0$, supply be $17.6\sqrt w$ hours (elasticity $1/2$), and times per job change from $(.9,.102,1)$ to $(.5,.1,1)$. Take $D_i(p)=K_i/p^2$ on $[.08,1.2]$, with $K=(4.86,1.0404,2)$. Extend each curve linearly to twice $D_i(.08)$ at zero and to zero at $2.4$, then keep it zero. Demand elasticity has magnitude 2 on $(.08,1.2)$. At either endpoint the adjoining line gives 1, so two-sided elasticity is undefined.

With $c_T=1$, whenever $.08\le c_iw\le1.2$ for every group, hours demanded are $\sum_i c_iD_i(c_iw)=\sum_i K_i/(c_iw^2)$. Write $p_{it}$ for group $i$'s price at date $t$. For $(c,t)=(s,0),(u,1)$, equating demand to supply gives

$$
w_t=\left(\frac{\sum_i K_i/c_i}{17.6}\right)^{2/5},
\qquad p_{it}=c_iw_t,\qquad D_i(p_{it})=K_i/p_{it}^2.
$$

Both solutions give interior prices and strict discounts. Rising supply and nonincreasing hours demand ensure global uniqueness. Totals use unrounded values.

| Group | Old hours | Old hour share | Old job share | Old price | Old jobs | New price | New jobs |
|---|---:|---:|---:|---:|---:|---:|---:|
| Basic 1 | 5.4 | 30.68% | 5.56% | .900000 | 6 | .547911 | 16.189 |
| Basic 2 | 10.2 | 57.95% | 92.59% | .102000 | 100 | .109582 | 86.640 |
| High | 2.0 | 11.36% | 1.85% | 1.000000 | 2 | 1.095823 | 1.666 |

Complex returns account for 5.56% of old jobs but 30.68% of old hours. At $w_0=1$, extra orders would take $6.720+.404=7.124$ hours against 2.6 saved. The wage rises 9.58%, more than offsetting the time saving on simple returns. Complex returns now take 8.094 hours. Group 1 gains 10.189 customers while the others lose 13.694 combined. **Hours rise from 17.600 to 18.424 (4.68%), yet customers fall from 108 to 104.495 (3.25%).**

What if hours stay at 17.6? After the upgrade, for $.8\le w\le1.2$, hours demanded are $22.124/w^2$ and customers number $125.48/w^2$. Clearing gives $w=\sqrt{22.124/17.6}\approx1.121180$ and 99.821 customers. All prices remain interior. With extra hours the wage rises less, so all three groups pay less than under fixed hours. Of the 4.673 additional customers, 3.875 have simple returns.

With elastic supply, integrating demand from new to old prices gives buyers a net gain of $\sum_i K_i(1/p_{i1}-1/p_{i0})\approx2.5894$. With inverse supply measuring marginal labor cost, integrating supply between wages gives specialists $17.6(w_1^{3/2}-w_0^{3/2})/1.5\approx1.7263$ in additional surplus. The total gain is **4.3157** to four decimals.

[Hoagland (2025)](https://doi.org/10.2139/ssrn.5563487) models an increase in the payoff to intensive treatment. Some patients switch to it while others forgo intervention as waiting costs and returns to treatment change (August 11 draft, pp. 5, 7–9, Figure 1). [Tang, Wang and Low (2006)](https://people.ece.cornell.edu/atang/pub/06/ton2006.pdf) show that adding the same amount of capacity to every network link can lower the sum of transmission rates even as aggregate utility rises (pp. 355–356, 362–363, Theorem 11). Here the only change is in time per assisted job. A single wage connects the groups, and each lost sale means one fewer customer served.
