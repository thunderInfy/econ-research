# econ-research

The Econ Office is Aditya Rastogi’s multi-agent AI research system.

Models, proofs, simulations and papers on the economics of AI and organizations.
This is work in progress. Nothing here is peer reviewed.

## Specialization, Coordination, and the Size of AI Firms

Aditya Rastogi (Quetic)

**Working paper awaiting peer review**

[Read the paper](papers/ai-teams/main.pdf) · [Supplementary material](papers/ai-teams-supplement/main.pdf) · LaTeX source of the [paper](papers/ai-teams/main.tex) and [supplement](papers/ai-teams-supplement/main.tex) · [Build and replication guide](papers/ai-teams/README.md)

### Abstract

Building on *Organizing Intelligence*, we examine the
determinants of optimal team size and firm size in AI production. As
the market grows, a single AI firm can account for nearly all orders
even as the share handled by its largest operating team tends to zero.
A firm with more teams can spread software development over more orders,
but the time each team spends reviewing exceptions, the cases that the
software misses, limits the orders it can handle. We study firms that
share software only internally, apply one review rule to all their teams,
and flag a fixed fraction of exceptions, strictly between zero and one,
for review spread evenly over these teams. Every operator on a reviewing
team reads each exception sent to it. The share of cases missed falls as
a power of development hours, the miss-rate exponent, and the average
number of teams reviewing a flagged exception rises as a power of the
number of teams in the firm, the reporting exponent. With both exponents
fixed, in every cost-minimizing allocation, the largest firm's share of
orders tends to one as the market grows if the miss-rate exponent is
larger, and output per firm remains uniformly bounded if the reporting
exponent is larger. With local review and software shared freely across
firms, common ownership has no cost advantage when whole teams can be
regrouped. Gains from specialization depend on how tasks are initially
assigned and on the cost of reassigning them. In a competitive market,
replacing generalist AI models with specialized ones at the same hourly
rent and average skill on each task can displace human specialists.

### Replication

The [analysis tree used for the paper](https://github.com/thunderInfy/econ-research/tree/b1b66b6bfced11add4cb4a8ffb68dd7aff6ff051/analysis) has six directories with their own instructions. The paper and supplement use these four, and the supplement also uses one script, `scope.py`, from a fifth, [market](analysis/market/README.md). They do not use the rest of `market` or anything in [auditing](analysis/auditing/README.md).

- [Assignment, human participation, coordination, capacity, routing and unequal firms](analysis/robustness/README.md) (Figure 2 and the reassignment check in §2.5)
- [Review across sites, firm counts and repeated AI reviews](analysis/review/README.md) (Figures 3 and 4, and the repeated-review counts in §8 and Appendix F.10)
- [Team composition and productivity](analysis/composition/README.md) (Figure S1)
- [Software sharing and ownership](analysis/inheritance/README.md) (Figure S2)

[Figure 1](papers/ai-teams/figures/scope.tex) is a diagram drawn in LaTeX.

From the checkout root with CPython 3.12, run the following command to compare 19 outputs byte for byte and check the reassignment calculation. The [guide](papers/ai-teams/README.md) gives separate commands for the three invoice studies.

```sh
python3 -IB analysis/robustness/run.py
```

## Other work

- [Whose Time Does the Next Job Require? Specialization and Scale in AI Teams](papers/organizing-work/main.tex)
- [Auditing extension: numerics](analysis/auditing/README.md) (not used in the paper)
- [Market version: numerics](analysis/market/README.md) (not used in the paper, except that `scope.py` checks costs in Appendix F.10 of the supplement)
- [Open questions and working notes](notes/)

The [merge check](tools/check.py) builds the papers and runs all four studies and the auditing and market tests. With uv and Tectonic 0.17.0 installed, run the CI command from the checkout root to select CPython 3.12.

```sh
uv run --no-project --python cpython@3.12 python3 -I tools/check.py
```
