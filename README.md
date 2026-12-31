# econ-research

The Econ Office is Aditya Rastogi’s multi-agent AI research system.

Models, proofs, simulations and papers on the economics of AI and organizations.
This is work in progress. Nothing here is peer reviewed.

## Specialization, Coordination, and the Size of AI Firms

Aditya Rastogi (Quetic)

**Working paper awaiting peer review**

[Read the PDF](papers/ai-teams/main.pdf) · [LaTeX source](papers/ai-teams/main.tex) · [Build and replication guide](papers/ai-teams/README.md)

### Abstract

Building on *Organizing Intelligence*, we examine the
determinants of optimal team size and firm size in AI production. As
the market grows, a single AI firm can account for nearly all orders
even as the share handled by its largest operating team tends to zero.
Adding teams spreads software development over more orders, while
reviewing exceptions limits orders per team. The result holds when
software is shared only within a firm, a fixed fraction of exceptions
is flagged for review spread evenly over its teams, and the miss-rate
exponent, the power at which exceptions fall with development hours,
exceeds the reporting exponent, the elasticity of the average number of
teams reviewing a flagged exception with respect to the number of
teams. If the reporting exponent exceeds the miss-rate exponent, output
per firm remains uniformly bounded in every cost-minimizing allocation.
With local review and software shared freely across firms, common
ownership has no cost advantage. Gains from specialization depend on
initial task assignments and reassignment costs. In a competitive
market, specialized AI models can displace human specialists even at
equal rents and average skill.

### Replication

The [analysis tree used for the paper](https://github.com/thunderInfy/econ-research/tree/d839c73b262337217593d3d1c7ba40504ebba93f/analysis) contains four studies with their own instructions.

- [Assignment, human participation, coordination, capacity, routing and unequal firms](analysis/robustness/README.md) (Figure 2 and the reassignment check in §2.5)
- [Review across sites and firm counts](analysis/review/README.md) (Figures 3 and 4)
- [Team composition and productivity](analysis/composition/README.md) (Figure 5)
- [Software sharing and ownership](analysis/inheritance/README.md) (Figure 6)

[Figure 1](papers/ai-teams/figures/scope.tex) is a diagram drawn in LaTeX.

From the checkout root with CPython 3.12, run the following command to compare 19 outputs byte for byte and check the reassignment calculation. The [guide](papers/ai-teams/README.md) gives separate commands for the three invoice studies.

```sh
python3 -IB analysis/robustness/run.py
```

## Other work

- [Whose Time Does the Next Job Require? Specialization and Scale in AI Teams](papers/organizing-work/main.tex)
- [Open questions and working notes](notes/)

The [merge check](tools/check.py) builds the papers and runs all four studies. With uv and Tectonic 0.17.0 installed, run the CI command from the checkout root to select CPython 3.12.

```sh
uv run --no-project --python cpython@3.12 python3 -I tools/check.py
```
