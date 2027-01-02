# Prior work on a market version of the ownership result

The Econ Office

The paper shows that a planner who minimizes hours gives one firm nearly all orders when the miss-rate exponent $a$ exceeds the reporting exponent $\beta$. A market version would ask whether competing firms reach that outcome. This note says which answers are already known.

**Notation.** The wage is 1. A firm filling $b$ orders needs about $F(b)=\tau b+Kb^p$ hours, with $p=1/(1+a-\beta)$ if $\tau=0$ and $p=2/(2+a-\beta)$ if $\tau>0$, for $a>\beta$. Write $g=a-\beta$. Demand is $S P^{-\eta}$, so $S$ is market size and $\varepsilon=1/\eta$ is the elasticity of price with respect to output. For $a<\beta$, the efficient output of a firm is bounded.

**How sources are marked.** "Read" means we read the passages cited, not always the whole paper. "Abstract only", "title only" and "secondary" mean what they say. Statements marked "ours" are leading-order calculations made for this note. They are not proofs.

## Verdict

**The market-structure answers are mostly known. The comparison of a license with a merger that adds internal review looks open.**

1. **Is the finite Cournot number a known formula?** Yes, when $\tau=0$. It is the Dasgupta and Stiglitz (1980) number, $n=\varepsilon(1+\alpha)/\alpha$, with $\alpha=a-\beta$. Only the reading of $\alpha$ as $a-\beta$ is ours.
2. **Is fragmentation in large markets, although one firm minimizes cost, known?** Yes. It is a standard result for free-entry Cournot competition with a fixed cost or decreasing average cost.
3. **Has licensing been compared with merging when a merger adds internal review or coordination cost?** Licensing and merging have been compared, but we found no formal comparison that includes such a cost. Teece (1980) discusses both sides in words.
4. **What is the strongest claim still open?** A license can spread a software library without the cross-owner reviews that a merger creates, so software supply could concentrate while production ownership stays fragmented. This is a conjecture until proved. Readers of Teece, of the patent-licensing literature, and of Jiang and Rubinton are the likely objectors.

- **May be claimed:** that the review exponents decide which known market regime applies, and, if proved, the license-versus-merger result. In both cases, say only that we found no earlier statement in the work listed here.
- **Must be credited:** Dasgupta and Stiglitz for the fixed number of firms; Vives and Sutton for when that number stays bounded; the free-entry Cournot literature for fragmentation with small relative losses; Baumol, Panzar and Willig for one firm pricing at average cost; Faulí-Oller and Sandonís for merging versus licensing; Teece for the point that shared know-how does not by itself determine firm boundaries.
- **Should not be claimed:** that a market with a natural-monopoly technology can hold several firms, that entry can be excessive, that concentration can persist as the market grows, or that licensing can replace integration.

## What our cost curve implies under Cournot competition

These calculations are ours. They show which known case we are in.

Choosing software hours $x$ to minimize $c(x)b+x$ with $c(x)=\tau+Bx^{-\alpha}$ gives $F(b)=\tau b+Kb^{1/(1+\alpha)}$. So $\alpha=g$ when $\tau=0$ and $\alpha=g/2$ when $\tau>0$. Our firm is a Dasgupta–Stiglitz firm, with a floor $\tau$ on unit cost in the second case.

| | $\tau=0$ | $\tau>0$ |
|---|---|---|
| Cournot firms with free entry | $n=\varepsilon(1+g)/g$, independent of $S$ | grows like $S^{g/(2+2g)}$ |
| Output per firm | proportional to market output | grows like $S^{(2+g)/(2+2g)}$ |
| Hours relative to one firm, same output | constant factor $n^{g/(1+g)}$ | excess share about $\varepsilon/((1-p)n)$, tends to 0 |
| Known family | endogenous sunk cost | close to exogenous sunk cost |

- At $\tau=0$ the formula needs $\eta<(1+g)/g$. Otherwise cost falls with scale at least as fast as price does, and the surplus-maximizing output is unbounded or undefined. With whole firms, $n$ is the largest integer not above the formula.
- At $\tau>0$ the wasted *share* of hours vanishes but total wasted hours still grow, like $S^{(2+g)/(2+2g)}$. As $g\to\infty$ the number of firms grows like $\sqrt S$, the textbook fixed-cost rate.
- We checked this numerically with $K=1$. At $\tau=0$, $g=0.5$, $\varepsilon=1$, equilibria had 2 or 3 firms at both $S=10^3$ and $S=10^6$ (formula: 3). At $\tau=1$ and $S$ from $10^6$ to $10^{12}$, the growth exponent of $n$ was 0.158–0.166 for $g=0.5$ (predicted $1/6$) and 0.248–0.251 for $g=1$ (predicted $1/4$). The script was a scratch calculation and is not in the repository.

The planner's conclusion is therefore the same in both columns while the market's is not. That contrast is useful, but each column is a known result.

## Closest papers

### Number of firms and market size

1. **Dasgupta and Stiglitz (1980). Abstract and secondary sources only:** we could not open the original. [Papaconstantinou (1991), p. 71, fn. 27](https://researchonline.lse.ac.uk/id/eprint/132121/1/U044786.pdf) gives the number of firms with no spillovers as $\varepsilon(1+\rho)/\rho$, where $\rho$ is the elasticity of unit cost with respect to R&D, and says his results mirror theirs (p. 60). He also reports an R&D share of $\rho/(1+\rho)$ that does not depend on market size.
   - *Maps to:* $\tau=0$ exactly, with $\rho=g$.
   - *Left for us:* the origin of $\rho$ in review. Someone with library access should check the proposition number before we cite one.

2. **[Vives (2008)](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1467-6451.2008.00356.x). Read.** Section IV treats free entry. With $c=\alpha z^{-\gamma}$ and constant elasticities, the number of firms is at most $\varepsilon(1+\gamma)/\gamma$ and does not depend on market size. Proposition 6 and its remarks bound the number of firms when the elasticity of cost reduction is bounded below. With an added entry cost, the number grows with the market, less than proportionally.
   - *Maps to:* both columns. With $\tau>0$ the elasticity falls to zero as software hours grow, so his bound no longer applies.
   - *Left for us:* the explicit exponent $g/(2+2g)$, which is a corollary-level result.

3. **[Tandon (1984)](https://people.bu.edu/ptandon/Innovation%20Market%20Structure%20and%20Welfare.pdf). Read.** Linear demand and unit cost $\beta x^{-\alpha}$. Page 396 says society wants one firm and calls this a natural monopoly problem. Equation (11) gives $n^*=(1-a)/a$ in his notation, independent of demand (p. 397). Table 3 (p. 401) compares the free-entry number with the best number, for example 9 against 2.
   - *Maps to:* the planner-versus-market comparison at $\tau=0$.
   - *Left for us:* little beyond the interpretation.

4. **Sutton (2007), Handbook of Industrial Organization, vol. 3, ch. 35. Read in a 2006 draft, whose pages we cite.** With a fixed setup cost and Cournot competition, the number of firms grows like $\sqrt S$ (pp. 11–13). With price competition one firm remains (p. 14). When firms choose outlays that raise quality or cut cost, the number can stay constant as the market grows (pp. 18–21). Theorem 1 (p. 36) gives a lower bound on the leading firm's share.
   - *Maps to:* $\tau=0$ behaves like his endogenous case and $\tau>0$ approaches his exogenous case.
   - *Left for us:* review exponents as the reason an industry falls into one case or the other.

5. **Shaked and Sutton (1987). Abstract only.** Some industries "must necessarily be concentrated and must remain so, no matter how large the economy becomes". The mechanism is fixed outlays that raise quality.
   - *Maps to:* the claim that concentration persists. We cannot present persistence itself as new.

6. **Novshek (1980). Secondary only,** through d'Aspremont et al. (2000). If efficient scale is small relative to the market, free-entry Cournot output is within one efficient scale of competitive output and profits are near zero.
   - *Maps to:* $a<\beta$, where efficient scale is bounded. The market should then be fragmented and nearly efficient. It does not cover $a>\beta$, where average cost keeps falling.

### Fragmentation although one firm is cheapest

7. **[Amir, De Castro and Koutsougeras (2014)](https://castroluciano.com/papers/Free_entry_versus_socially_optimal_entry.pdf). Read.** Proposition 5 (p. 119): with concave cost and strictly quasi-concave profit, the best number of firms is one, and free entry gives at least that many. Proposition 1 extends the excess-entry result of Mankiw and Whinston.
   - *Maps to:* $F$ is concave for $a>\beta$. Their quasi-concavity condition fails for our $F$ near zero output, so the proposition cannot simply be quoted.

8. **Corchón (2008). Read in the 2006 working paper.** Section 5 (pp. 14–16) has linear demand and a fixed cost. One firm is best and the other firms are redundant, yet about $\sqrt Q$ firms enter, where $Q$ measures market size. The percentage welfare loss falls as the market grows. Footnote 10 credits earlier work for small losses in large economies.
   - *Maps to:* $\tau>0$ almost exactly, with a fixed cost in place of $Kb^p$.

9. **Earlier limit results.** Fraysse and Moreaux (1981, abstract only): Cournot outcomes with decreasing average cost in large markets are approximately efficient if entry is free. Dasgupta and Ushio (1981, abstract only): the rate of convergence in a linear example. Ushio (1983) and Guesnerie and Hart (1985): titles only, cited for this by Corchón.
   - *Left for us:* these four need to be read before we state any convergence rate as ours.

10. **Mankiw and Whinston (1986). Abstract only.** With setup costs and homogeneous products, entry that takes business from incumbents leads to too many firms.
    - *Maps to:* the surplus comparison. Too many firms under $a>\beta$ is an instance of their logic.

### Price competition and contestable entry

11. **Baumol, Panzar and Willig (1982). Secondary only,** through Joskow's survey chapter on natural monopoly (draft pp. 22–27). If entry and exit are free, a sustainable natural monopoly is one firm with price equal to average cost and zero profit. The usual objection is that real entry involves sunk costs.
    - *Maps to:* $F(b)/b$ falls everywhere when $a>\beta$, so the contestable market picks the planner's one firm. With average-cost pricing, output is second best, not first best.
    - *Left for us:* nothing in the basic result. Our software hours are sunk once spent, so the contestable case needs a defense.

### Licensing and merging

12. **[Faulí-Oller and Sandonís (2003)](http://www.ivie.es/downloads/docs/wpasad/wpasad-2001-05.pdf). Read in full as a working paper.** They present it as the first paper to relate the two (p. 5). A firm with a cost-reducing innovation can license it to a rival or merge with it. If two-part licenses are available, a competition authority should allow no merger (Proposition 3.1, p. 12). If only royalties are available, it should allow mergers for large innovations (Proposition 3.2, p. 13).
    - *Maps to:* our licensing question, with market power as the cost of a merger. Footnote 4 (p. 6) treats the two instruments as technologically equivalent, and sets aside both information problems in licensing and possible merger synergies.
    - *Left for us:* the case where they are not equivalent because a merger creates reviews and may also pool learning.
    - Two later papers on takeovers and licensing were seen as abstracts only: Faulí-Oller (2024, doi 10.1111/jpet.70004) and "Takeovers and licensing in spatial competition" (doi 10.1080/10438599.2025.2484239).

13. **Kleer (2012). Abstract only.** Mergers and the incentive to invest in cost reduction. The abstract says inefficiencies "due to organizational problems of mergers are accounted for". It does not mention licensing.
    - *Left for us:* this is the paper most likely to weaken answer 3. Read it in full before claiming anything.

14. **[Teece (1980)](https://richard-langlois.media.uconn.edu/wp-content/uploads/sites/1617/2017/10/Teece-JEBO-1980.pdf). Read.** A cost function with economies of scope "has no direct implications for the scope of the business enterprise" (p. 223). Know-how could be sold by contract, but disclosure and transfer problems can favor integration (pp. 227–229). Congestion and loss of control limit diversification (pp. 232–233).
    - *Maps to:* the whole trade-off, in words.
    - *Left for us:* a model in which the merger cost comes from review and has a measurable exponent.

15. **Katz and Shapiro (1986). Abstract only.** A research lab sells licenses to competing firms, and its incentive to spread the innovation is typically too low.
    **Kamien and Tauman (1986). Read.** With a non-drastic innovation, the number of licensees under a fixed fee has a bound that does not depend on the number of firms (Propositions 2–3). One firm remains exactly when the innovation is drastic (Proposition 5). Under a royalty every firm takes a license (Proposition 8).
    **[Kamien, Oren and Tauman (1992)](https://oren.ieor.berkeley.edu/pubs/Kamien-Oren-Tauman%20(43).pdf). Read.** They extend this to general demand. The number of licensees depends on the size of the innovation and the demand elasticity (Propositions 1 and 3).
    - *Maps to:* a developer selling its library to rival producers. A planner would spread the library to everyone. A seller may not.
    - *Left for us:* license contracts themselves are well studied. We should take one from this literature and not design our own.

16. **Arora and Fosfuri (2003). Abstract only.** Competing technology holders may license to potential rivals even though their joint profits would be higher without it.

### AI, data and software, 2020–2026

17. **[Jiang and Rubinton (2026)](https://www2.census.gov/library/working-papers/2026/adrm/ces/CES-WP-26-28.pdf). Read.** This is a newer version of the 2025 draft the paper cites. Custom software is nonrival inside a firm, and running more establishments is costly. Page 36 and Appendix C.2 discuss licenses that make software partly excludable.
    - *Maps to:* both of our forces, a shared library and a cost of more sites.
    - *Left for us:* we found no comparison of a merger with a license between rival owners. This is the closest recent paper.

18. **[Korinek and Vipra (2025)](https://www.ineteconomics.org/uploads/papers/WP_228-Korinek-and-Vipra.pdf). Read in the 2024 working paper.** Foundation models have large fixed and low variable costs. The paper describes a growing push toward natural monopoly (about pp. 21–22), offset by a growing market, and says it is unclear which grows faster. There is no formal model.
    - *Left for us:* our two columns give one formal answer, but for firms that use software, not for model developers.

19. **[Xu, Wang, Chen and Xie (2025)](https://arxiv.org/abs/2510.15200). Read.** A model developer chooses openness and a license fee for downstream firms. Proposition 3 finds that vertical integration raises profit, consumer surplus and welfare when the data feedback is strong enough.
    - *Left for us:* their integration is between supplier and user. It has no internal review cost and no merger of competing producers.

20. **[Firooz, Leduc and Liu (2026)](https://www.frbsf.org/wp-content/uploads/wp2026-15.pdf). Introduction read.** A fixed cost of adopting AI makes concentration first rise and then fall as adoption spreads, turning at about 15% adoption.
    - *Left for us:* they vary adoption; we would vary $a$ and $\beta$.

21. **Jones and Tonetti (2020). Read in part.** Data are nonrival, and the allocation depends on who owns them. Sharing across firms creates gains that owners may not realize. We saw no comparison of merging with licensing.

## The open claim, and who would object

**Candidate statement (conjecture).** Let licensees review incidents only inside their own firm. A license then gives each producer the shared library without adding cross-owner reviews. A merger adds those reviews but also pools learning. For $a<\beta$, one developer could supply the software while many firms produce. For $a>\beta$, a license competes with the saving from pooled learning.

The paper's discussion already describes this mechanism in words and disclaims any theory of prices or entry. A new paper would need three things.

- **A theorem** comparing hours under one owner, under a developer with licensees, and under separate private libraries.
- **The cost of licensing.** If licensees must verify the library, or if fixes found by one licensee must be reviewed by the others, the reviews return and the advantage may disappear.
- **A pricing rule.** Fees above marginal cost distort output, and the seller may restrict the number of licensees.

Likely objections:

| Who | Objection | Possible reply |
|---|---|---|
| Readers of Teece and Williamson | The boundary depends on contracting problems, as argued in 1980 | The merger cost here comes from review, and its exponent can be measured. This fails if the license is simply assumed to be free of hazards |
| Patent-licensing readers, Faulí-Oller and Sandonís | Merging versus licensing is an old comparison | Their instruments are technologically equivalent; ours are not |
| Jiang and Rubinton | Nonrival software against a cost of scope is their model | They do not compare ownership with licensing between rivals, as far as we found |
| Readers of Dasgupta and Stiglitz, Sutton and Vives | The number of firms follows from known conditions | Agree and cite them. The regime result is an application |

**Recommendation.** Do not build a paper around entry and the number of firms. Use those results as a short, credited section, and put the effort into the licensing theorem. Before drafting, read Kleer (2012), Dasgupta and Stiglitz (1980), and the four convergence papers in full.

## Coverage

We searched for free-entry Cournot competition with cost-reducing R&D, endogenous sunk costs, excess entry, contestable natural monopoly, licensing of innovations, merging versus licensing, and recent work on AI, data and software market structure, and followed citations from the papers above. Several originals were behind paywalls and are marked. A failed search is not proof of novelty.

These appeared in search results and were not read: Oberfield et al., "Scalable Expertise"; Catovic (2026), arXiv 2603.23685; Klotz (2026), arXiv 2604.26482; arXiv 2612.31632 on building, buying or sharing; Lin and Luo (2025) on open and closed AI; OECD (2026) on agentic AI; Pieri (2024) on hierarchies and the market for knowledge; Demirer et al. (2025), NBER 34608; De Ridder (2024). The two arXiv papers on building or buying software are the ones to read first.

## Candidate BibTeX

Entries marked "check" have details we did not confirm from the source.

```bibtex
@article{ds, author={Dasgupta, Partha and Stiglitz, Joseph}, title={Industrial Structure and the Nature of Innovative Activity}, journal={Economic Journal}, volume={90}, number={358}, pages={266--293}, year={1980}}
@phdthesis{papa, author={Papaconstantinou, George}, title={Research Spillovers, International Competition and Economic Performance}, school={London School of Economics and Political Science}, year={1991}}
@article{vives, author={Vives, Xavier}, title={Innovation and Competitive Pressure}, journal={Journal of Industrial Economics}, volume={56}, number={3}, pages={419--469}, year={2008}}
@article{tandon, author={Tandon, Pankaj}, title={Innovation, Market Structure, and Welfare}, journal={American Economic Review}, volume={74}, number={3}, pages={394--403}, year={1984}}
@incollection{sutton, author={Sutton, John}, title={Market Structure: Theory and Evidence}, booktitle={Handbook of Industrial Organization}, volume={3}, chapter={35}, publisher={Elsevier}, year={2007}}
@article{shs, author={Shaked, Avner and Sutton, John}, title={Product Differentiation and Industrial Structure}, journal={Journal of Industrial Economics}, volume={36}, number={2}, pages={131--146}, year={1987}}
@article{novshek, author={Novshek, William}, title={Cournot Equilibrium with Free Entry}, journal={Review of Economic Studies}, volume={47}, number={3}, pages={473--486}, year={1980}}
@article{adk, author={Amir, Rabah and De Castro, Luciano and Koutsougeras, Leonidas}, title={Free Entry versus Socially Optimal Entry}, journal={Journal of Economic Theory}, volume={154}, pages={112--125}, year={2014}}
@article{corchon, author={Corch{\'o}n, Luis C.}, title={Welfare Losses under {C}ournot Competition}, journal={International Journal of Industrial Organization}, volume={26}, number={5}, pages={1120--1131}, year={2008}, note={Check title; the working paper is titled Welfare Losses under Oligopoly}}
@article{fm, author={Fraysse, Jean and Moreaux, Michel}, title={Cournot Equilibrium in Large Markets under Increasing Returns}, journal={Economics Letters}, volume={8}, number={3}, pages={217--220}, year={1981}, note={Check title}}
@article{du, author={Dasgupta, Partha and Ushio, Yoshiaki}, title={On the Rate of Convergence of Oligopoly Equilibria in Large Markets: An Example}, journal={Economics Letters}, volume={8}, number={1}, pages={13--17}, year={1981}}
@article{ushio, author={Ushio, Yoshiaki}, title={Cournot Equilibrium with Free Entry: The Case of Decreasing Average Cost Functions}, journal={Review of Economic Studies}, volume={50}, number={2}, pages={347--354}, year={1983}}
@article{gh, author={Guesnerie, Roger and Hart, Oliver}, title={Welfare Losses Due to Imperfect Competition}, journal={International Economic Review}, volume={26}, number={3}, pages={525--545}, year={1985}, note={Check full title}}
@article{mw, author={Mankiw, N. Gregory and Whinston, Michael D.}, title={Free Entry and Social Inefficiency}, journal={RAND Journal of Economics}, volume={17}, number={1}, pages={48--58}, year={1986}}
@book{bpw, author={Baumol, William J. and Panzar, John C. and Willig, Robert D.}, title={Contestable Markets and the Theory of Industry Structure}, publisher={Harcourt Brace Jovanovich}, year={1982}}
@article{fs, author={Faul{\'i}-Oller, Ramon and Sandon{\'i}s, Joel}, title={To Merge or to License: Implications for Competition Policy}, journal={International Journal of Industrial Organization}, volume={21}, number={5}, pages={655--672}, year={2003}}
@article{kleer, author={Kleer, Robin}, title={The Effect of Mergers on the Incentive to Invest in Cost-Reducing Innovations}, journal={Economics of Innovation and New Technology}, volume={21}, number={3}, pages={287--322}, year={2012}}
@article{teece, author={Teece, David J.}, title={Economies of Scope and the Scope of the Enterprise}, journal={Journal of Economic Behavior and Organization}, volume={1}, number={3}, pages={223--247}, year={1980}}
@article{ks, author={Katz, Michael L. and Shapiro, Carl}, title={How to License Intangible Property}, journal={Quarterly Journal of Economics}, volume={101}, number={3}, pages={567--589}, year={1986}}
@article{kt, author={Kamien, Morton I. and Tauman, Yair}, title={Fees versus Royalties and the Private Value of a Patent}, journal={Quarterly Journal of Economics}, volume={101}, number={3}, pages={471--491}, year={1986}}
@article{kot, author={Kamien, Morton I. and Oren, Shmuel S. and Tauman, Yair}, title={Optimal Licensing of Cost-Reducing Innovation}, journal={Journal of Mathematical Economics}, volume={21}, number={5}, pages={483--508}, year={1992}, note={Check pages}}
@article{af, author={Arora, Ashish and Fosfuri, Andrea}, title={Licensing the Market for Technology}, journal={Journal of Economic Behavior and Organization}, volume={52}, number={2}, pages={277--295}, year={2003}, note={Check pages}}
@techreport{jr26, author={Jiang, Xian and Rubinton, Hannah}, title={The Adoption of Non-Rival Inputs and Firm Scope}, institution={U.S. Census Bureau, Center for Economic Studies}, number={CES-WP-26-28}, year={2026}}
@article{kv, author={Korinek, Anton and Vipra, Jai}, title={Concentrating Intelligence: Scaling and Market Structure in Artificial Intelligence}, journal={Economic Policy}, volume={40}, number={121}, pages={225--256}, year={2025}, note={Check last page}}
@misc{xwcx, author={Xu, Fasheng and Wang, Xiaoyu and Chen, Wei and Xie, Karen}, title={The Economics of {AI} Foundation Models: Openness, Competition, and Governance}, note={arXiv:2510.15200}, year={2025}}
@techreport{fll, author={Firooz, Hamid and Leduc, Sylvain and Liu, Zheng}, title={Will {AI} Intensify or Weaken Market Competition?}, institution={Federal Reserve Bank of San Francisco}, number={2026-15}, year={2026}}
@article{jt, author={Jones, Charles I. and Tonetti, Christopher}, title={Nonrivalry and the Economics of Data}, journal={American Economic Review}, volume={110}, number={9}, pages={2819--2858}, year={2020}}
```
