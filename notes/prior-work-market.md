# Prior work on a market version of the ownership result

The Econ Office

The paper shows that a planner who minimizes hours gives one firm nearly all orders when the miss-rate exponent $a$ exceeds the reporting exponent $\beta$. A market version would ask whether competing firms reach that outcome. This note says which answers are already known.

**Notation.** The wage is 1. A firm filling $b$ orders needs about $F(b)=\tau b+Kb^p$ hours, with $p=1/(1+a-\beta)$ if $\tau=0$ and $p=2/(2+a-\beta)$ if $\tau>0$, for $a>\beta$. Write $g=a-\beta$. Demand is $S P^{-\eta}$, so $S$ is market size and $\varepsilon=1/\eta$ is the elasticity of price with respect to output. For $a<\beta$, the efficient output of a firm is bounded.

**How sources are marked.** "Read" means we read the passages cited, not always the whole paper. "Abstract only", "title only" and "secondary" mean what they say. Statements marked "ours" are leading-order calculations made for this note. They are not proofs.

## Verdict

**The market-structure answers are known, and we no longer offer the number of firms as a contribution. The comparison of a license that every user must check with a merger that adds internal review still looks open, as far as we found.**

1. **Is the finite Cournot number a known formula?** Yes, when $\tau=0$, but the formula is an upper bound and not the number itself. The Dasgupta and Stiglitz (1980) expression $\varepsilon(1+\alpha)/\alpha$, with $\alpha=a-\beta$, is the number at which symmetric firms earn zero profit. The number of whole firms in equilibrium can be smaller, can take several values, or may not exist (see the examples below). Only the reading of $\alpha$ as $a-\beta$ is ours.
2. **Is fragmentation in large markets, although one firm minimizes cost, known?** Yes. It is a standard result for free-entry Cournot competition with a fixed cost or decreasing average cost.
3. **Has licensing been compared with merging when a merger adds internal review or coordination cost, and a license adds checking by each user?** Not in any formal model we found. The pieces exist separately. Licensing and merging have been compared with the same technology under both (item 12). Merger integration costs have been modelled without licensing (Kleer, item 13). A licensee's integration cost has been shown to decide between licensing and entry by the supplier (Ceccagnoli and Jiang, item 22). Duplicated checking by several buyers has been modelled with ownership fixed (Caro et al., item 23). Teece (1980) and Grimpe and Hussinger (2009) state the trade-off in words.
4. **What is the strongest claim still open?** Two linked statements. First, the cost of checking, paid once per owner under licensing, decides between licensing and merging when a merger adds cross-team reviews. Second, a certificate that all owners accept removes the repeated checks, so software supply could concentrate while production stays split among many owners. Both are conjectures until proved. We found no model of either. Evidence from one export industry shows that certification can also push firms toward integration (item 24), so the second statement needs conditions.

- **May be claimed:** that the review exponents decide which known market regime applies, and, if proved, how checking and review costs together decide between a license and a merger. In both cases, say only that we found no earlier statement in the work listed here.
- **Must be credited:** Dasgupta and Stiglitz for the formula that bounds the number of firms; Vives and Sutton for when that number stays bounded; the free-entry Cournot literature for fragmentation with small relative losses; Baumol, Panzar and Willig for one firm pricing at average cost; Roy, Kabiraj and Mukherjee and Faulí-Oller and Sandonís for merging versus licensing; Kleer for merger integration costs in this setting; Ceccagnoli and Jiang for a user's integration cost deciding whether licensing happens; Caro et al. for joint against separate checking by buyers; Teece for the point that shared know-how does not by itself determine firm boundaries.
- **Should not be claimed:** that a market with a natural-monopoly technology can hold several firms, that entry can be excessive, that concentration can persist as the market grows, that licensing can replace integration, that the cost of using a licensed technology can block licensing, that one shared check saves duplicated checks, or that compliance costs favor large software vendors.

## What our cost curve implies under Cournot competition

These calculations are ours. They show which known case we are in.

Choosing software hours $x$ to minimize $c(x)b+x$ with $c(x)=\tau+Bx^{-\alpha}$ gives $F(b)=\tau b+Kb^{1/(1+\alpha)}$. So $\alpha=g$ when $\tau=0$ and $\alpha=g/2$ when $\tau>0$. Our firm is a Dasgupta–Stiglitz firm, with a floor $\tau$ on unit cost in the second case.

| | $\tau=0$ | $\tau>0$ |
|---|---|---|
| Cournot firms with free entry | at most $\varepsilon(1+g)/g$, independent of $S$ | grows like $S^{g/(2+2g)}$ |
| Output per firm | proportional to market output | grows like $S^{(2+g)/(2+2g)}$ |
| Hours relative to one firm, same output | constant factor $n^{g/(1+g)}$ | excess share about $\varepsilon/((1-p)n)$, tends to 0 |
| Known family | endogenous sunk cost | close to exogenous sunk cost |

- At $\tau=0$ the formula needs $\eta<(1+g)/g$. Otherwise cost falls with scale at least as fast as price does, and the surplus-maximizing output is unbounded or undefined. With whole firms, the formula is only an upper bound on $n$.
- **Why it is not simply the largest integer below the formula (ours, $\tau=0$).** Write demand as $P=(S/Q)^r$ and cost as $Kb^{1-d}$, so $r=\varepsilon$, $d=g/(1+g)$ and the formula is $r/d$. An active firm with market share $s$ has the first-order condition $P(1-rs)=(1-d)Kb^{-d}$ and earns nonnegative profit only if $P\ge Kb^{-d}$. Together these give $s\ge d/r$, so at most $r/d$ firms are active in any pure equilibrium. They also force equal shares, because $s^d(1-rs)$ must be the same for all active firms and is strictly decreasing for $s\ge d/r$. An equilibrium must also leave no profitable output for a firm that is producing nothing. Near zero output marginal cost is unbounded, so a small entrant always loses, and the test must cover large outputs as well.
  - *No pure equilibrium:* $r=0.99$, $d=0.5$ (formula 1.98). Two firms each lose 1% of revenue. One firm is profitable, but an entrant facing its output would also profit, by producing about 24 times as much.
  - *Two equilibrium numbers:* $r=0.8$, $d=0.25$ (formula 3.2). Two firms each earn 20% of revenue and three firms each earn 2.2%. In both cases no active firm gains by changing output and no entrant can profit. One firm invites entry, and four firms make losses.
  - $S$ and $K$ only rescale output and price when $r\neq d$, so both examples hold for every market size. We solved them numerically, with a global search over each firm's output. The script is not in the repository. In this pass we ran the entry test only for $\tau=0$.
- At $\tau>0$ the wasted *share* of hours vanishes but total wasted hours still grow, like $S^{(2+g)/(2+2g)}$. As $g\to\infty$ the number of firms grows like $\sqrt S$, the textbook fixed-cost rate.
- We checked this numerically with $K=1$. At $\tau=0$, $g=0.5$, $\varepsilon=1$, equilibria had 2 or 3 firms at both $S=10^3$ and $S=10^6$ (formula: 3). At $\tau=1$ and $S$ from $10^6$ to $10^{12}$, the growth exponent of $n$ was 0.158–0.166 for $g=0.5$ (predicted $1/6$) and 0.248–0.251 for $g=1$ (predicted $1/4$). The script was a scratch calculation and is not in the repository.

The planner's conclusion is therefore the same in both columns while the market's is not. That contrast is useful, but each column is a known result.

## Closest papers

### Number of firms and market size

1. **[Dasgupta and Stiglitz (1980)](https://academiccommons.columbia.edu/doi/10.7916/D8BZ6H08). Abstract and secondary sources only.** Columbia Academic Commons lists an open copy, but the download sits behind an automated bot check, which we did not try to get round. A person can open it in a browser. [Papaconstantinou (1991), p. 71, fn. 27](https://researchonline.lse.ac.uk/id/eprint/132121/1/U044786.pdf) gives the number of firms with no spillovers as $\varepsilon(1+\rho)/\rho$, where $\rho$ is the elasticity of unit cost with respect to R&D, and says his results mirror theirs (p. 60). He also reports an R&D share of $\rho/(1+\rho)$ that does not depend on market size.
   - *Maps to:* $\tau=0$ exactly, with $\rho=g$.
   - *Left for us:* the origin of $\rho$ in review. Someone should open the Columbia copy and check the proposition number before we cite one.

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

12. **[Faulí-Oller and Sandonís (2003)](http://www.ivie.es/downloads/docs/wpasad/wpasad-2001-05.pdf). Read in full as a working paper.** They present it as the first paper to relate the two (p. 5), but the two earlier papers below also compare them. A firm with a cost-reducing innovation can license it to a rival or merge with it. If two-part licenses are available, a competition authority should allow no merger (Proposition 3.1, p. 12). If only royalties are available, it should allow mergers for large innovations (Proposition 3.2, p. 13).
    - *Maps to:* our licensing question, with market power as the cost of a merger. Footnote 4 (p. 6) treats the two instruments as technologically equivalent, and sets aside both information problems in licensing and possible merger synergies.
    - *Left for us:* the case where they are not equivalent because a merger creates reviews and may also pool learning.
    - **Roy, Kabiraj and Mukherjee (1999, [doi](https://doi.org/10.11130/jei.1999.14.3.442)). Pages 442–448 read.** One low-cost foreign firm and several high-cost domestic firms choose a fixed-fee license, a merger or a joint venture. A license keeps the number of firms and a merger cuts it by one. There is "no other cost of production" (p. 447), so neither instrument carries a checking or integration cost in the model as set up.
    - **Marjit, Kabiraj and Mukherjee (2000, [doi](https://doi.org/10.1111/1468-0106.00089)). Abstract only.** Technology transfer is profitable when firms are close in technology, and a merger when the gap is large enough.
    - **[Hasson (2004)](https://sites.duke.edu/djepapers/files/2016/08/laurenthesis.pdf), an undergraduate thesis. Pages 1–16 and the two propositions read.** Two incumbents facing entry merge if the entrant's fixed cost is high (Proposition 1) and license if it is low (Proposition 2). The technology is the same either way.
    - **González-Maestre and Peñarrubia (2005). Pages 181–186 read.** With endogenous innovation, a permissive merger policy can be best even if royalties and fees are available. We saw no checking or integration cost in those pages.
    - Two later papers were seen as abstracts only: Faulí-Oller (2024, doi 10.1111/jpet.70004), where a lab licenses to, or merges with, one of two competing firms, and "Takeovers and licensing in spatial competition" (doi 10.1080/10438599.2025.2484239).

13. **Kleer (2012). Main text of the January 2007 working draft read in full (pp. 1–23); the published article is paywalled and was not read.** Three identical firms choose cost-reducing R&D, and two of them merge. Section 3 (pp. 17–22) adds integration problems that multiply the merged firm's R&D cost by $\alpha$, between 1 and 2. In the version where the merged firm moves first, output rises only if $\alpha<4/3$ (p. 19). In the version with sequential divisions it always rises (p. 20). If a joint venture has smaller integration problems, it performs better than the merger (p. 22).
    - *Maps to:* the merger side of our trade-off. A looser arrangement that avoids integration problems can beat a merger.
    - *Left for us:* licensing. The draft says "we do not consider the possibility to license the improved technology to competitors" (p. 23). The integration cost is a fixed multiplier, not reviews that grow with the number of teams, and there is no checking cost or certificate. The draft does not overturn answer 3. The published version should still be checked for an added licensing section.

14. **[Teece (1980)](https://richard-langlois.media.uconn.edu/wp-content/uploads/sites/1617/2017/10/Teece-JEBO-1980.pdf). Read.** A cost function with economies of scope "has no direct implications for the scope of the business enterprise" (p. 223). Know-how could be sold by contract, but disclosure and transfer problems can favor integration (pp. 227–229). Congestion and loss of control limit diversification (pp. 232–233).
    - *Maps to:* the whole trade-off, in words.
    - **[Grimpe and Hussinger (2009)](https://www.zew.de/fileadmin/FTP/dp/dp08042.pdf). Pages 4–7 read.** They contrast licensing contracts with mergers, whose integration "comes at the price of high coordination costs" (pp. 5–6), and note that trading patents has transaction costs of its own. The paper is empirical, on 657 acquired European firms, and does not model the choice.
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

### Checking, certification and the cost of adopting

22. **Ceccagnoli and Jiang (2013, [doi](https://doi.org/10.1002/smj.2020)). Pages 404–410 read; results from the abstract.** A technology supplier either licenses to an incumbent or enters the product market itself. The buyer's integration cost falls with the supplier's ability to transfer the technology and the buyer's ability to absorb it. Licensing happens only if the joint gain exceeds that cost (p. 408). The data cover 519 small US firms, 1996–2007.
    - *Maps to:* the licensing side of our trade-off. This is the closest formal result to "the user's cost of adopting decides whether licensing happens".
    - *Left for us:* the alternative is entry by the supplier, not a merger of rivals. There is one buyer, so nothing is duplicated across licensees, and there is no certificate.

23. **Caro, Chintapalli, Rajaram and Tang (2018, [doi](https://doi.org/10.1287/msom.2017.0653)). Main results read; proofs not.** Two buyers audit one supplier. They can audit separately, share reports, or run one joint audit with a shared cost and a collective penalty. The joint audit gives the highest compliance (Proposition 1) and buyers do at least as well as when auditing separately (Proposition 3, p. 370). Sharing separate reports can lower compliance when audits are cheap, because each buyer relies on the other (p. 370).
    - *Maps to:* duplicated checking of one library by several users, and a warning that shared checks can weaken checking.
    - *Left for us:* the number of buyers and their ownership are fixed. There is no license or merger.
    - Diamond (1984) is the classic case of one monitor replacing repeated monitoring by many lenders (secondary only). Fang and Cho (2020, doi 10.1287/msom.2019.0837) treat joint and shared audits as a cooperative game (abstract only). Orsdemir, Hu and Deshpande (2019, doi 10.1287/msom.2018.0744) have firms integrate vertically to ensure responsible supply (abstract only).

24. **[Schuster and Maertens (2013)](https://ageconsearch.umn.edu/record/146557). Results and conclusion read in the working paper.** Peruvian asparagus exporters, 1993–2011. Certification overall lowers the share bought from outside producers by 20 percentage points in their preferred estimate (6 to 32 across methods, p. 21). The sign depends on what is certified: standards for growing the crop lower outside sourcing by 24 points, while standards for processing raise it by 14 points (p. 25). The authors say firms integrate to control and trace the certified growing stage, and buy more from outside to spread the fixed cost of certifying a plant (p. 26).
    - *Maps to:* our second statement, as evidence partly against it. Certification has been linked to ownership boundaries, and the overall effect was more integration.
    - *Left for us:* the certified party here is a producer and its supply chain, not a shared input used by rivals. A model should say when a certificate travels with the library and when each owner's own use must be certified.

25. **Certification theory.** Stahl and Strausz (2017, [doi](https://doi.org/10.1093/restud/rdw064); pp. 1–2 read): buyers use certification to inspect and sellers use it to signal, and certification paid for by sellers gives more transparency. Creane, Jeitschko and Sim (2019, DICE Discussion Paper 312; opening read): certification can lower welfare through its effect on markets even when it improves allocation. Hui, Saeedi, Spagnolo and Tadelis (2023; abstract only): a stricter quality threshold on eBay changed entry and the quality of sellers.
    - *Maps to:* who should pay for a library's certificate. We saw nothing on the ownership of the firms that use the certified product.
    - Blair, Williams and Lin (2008; abstract only) discuss how standards and assurance services affect the choice to make or buy. The link from certification to firm boundaries is therefore not new in words.

26. **Certification in practice.** The Canadian [Common Criteria page](https://www.cyber.gc.ca/en/tools-services/common-criteria) (excerpt read) says a certificate is only one part of a buyer's own risk review, although member countries recognize each other's certificates. Work on medical device approval (Grennan and Town 2020, snippet only) weighs better information against the cost and delay of entry. Searches on SOC 2 reports returned vendor guides and no economic model. We found credit ratings covered only through the general theory above.
    - *Maps to:* an accepted certificate may cut, but not remove, each owner's checking.

27. **[Freeman and Sivarajan (2026)](https://arxiv.org/abs/2612.31632). Read, except parts of the appendices.** One synthetic company chooses to build, buy or share AI agents, in a simulation on synthetic assumptions. Every option keeps "common evaluation, security and change-management work" (p. 3), and delivery on the shared platform still takes about 44% of the in-house person-days (p. 7). Reuse pays once enough agents share the fixed cost (equation 6, p. 5).
    - *Maps to:* the premise that a buyer's checking cost remains after purchase. The figures are assumptions, not evidence.
    - *Left for us:* rival owners, a license price, mergers and certificates are all absent.

28. **[Klotz (2026)](https://arxiv.org/abs/2604.26482). Read in full.** A conceptual paper on building or buying software. Vendors spread compliance work across customers (p. 3), and the burden of showing compliance favors "certified external solutions" (p. 4). It expects vendors to stay strongest in regulated categories and calls this a hypothesis (p. 13).
    - *Maps to:* the first half of our second statement, in words: certification can favor concentrated software supply.
    - *Left for us:* a model, and the ownership of the producers. A related empirical draft finds that European privacy rules raised concentration among web technology vendors (Johnson, Shriver and Goldberg 2020, abstract only).

29. **[Argente, Moreira, Oberfield and Venkateswaran (2025)](https://www.nber.org/papers/w34160), "Scalable Expertise". Main text read in full, appendices not.** A firm divides its effort between expertise it can use in all its products and expertise local to one. More productive firms choose more of the first (Proposition 1, p. 12), and higher demand raises concentration among a fixed set of firms (Proposition 8, p. 18). Product features introduced by such firms spread more to other firms (pp. 31–32), which the paper treats as an externality.
    - *Maps to:* a shared library inside one owner.
    - *Left for us:* there is no licensing, merger, checking cost or certificate.

30. **[Catovic (2026)](https://arxiv.org/abs/2603.23685). Read in full.** Builders compete for a fixed amount of user attention with free entry. Concentration rises with the strength of reinforcement (Proposition 13, p. 19), and entry can be above or below the level best for consumers (Proposition 15).
    - *Maps to:* only the entry question we have dropped.

**What the two searches leave.** Nothing we read shows that the cost of checking decides between licensing and merging, or that a common certificate changes the concentration of ownership. The closest single paper is Faulí-Oller and Sandonís (2003): it has our choice between a license and a merger of rivals, and footnote 4 sets aside the differences we would study. Kleer is closest on the cost of merging, and Ceccagnoli and Jiang on the cost of licensing.

## The open claim, and who would object

**Candidate statement (conjecture).** Let licensees review incidents only inside their own firm, and let each licensee check the library before using it. A license then gives each producer the shared library without adding cross-owner reviews. A merger adds those reviews but also pools learning. For $a<\beta$, one developer could supply the software while many firms produce. For $a>\beta$, a license competes with the saving from pooled learning.

**What is elementary (ours).** Hold output fixed and let $n$ owners use one library. Let each check cost $V$ hours, let a merger add $R$ hours of cross-team review, and let it save $L$ hours through pooled learning. If the merged firm checks once, licensing takes fewer hours exactly when $(n-1)V<R-L$. A certificate replaces $V$ by whatever checking each owner still does. If that is zero, licensing wins whenever $R>L$. This is bookkeeping and would not carry a paper. The content must come from how $R$ and $L$ depend on $a$, $\beta$ and the number of teams, from how much checking firms choose, and from prices.

The paper's discussion already describes this mechanism in words and disclaims any theory of prices or entry. A new paper would need four things.

- **A theorem** comparing hours under one owner, under a developer with licensees, and under separate private libraries.
- **The cost of licensing.** Each licensee must check the library, and fixes found by one licensee may need review by the others. If these costs are large, the advantage disappears. The amount of checking should be a choice, because users who rely on a shared check may check too little (Caro et al.).
- **The certificate.** Say what it covers, who pays for it, and how much checking each owner still does. If each owner's own use must be certified, the evidence in item 24 suggests it may favor integration.
- **A pricing rule.** Fees above marginal cost distort output, and the seller may restrict the number of licensees.

Likely objections:

| Who | Objection | Possible reply |
|---|---|---|
| Readers of Teece and Williamson | The boundary depends on contracting problems, as argued in 1980 | The merger cost here comes from review, and its exponent can be measured. This fails if the license is simply assumed to be free of hazards |
| Patent-licensing readers, Roy, Kabiraj and Mukherjee, Faulí-Oller and Sandonís | Merging versus licensing is an old comparison | Their instruments are technologically equivalent in the parts we read; ours are not |
| Readers of Kleer | Integration problems in cost-reducing mergers are already modelled | Agree and cite. Licensing is left out there, and the cost does not grow with the number of teams |
| Readers of Ceccagnoli and Jiang | The user's integration cost already decides whether licensing happens | Agree and cite. Their alternative is entry by the supplier, with one buyer and no repeated checks |
| Readers of Caro et al. and Diamond | One shared check replacing many is known | Agree and cite. Ownership is fixed there; we ask what the saving does to it |
| Empirical readers of certification | Standards led exporters to integrate | The sign depended on what was certified. The result needs a condition on this |
| Jiang and Rubinton | Nonrival software against a cost of scope is their model | They do not compare ownership with licensing between rivals, as far as we found |
| Readers of Dasgupta and Stiglitz, Sutton and Vives | The number of firms follows from known conditions | Agree and cite them. The regime result is an application |

**Recommendation.** Do not build a paper around entry and the number of firms. Use those results as a short, credited section, and put the effort into the licensing theorem. Before drafting, check the published version of Kleer (2012), read Roy, Kabiraj and Mukherjee (1999) and Marjit, Kabiraj and Mukherjee (2000) in full, and open the Columbia copy of Dasgupta and Stiglitz (1980). The four convergence papers matter only if we state a convergence rate.

## Coverage

We searched for free-entry Cournot competition with cost-reducing R&D, endogenous sunk costs, excess entry, contestable natural monopoly, licensing of innovations, merging versus licensing, and recent work on AI, data and software market structure, and followed citations from the papers above. A second pass searched for licensing against merging with integration or checking costs, duplicated audits and due diligence, certification theory, Common Criteria, SOC 2, credit ratings, medical device approval, absorptive capacity, the cost of integrating purchased software, and AI assurance. Several originals were behind paywalls and are marked. A failed search is not proof of novelty.

These appeared in search results and were not read: Lin and Luo (2025) on open and closed AI; OECD (2026) on agentic AI; Pieri (2024) on hierarchies and the market for knowledge; Demirer et al. (2025), NBER 34608; De Ridder (2024); Spulber (2012) and a Cassiman and Veugelers paper on acquiring technology, whose downloads failed; Poddar (2025) on exclusive licensing and absorptive capacity; and arXiv 2407.20847, 2609.26172 and 2607.28023 on AI assurance and compliance. Full copies of Roy, Kabiraj and Mukherjee (1999) and of Marjit, Kabiraj and Mukherjee (2000) are the ones to read first.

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
@article{rkm, author={Roy, Prithvijit and Kabiraj, Tarun and Mukherjee, Arijit}, title={Technology Transfer, Merger and Joint Venture: A Comparative Welfare Analysis}, journal={Journal of Economic Integration}, volume={14}, number={3}, pages={442--466}, year={1999}}
@article{mkm, author={Marjit, Sugata and Kabiraj, Tarun and Mukherjee, Arijit}, title={Bilateral Agreements in a Multi-Firm Industry: Technology Transfer and Horizontal Merger}, journal={Pacific Economic Review}, year={2000}, note={doi:10.1111/1468-0106.00089. Check volume and pages}}
@article{gmp, author={Gonz{\'a}lez-Maestre, Miguel and Pe{\~n}arrubia, Diego}, title={Innovation, Merger Policy and Technology Transfer}, journal={Investigaciones Econ{\'o}micas}, volume={29}, number={1}, pages={181--201}, year={2005}}
@techreport{ghu, author={Grimpe, Christoph and Hussinger, Katrin}, title={Building and Blocking: The Two Faces of Technology Acquisition}, institution={ZEW}, type={Discussion Paper}, number={08-042}, year={2009}, note={First version June 2008}}
@article{cj, author={Ceccagnoli, Marco and Jiang, Lin}, title={The Cost of Integrating External Technologies: Supply and Demand Drivers of Value Creation in the Markets for Technology}, journal={Strategic Management Journal}, volume={34}, number={4}, pages={404--425}, year={2013}}
@article{ccrt, author={Caro, Felipe and Chintapalli, Prashant and Rajaram, Kumar and Tang, Chris S.}, title={Improving Supplier Compliance Through Joint and Shared Audits with Collective Penalty}, journal={Manufacturing and Service Operations Management}, volume={20}, number={2}, pages={363--380}, year={2018}}
@article{sm, author={Schuster, Monica and Maertens, Miet}, title={Do Private Standards Create Exclusive Supply Chains? New Evidence from the {P}eruvian Asparagus Export Sector}, journal={Food Policy}, volume={43}, pages={291--305}, year={2013}}
@article{ss, author={Stahl, Konrad and Strausz, Roland}, title={Certification and Market Transparency}, journal={Review of Economic Studies}, year={2017}, note={doi:10.1093/restud/rdw064. Check volume and pages}}
@misc{frs, author={Freeman, Brian and Sivarajan, Sashi}, title={Build, Buy or Share for Enterprise {AI} Agents: A Stochastic Framework for Cost, Value, Reuse and Rollout Timing}, note={arXiv:2612.31632}, year={2026}}
@misc{klotz, author={Klotz, David}, title={The Buy-or-Build Decision, Revisited: How Agentic {AI} Changes the Economics of Enterprise Software}, note={arXiv:2604.26482}, year={2026}}
@misc{catovic, author={Catovic, Armin}, title={The Economics of Builder Saturation in Digital Markets}, note={arXiv:2603.23685}, year={2026}}
@techreport{amov, author={Argente, David and Moreira, Sara and Oberfield, Ezra and Venkateswaran, Venky}, title={Scalable Expertise: How Standardization Drives Scale and Scope}, institution={National Bureau of Economic Research}, type={Working Paper}, number={34160}, year={2025}}
```
