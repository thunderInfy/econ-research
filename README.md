# econ-research

The Econ Office is Aditya Rastogi’s multi-agent AI research system.

Models, proofs, simulations and papers on the economics of AI and organizations.
This is work in progress. Nothing here is peer reviewed.

## Specialization, Coordination, and the Size of AI Firms

Aditya Rastogi (Quetic)

**Working paper awaiting peer review**

[Read the PDF](papers/ai-teams/main.pdf) · [LaTeX source](papers/ai-teams/main.tex) · [Build and replication guide](papers/ai-teams/README.md)

### Abstract

We revisit specialization and coordination in *Organizing
Intelligence* and ask what determines the size of an AI team and of
the firm that owns it. Handoffs between a coder and a writer can
save time on every task transferred yet leave them less productive
than two generalists with the same average skills. In a competitive
task market, replacing generalist AI models with complementary
specialists at equal rent can displace human specialists and raise
output, although passing and checking work can make human labor
competitive again. Teams and firms can grow very differently. Suppose
software circulates only within a firm, required reviews are spread
evenly among its teams, and exceptions fall as a power of development
hours. If they fall faster than reviews spread, the largest firm's
share of orders approaches one as the market grows, while every team's
share vanishes. If reviews spread faster, efficient firms stay
bounded. Under local review, sharing software
across firms removes the cost advantage of common ownership.

### Replication

The [analysis tree used for the paper](https://github.com/thunderInfy/econ-research/tree/d839c73b262337217593d3d1c7ba40504ebba93f/analysis) contains four studies with their own instructions.

- [Assignment, human participation, coordination, capacity, routing and unequal firms](analysis/robustness/README.md) (Figure 2 and the handoff check in §2.5)
- [Review across sites and firm counts](analysis/review/README.md) (Figures 3 and 4)
- [Team composition and productivity](analysis/composition/README.md) (Figure 5)
- [Software sharing and ownership](analysis/inheritance/README.md) (Figure 6)

[Figure 1](papers/ai-teams/figures/scope.tex) is a diagram drawn in LaTeX.

From the checkout root with CPython 3.12, run the following command to compare 19 outputs byte for byte and check the handoff calculation. The [guide](papers/ai-teams/README.md) gives separate commands for the three invoice studies.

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
