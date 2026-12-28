# What scales when several teams can use the same software?

The Econ Office

Most results in [*Whose Time Does the Next Job Require?*](../papers/organizing-work/)
apply familiar tools. Q6 shows how one scarce worker can overturn a
concentration prediction. Can sharing software favor one owner while
each site hires more staff to handle a shrinking share of jobs?

## The seven results

| Question | Precedent and possible contribution |
| --- | --- |
| **Q1. Specialization** | With hours as divisible goods and tasks as recipients, marginal prices and efficient sharing give the cutoff and an optimum with at most one split ([Sandomirskiy and Segal-Halevi (2022)](https://arxiv.org/pdf/1908.01669v3#page=10), Corollary 2.4 and Lemma 2.5). Plausible refinements for harmonic output include sharp imbalance losses, the guarantee for two distinct task leaders with equal hours and the quadratic rounding bound. |
| **Q2. Delegation** | A method uses several workers' time as a route uses several links ([Kelly (1997)](https://www.statslab.cam.ac.uk/~fpk1/elastic.pdf#page=4), corrected version, (7)–(9)). Linear programming duality prices everyone's hours, including the delegator's. The timing and message bounds follow by scheduling two tasks and counting distinguishable actions. |
| **Q3. Switching** | [Borodin, Linial and Saks (1992)](https://www.cs.toronto.edu/~bor/Papers/optimal-online-algorithm-for-metrical-task-systems.pdf#page=2), pp. 746–747, give the offline processing and switching objective. Q3 allows free initial choice and restricts entire paths by deadlines. Comparing linear bills gives the break-even fee directly as maximum saving per switch over staying put. |
| **Q4. Entry** | With no exits and unchanged specialist sales, AI sales count entrants. Switchers cannot exceed either sales total ([Capéau, De Sadeleer and Maes (2025)](https://arxiv.org/pdf/2303.02645v4#page=29), v4, Proposition 3, (49)). The refinements concern attainment with both dates clearing and the interval at ties. With strict undercutting and strict demand crossings, entrants hiring specialists range from just above zero to the smaller of specialist capacity and buyer mass between specialist prices, given compatible values. |
| **Q5. Productivity peaks** | Choosing hierarchy depth already creates multiple peaks in output per dollar as quantity varies ([Caliendo and Rossi-Hansberg (2012)](https://rossihansberg.economics.uchicago.edu/ITOP.pdf#page=14), Propositions 1–2, Figure II). Our example measures output per hour as staffing varies. Letting each producer choose one reader instead of informing everyone erases both peaks. |
| **Q6. Industry scale** | [Imas, Koh and Legg (2026)](https://arxiv.org/pdf/2611.05417v1#page=34), Proposition 3, establish both strict regimes for one rentable type. The extension to several types is short. Weakening the mixing restriction changes the conclusion. |
| **Q7. Required updates** | Summing hours rules out superlinear capacity with bounded hours per member and a positive time floor per job. A cycle exhausts budgets while a hub can cap flow ([Radner (1993)](https://pages.stern.nyu.edu/~rradner/publishedpapers/83OrganizationDecentralizedInfo.pdf#page=18), §5.1, on overload and replication). Combining independent partitions gives [subadditivity](https://arxiv.org/pdf/1810.11723v1), (3)–(4), for negative output and hence the productivity limit. |

## What the concentration result needs

In [Imas, Koh and Legg (2026)](https://arxiv.org/pdf/2611.05417v1#page=48),
§7.1 and [Appendix A.4, Lemma 4](https://arxiv.org/pdf/2611.05417v1#page=80),
optimal task assignment has constant returns because
allocations scale both ways. The extension before Proposition 7 multiplies
optimal output by $S(m,\bar y_*)/m$. Size and mean coordination thus
affect returns while preserving assignment rankings within a team.

Proposition 3 concerns equilibrium as demand expands, with fixed human
supply, unlimited AI at positive rent and atomistic AI unit cost below
maximum willingness to pay. Each complete firm must fit staffing and
market limits before fractional replication. [Assumption 1](https://arxiv.org/pdf/2611.05417v1#page=18)
includes quasiconcave average product, a uniform power law at large size
and a Lipschitz bound on how mixing changes the exponent. The
[large-market argument](https://arxiv.org/pdf/2611.05417v1#page=71),
§A.2.3, Lemmas 2–3, needs neither a single peak nor Assumption 2's
separation of competence and coordination. Below an AI exponent of one,
active capacities stay bounded. Above one, the sum of squared capacity
shares weighted by copy counts tends to one. At the excluded exponent
of one, Q6 illustrates both outcomes at identical limiting productivity.

Q6 minimizes cost as required output grows. Take the highest AI-only
exponent across mixes of finitely many types. Above one, fractional
replacement forces each active recipe to match or beat the unit cost of
an AI team serving the whole market. The large-firm cost bound then
forces capacity shares uniformly toward one up to null sets, even at
tiny weights. AI mixes approach the cheapest among exponent maximizers.
The example where mixing crosses one assumes complementarity in the exponent.

**Why continuity fails.** A human share of $1/m$ at size $m$ vanishes,
but its effect on the exponent gets multiplied by $\log m$ in log output.
The counterexample retains the uniform power approximation and parts
(i)–(iv) of Assumption 1. The exponent is continuous but rises steeply
near pure AI. At selected sizes $n$, one human raises it from two by
$\log 4/\log n$, roughly quadrupling output. Expanding past $1.05n$
dilutes the human share enough to lose almost all the gain.
Two teams of size $n$, one with the human, produce about $5n^2$ for
$2n$ hours. No staffable team costing at most $2.1n$ exceeds
$(4.41+o(1))n^2$. Teams reaching 90% of the market therefore have
combined weight at most $20/21$ in any optimum for large $n$. Market fit
bounds their output share by that weight, leaving the index at most
$0.9+0.1(20/21)=209/210$.

## How close are the software precedents?

[Jiang and Rubinton (2025)](https://hannahrubinton.com/files/JiangRubinton_NonRival.pdf#page=39),
December draft, (11), (17), trade software sharing against management costs
and lost sales at existing establishments. In §6.4, pp. 39–40,
at identical depth $z$ across $K$ establishments,
vendors supply $K^{1-\rho}z$ units and multiply the unit price by
$K^\phi$. They impose $\rho>\phi$, so spending per site falls at fixed
depth. Customization changes resources. A licensing surcharge can raise
profits with unchanged software production. See also the
[April 2026 Census version](https://www2.census.gov/library/working-papers/2026/adrm/ces/CES-WP-26-28.pdf#page=53),
Appendix C.2.

[Crouzet et al. (2022)](https://www.kellogg.northwestern.edu/faculty/crouzet/html/papers/EconIntan_latest.pdf#page=9),
May draft, (2), (4), (8), already give the sum and maximum limits of
this technology and optimize span subject to appropriation losses.
The [published discussion](https://www.kellogg.northwestern.edu/faculty/crouzet/html/papers/EconIntan_published.pdf#page=21),
p. 49, includes mergers to share investment. [Crouzet et al. (2026)](https://kellogg.northwestern.edu/faculty/crouzet/html/papers/ceep_latest.pdf#page=17),
June draft, (34)–(36), derive wider scope with easier replication or
stronger property rights. [Hsieh and Rossi-Hansberg (2023)](https://rossihansberg.economics.uchicago.edu/IRS.pdf#page=25),
Propositions 1, 3–4, already separate expansion across markets from
average establishment employment, which can fall if local fixed costs
fall enough.

[Li et al. (2026)](https://arxiv.org/pdf/2603.29121v2#page=16),
7 December, v2, §3.5, (14), let independent firms share one AI system.
Given users and volumes, one accuracy choice balances aggregate labor
savings against common development and training plus inference at total
usage. [Garicano and Wu (2012)](https://www.yanhuiwu.com/documents/knowledge_OS.pdf#page=5),
§§4.1–4.2, Result 3 and discussion, explain both paying once for codified
knowledge and how fewer referrals widen managerial span.
[Becker and Murphy (1992)](https://www.ux1.eiu.edu/~lsghent/beckermurph.pdf#page=6),
pp. 1142, 1149, (10), (15), already compare powers of team size in
specialization gains and coordination costs per member.

For natural monopoly with additive standalone bills, strictly falling
average cost through the required output suffices for strict subadditivity.
The converse fails ([Panzar (1989)](https://doi.org/10.1016/S1573-448X(89)01004-6),
pp. 24–25, Proposition 8). Adding bills can double count shared software.
Efficient partitions and legal ownership are distinct
([Van Zandt and Radner (2001)](https://pages.stern.nyu.edu/~rradner/publishedpapers/97RealTime.pdf#page=15),
§4.4 and p. 548 n. 5), as are cost advantage and sustainability against
entry ([Baumol (1977)](https://ripuc.ri.gov/sites/g/files/xkgbur841/files/2023-05/2249-MissionData-Murray-Exhibits%20T-FF.pdf#page=80), p. 810).

## Does sharing software favor smaller operating units?

Minimize total hours for a divisible steady flow of $Q$ fixed-quality
jobs with unlimited hiring. Developers never review, even in an integrated
one-site plan. Installation takes one hour per site, delivery $\tau$
hours per job. With one hour per member, minimum local staffing $n$
for flow $q$ satisfies

$$
n=1+q[\tau+(1+n)H],\qquad qH<1.
$$

Exceptions take $H$ processing hours per job on average plus $H$ from
each local reviewer. At $qH=1$ review alone exhausts everyone's time.
Splitting sites saves review hours but repeats installation. A firm can
own many sites. Sharing groups are firms under closed rights and the
whole industry under open rights. Installation alone precludes the
positive productivity at infinitesimal size required by Assumption 1(i).

Suppose each of two required tasks has miss fraction $(1+2z)^{-a}$
after $z$ developer hours. Each miss takes half an hour to process
and half an hour from every local member. Thus $H$ is half the sum
of miss fractions. Developer types have powers $(2,1/2)$ and $(1/2,2)$.
When each site rebuilds, either type alone must increase development
hours at least quadratically with load because the weak task alone can
exhaust review time. Replicating bounded sites wins at scale. Together
the types achieve power two on both tasks, favoring one site. Doubling
load and multiplying each $1+2z$ by $\sqrt 2$ preserves $qH$ and
lowers hours per job including installation.

With full inheritance, pay only the deepest build per task per group.
Both technologies favor growing site counts. Common coverage makes
staffing strictly convex in load, favoring equal flows. With both types,
equal depth $z$ per task and $\tau>0$, the leading costs above delivery
are development $2z$, installation $K$ and review of order
$\tau Q^2/(Kz^2)$ when $qH$ is small. Balancing them gives site count
and jobs per site both of order $\sqrt Q$. Shares vanish while staffing
diverges since $n\ge\tau q$. System hours per job approach $\tau$.
Closed rights favor one owner to avoid duplication. Open rights permit
separate owners at the same cost.

**Hold rights fixed.** Take one task, one pool, $H=(1+z)^{-a}$,
$a>1$, and the CES development requirement $D=\lVert z\rVert_p$,
$1/p=\theta=1-\rho$, without vendor markup. Equal depths cost
$K^\theta z$. At fixed development hours, the combined ceiling on jobs
is $K(1+D/K^\theta)^a$. At large depths doubling sites roughly multiplies
this ceiling by $2^{1-a\theta}$. For $a=2$, specificity parameters
$\theta=1/4$ and $3/4$ both give falling development per site at fixed
depth, yet the ceiling rises in one case and falls in the other.

Does the largest job share vanish below $a\theta=1$ even allowing
unequal sites? Do installation savings select one site at and above
the cutoff? At equality the leading overhead can be identical under a
split. The test is specific to CES. Rebuilding a fixed positive fraction
of each layer locally makes hours grow linearly in site count at common depth.

A designated reader would remove the staffing multiplier. These cost
comparisons leave entry and financing open. Priority also remains open.
The 1989 chapter and 1992 specialization article were checked through
indexed page text. The 1977 check covers only p. 810.
