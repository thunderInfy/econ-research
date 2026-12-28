# Prior results on scale and coordination

The Econ Office

## Q5. Can productivity recover after it falls?

Discrete organizational choices already explain repeated productivity peaks. Q5 can show how the peaks depend on who must spend time on each job, holding the team and its skills fixed at each size.

[Caliendo and Rossi-Hansberg (2012)](https://rossihansberg.economics.uchicago.edu/ITOP.pdf#page=14), Propositions 1(2) and 2, Figure II and the productivity definition, pp. 1406-09 (Assumption 1, p. 1447), give the closest example. At fixed hierarchy depth, total cost rises and average cost is convex. Adjacent curves cross between their minima. Choosing depth leaves several local minima on the lower envelope, hence peaks in output per unit of expenditure. Even indexing output by the strictly increasing cost budget preserves these peaks. Their budget buys labor and knowledge. Q5 counts people with one hour each.

- [Dessein and Santos (2006)](https://business.columbia.edu/sites/default/files-efs/pubfiles/3135/dessein-santos-jpe.pdf#page=20), pp. 975-77, Proposition 6, count employee pairs under person-to-person communication and jointly optimize task bundling and channel quality for a given technology. They study complementarity between those choices. Q5 charges each recipient per completed job and switches methods.
- [Mieczkowski et al. (2026)](https://arxiv.org/pdf/2603.12229v2#page=6), v2, eq. (1), p. 6, apply the classical fixed-workload speedup formula to AI teams. With serial fraction $b\in[0,1]$, speedup divided by team size is exactly $1/[1+b(m-1)]$. Here the same factor comes from recipient hours. Shared setup supplies the numerator.

The envelope step is elementary. Two methods can meet the same productivity target on disjoint intervals of team sizes. For instance, take $(a,b)=(1/2,1/5)$ or $(1,1/16)$. With all other members reviewing, each total $(m-a)_+/[1+b(m-1)]$ rises strictly on integers $m\ge1$. Dividing by $m$ gives strict peaks at 2 and 5 respectively, each above the other method there. Both exceed $3/5$ at their peaks and fall short at size 3. With one freely chosen other recipient, a cycle attains denominator $1+b$ for $m\ge2$. Both averages then rise, and the envelope also rises from 1 to 2. This challenges the scale shape in [Imas, Koh and Legg (2026)](https://arxiv.org/pdf/2611.05417v1#page=18), Assumption 1(iv), p. 17. The integer example alone supplies neither a smooth technology nor the required positive small-scale limit.

## Q6. Which teams supply a growing market?

[Imas, Koh and Legg (2026)](https://arxiv.org/pdf/2611.05417v1#page=34), Proposition 3, p. 33, already prove both strict regimes for one rentable type. The proof in §A.2.3, Lemmas 2-3, pp. 70-72, uses the uniform tail and mixing bound in Assumption 1(v). It does not need single-peakedness. Below one, bounded active unit cost bounds capacity, so the essential supremum of $q_f/Q$ vanishes as equilibrium output grows. Above one, the cost of splitting output forces $\int_{F^+}(q_f/Q)^2\,d\sigma\to1$. With divisible activity weights this measures complete capacities relative to market output (§B.1, p. 88). It cannot identify ownership.

For finitely many freely rentable AI types with positive rents, let $G=\max_x\gamma(x)$ over all AI mixes, including interior ones. Fixed human endowments bound the human share of each complete firm by $O(1/m)$. For $G<1$ the capacity argument thus works uniformly. For $G>1$ use

$$
c_*=\min_{\gamma(x)=G} r(x)A(x)^{-1/G},
$$

where $r(x)$ is rent per member. A minimizing mix attains the asymptotic benchmark $c_*Q^{1/G}$. Along any converging sequence of large-firm compositions, cost divided by $q^{1/G}$ diverges if the limiting exponent is lower. At a maximizing limit, mixing in humans can raise the exponent by only $O(1/m)$, so the ratio has lower limit at least $c_*$. This handles near ties. Retain compactness, continuity, viable atomistic entry and price support (Lemma 1, pp. 60-61) when passing from cost minimizers to equilibria.

- [Baumol (1977)](https://www.jstor.org/stable/1828065), [Definition 1 and following discussion, p. 810](https://ripuc.ri.gov/sites/g/files/xkgbur841/files/2023-05/2249-MissionData-Murray-Exhibits%20T-FF.pdf#page=80), compares one producer with every split at a given output. For one good, strictly falling average cost suffices by summation. An asymptotic power law allows local reversals. Q6 need only exclude persistent fragmentation, a weaker conclusion than strict subadditivity at every large output.
- [Van Zandt and Radner (2001)](https://pages.stern.nyu.edu/~rradner/publishedpapers/97RealTime.pdf#page=15), §4.4 and Theorems 1-2, pp. 559-61, proof p. 568, study optimal integer partitions of information sources. They bound firm size when average cost diverges or, under their independent-process assumptions, a finite procedure beats the limiting cost. Strictly declining average cost gives one firm. Their unbounded-size definition alone allows vanishing shares.

At $G=1$, the base paper's §A.3.4, step 3, p. 79, derives limiting cost and wages in one calibration. A matched pair follows directly from the partition logic. With only AI active and equal rents, compare average products $2-1/(1+m)$ and $2+(m-1)/(1+m)^2$. Both start at 1 and tend to 2. The first strictly favors filling the market with one team. The second peaks at 3, so divisible copies of that size win once feasible. If starting and limiting productivity must also equal each other, either some finite team beats the limit and rules out sufficiently large teams, or atomistic production remains optimal. Constant productivity allows both outcomes by indifference.

## Q7. What limits throughput, and what can an owner replicate?

The flow bounds follow by adding time constraints. Each divisible job uses one producer hour and $b>0$ hours from each of $d$ recipients. Then $(1+bd)Q\le m-a$ when setup fits. Equal setup shares and equal flows attain the bound on a directed graph with indegree and outdegree $d$. At the same outdegree, making one reviewer compulsory limits total flow to $1/b$, plus at most one job if that reviewer can skip review of their own work. Any uniform floor $\tau>0$ on total hours per output unit gives $Q\le m/\tau$.

- [Radner (1993)](https://pages.stern.nyu.edu/~rradner/publishedpapers/83OrganizationDecentralizedInfo.pdf#page=18), §5.1, pp. 1125-26, contrasts an overloaded top processor with replicated trees and balanced processing stages for periodic batches. [Guimerà et al. (2002)](https://arxiv.org/pdf/cond-mat/0206410v2#page=2), eqs. (6)-(7), p. 2, derive the congestion threshold from the busiest node under random packet traffic. Q7 makes the same bottleneck transparent at fixed outdegree without queues or routing uncertainty.
- [Ide and Talamàs (2025)](https://arxiv.org/pdf/2312.05481v12#page=11), v12, §3.1, Figure 1 and text, pp. 10-11, obtain $hn(z)(1-z)=1$ for one solver. Only unsolved problems use help time. Their AI can fill either role. [Kim et al. (2026)](https://arxiv.org/pdf/2512.08296v3#page=7), v3, pp. 7-8, explicitly compare a single orchestrator and all-pairs debate in AI systems. Their architecture comparison supplies no per-job time bound.

Free internal replication makes optimized output $V(n)$ superadditive for identical integer inputs. Apply the subadditive limit to $-V$ ([Füredi and Ruzsa (2018)](https://arxiv.org/pdf/1810.11723v1), §1, eqs. (3)-(4), p. 1). Thus $\lim V(n)/n=\sup_k F(k)/k$ for integrated-team output $F$. Every partition averages team products and a single team is feasible. [Van Zandt and Radner (2001)](https://pages.stern.nyu.edu/~rradner/publishedpapers/97RealTime.pdf#page=4), p. 548, already distinguish operating integration from legal identity. Independent copies under common ownership require no common decision or reviewer. Without an additional cost of ownership, regrouping those copies leaves output unchanged.

## Coverage

We found no exact match for the recipient switch with two peaks or the several-type capacity limit. Recent extensions may be unindexed. We verified only the cited definition page of the 1977 article. The scan of [*The Firm as a Communication Network*](https://www.columbia.edu/itc/sociology/watts/g9058/client_edit/bolton_dewatripont.pdf) was only partly searchable.
