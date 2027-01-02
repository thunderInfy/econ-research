# Prior work on separating review from production inside firms

The Econ Office

The auditing extension lets a firm pay a setup cost $K$ and hire auditors for cross-site review, so that operators no longer do it. It proposes that the threshold for one firm to own all jobs falls from $a=\beta$ to $a=\beta/(1+\beta)$, and that any fixed nondelegable share of review restores $a=\beta$. Here $a$ is the miss-rate exponent and $\beta$ the reporting exponent. We searched for both statements and did not check the extension's proofs.

## Verdict

**We found no earlier statement of the $\beta/(1+\beta)$ threshold in the work listed here. The idea behind it is old.**

- **May be claimed:** only that we found no earlier statement of this threshold in the work listed here, and only once the threshold is proved. We make no novelty claim for the nondelegable share. The extension proves its effect only on the threshold for vanishing average overhead, and does not show that it restores the whole ownership result.
- **Must be credited:** supervisors who do not produce, and layers of hired supervision that leave firm size without a limit (Calvo and Wellisz); a minimum scale for in-house specialist verification (Zhang). Also the comparison of a gain exponent with a coordination exponent (Becker and Murphy), and a nonrival input set against a separate convex cost of more sites (Jiang and Rubinton).
- **Should not be claimed:** that separating verification from production removes limits to firm size is new in general, or that the exponent algebra is a contribution.

## Our own paper comes first

The supplement already contains two parts of the idea.

- "Rotating Reviewers Within a Site" (`development.tex`, `app:model`) has $n^\alpha$ of a site's $n$ staff review each exception. Review then adds to total hours, and one large site is feasible when $a>\alpha$.
- The proof on site capacity (`app:capacity`) notes that delivery workers hired separately and exempt from review would add exactly their own hours.

Comparing the first with the extension shows what produces the lower threshold (our derivation, leading order only). Let $X$ be exceptions.

- **Extension:** breadth depends on the $N$ operating sites. Since $N>X$, audit hours are of order $X N^\beta\ge X^{1+\beta}$, which gives $\beta/(1+\beta)$.
- **Auditors count toward breadth:** if total staff $n$ includes the auditors and each exception needs $n^\beta$ checks, then $n\gtrsim X n^\beta$, so $n\gtrsim X^{1/(1-\beta)}$ for $\beta<1$. The threshold is $a=\beta$ again.

Hiring auditors therefore lowers the threshold only if they do not themselves enlarge the set that must be consulted. The paper should state and defend that assumption.

The lower threshold comes from having one reader per cross-site review; dedicated auditors are one way to get it.

The main text also allows a firm to send exceptions to one designated site (`rev:designation`, citing Bolton and Dewatripont, pp. 817 and 821). Every operator there still reviews every exception, so output per firm stays bounded in that example. Choosing the reviewing site is thus different from hiring auditors.

## Closest papers

1. **Calvo and Wellisz (1978)**, read in full. Only the lowest layer produces, and each higher layer supervises the one below (§II, p. 946). If workers cannot tell when they are watched, profit grows without bound in the number of layers, provided the first hired layer pays (§II, pp. 946-948). If they can tell, a limit may return through loss across layers (§III, pp. 949-951). Knowing is not enough by itself: the authors add the condition that supervised effort stays below a bound less than one (condition 21', p. 950). There is one owner, whose effort is set to one (p. 947), but no fixed share of supervision is reserved for the owner. This is the closest precedent for hired review allowing large firms, and no precedent for our nondelegable share. It concerns effort incentives, with no shared library, review exponents or division of a market among owners.

2. **[Garicano and Rossi-Hansberg (2005)](https://www.nber.org/papers/w11458)**, §2.2, pp. 7-8, building on Garicano (2000). Managers do no production and only answer questions, so their number is proportional to the problems workers cannot solve. This is the extension's labor accounting with a constant number of checks per exception. Their results concern matching, wages and layers, and contain no threshold for firm size.

3. **[Becker and Murphy (1992)](https://www.nber.org/chapters/c11238)**, in the 1994 reprint, eqs. (9)-(11) and (15). Team size balances gains from specialization against coordination costs, and with constant elasticities an interior optimum needs the cost exponent to exceed the gain exponent. The coordination cost is given, and the team cannot change who bears it.

4. **[Jiang and Rubinton (2025)](https://hannahrubinton.com/files/JiangRubinton_NonRival.pdf)**, eqs. (15)-(17) and (26). Nonrival software favors more establishments, against a separate convex span-of-control cost (estimated exponent 1.29). The extension turns our review cost into a cost of this additive kind. They have no choice of reviewing staff and no threshold for one owner. We already cite this paper.

5. **[Van Zandt and Radner (2001)](https://pages.stern.nyu.edu/~rradner/publishedpapers/97RealTime.pdf#page=20)**, §6.1, p. 564, already cited, and **Van Zandt (2002)**, Propositions 4.1-4.2, pp. 9-11 of the working paper. The first says that "simply increasing the managerial staff along with the size of the firm does not eliminate organizational diseconomies of scale", because processing takes time, and quotes Kaldor (1934, p. 68) to the same effect. In the second, size is unbounded when administrators are free and bounded when they are paid. Both are warnings for the extension, which assumes that checks cause no delay.

6. **[Yang et al. (2024)](https://arxiv.org/pdf/2409.02884v2#page=7)**, §2.1, eqs. (3)-(4), pp. 7-8. Dedicated regulators handle interactions among functional units. Their number grows with the square of the units, which caps system size, and compartments make it linear. This is the closest formula for separate reviewers growing faster than production. Nothing in it is shared like our library, so no second exponent offsets that growth.

7. **[Lindbeck and Snower (2003)](https://www.ifn.se/media/sezp4khx/wp598.pdf)**, §2.1, eqs. (1)-(4), pp. 4-5. Output and transaction costs are both power functions of the number of plants, and their balance sets firm size. The organization of review is not chosen. We already cite the IZA version of this paper.

8. **[Klein and Wieczorek (2026)](https://arxiv.org/pdf/2602.21401v1#page=7)**, §5.1, eq. (3) and Proposition 1. Checking AI agents costs $bk^\gamma+dqk^2$ for a task with $k$ providers, and becomes quadratic when coupling grows with the ecosystem. This is the nearest AI paper with verification exponents. It does not let a firm reassign checking or derive ownership shares.

9. **Zhang (2026)**, [SSRN 7086002](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7086002), version of July 28, 2026 (printed page numbers), main text read. Checking AI output can be done by its user, bought from a specialist, or given to an in-house specialist (pp. 14-15). An in-house specialist needs a minimum volume of tasks (Lemma 4, pp. 34-35; Theorem 4, pp. 39-40; Proposition 7, p. 42). Above it, a firm takes checking in-house only where the outside market fails through weak enforcement and the specialist's gain covers the cost of governing one; otherwise it checks its own output. This is the nearest paper in title and theme. Its minimum volume plays a role similar to our setup cost $K$, which also keeps small firms from hiring auditors, but it comes from filling a specialist's capacity, pooling risk and building a record of losses. We found nothing in it on hours as a function of the number of sites, and no threshold for one firm to own all jobs.

10. **Şahin and Wenzel (2026)**, [SSRN 7536607](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7536607), read in full. One firm with one human reviewer chooses team size and inspection effort per piece; the error-catching function and agent reliability are given (pp. 4-6). More reviewers need "a separate model" (p. 26), and there are no hired auditors, rival owners or market shares. With a fixed cost per missed error, inspection eventually stops and team size grows with the square root of task value if unverified production has the higher revenue rate (Propositions 5.1 and 5.6, pp. 13-15). If a verifying configuration has the higher rate, inspection persists and size is bounded (Proposition 5.7, p. 15). Two exponents resemble ours: $1/(1+\gamma)$ for uninspected team size in task value, when missed-error cost grows as $N^\gamma$ (Proposition 6.7, pp. 20-21), and $1/(1+\beta)$ in the throughput-maximizing team at fixed inspection effort, when review time grows as $N^\beta$ (Remark 5.2, p. 13; not an exponent in task value). Both balance two powers, as our $\beta/(1+\beta)$ does, but they give the size of one team. They are not a threshold for one owner holding all jobs.

[Catalini, Hui and Wu (2026)](https://arxiv.org/pdf/2602.20946v2) also treat human verification as the scarce input. We found no firm-size threshold in their propositions.

## Coverage

We searched for communication networks, knowledge hierarchies, span of control, delegated monitoring, inspection and audit, coordination costs, nonrival inputs and AI oversight. A failed search is not proof of novelty. We saw only the introduction of Garicano (2000), and only abstracts for Keren and Levhari (1983) and Diamond (1984). We read Calvo and Wellisz (1978) and Şahin and Wenzel (2026) in full. In Zhang (2026) we read the main text and the proofs of Lemmas 4 and 5 and Proposition 7, with part of the proof of Theorem 4. We only searched its other proofs and appendices, for terms on sites, establishments and scale.

## Candidate BibTeX

```bibtex
@article{cw, author={Calvo, Guillermo A. and Wellisz, Stanislaw}, title={Supervision, Loss of Control, and the Optimum Size of the Firm}, journal={Journal of Political Economy}, volume={86}, number={5}, pages={943--952}, year={1978}}
@article{gar, author={Garicano, Luis}, title={Hierarchies and the Organization of Knowledge in Production}, journal={Journal of Political Economy}, volume={108}, number={5}, pages={874--904}, year={2000}}
@techreport{grh, author={Garicano, Luis and Rossi-Hansberg, Esteban}, title={Organization and Inequality in a Knowledge Economy}, institution={NBER}, number={11458}, year={2005}}
@article{bm, author={Becker, Gary S. and Murphy, Kevin M.}, title={The Division of Labor, Coordination Costs, and Knowledge}, journal={Quarterly Journal of Economics}, volume={107}, number={4}, pages={1137--1160}, year={1992}}
@unpublished{vz, author={Van Zandt, Timothy}, title={Structure and Returns to Scale of Real-Time Hierarchical Resource Allocation}, year={2002}}
@misc{yang, author={Yang, Vicky Chuqiao and Kempes, Christopher P. and Redner, S. and Arroyo, Jos{\'e} Ignacio and West, Geoffrey and Youn, Hyejin}, title={How much regulation do we need from genomes to society?}, note={arXiv:2409.02884v2}, year={2024}}
@misc{kw, author={Klein, Tassilo and Wieczorek, Sebastian}, title={The Headless Firm: How {AI} Reshapes Enterprise Boundaries}, note={arXiv:2602.21401v1}, year={2026}}
@misc{zhang, author={Zhang, Hong}, title={The Division of Verification: Adjudication, Liability, and the Boundary of the Firm in Checking {AI}}, note={SSRN 7086002, version of July 28, 2026}, year={2026}}
@misc{sw, author={{\c{S}}ahin, Ebubekir S{\i}dd{\i}k and Wenzel, Ansgar}, title={Verification-Bottlenecked Production: What Bounds the Scale of {AI} Agent Teams}, note={SSRN 7536607}, year={2026}}
```
