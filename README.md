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
Intelligence*. A coder and a writer can produce more than two
generalists with the same average skills in the same paid hours.
Longer reviews can reverse that ranking even when each handoff
still saves the specialists time. In a competitive task market,
replacing generalist AI models with an AI coder and an AI writer
at the same hourly rent can displace human specialists and raise
output. Time spent passing work between models and checking
results can make human labor competitive again.
Early gains in coordination and output per hour need not last.
Even with identical coordination at every size, one technology
can favor repeating small teams and another can favor a team
large enough to serve the whole market. If software can circulate only within a
firm, many small teams can minimize costs by sharing one library
under a common owner.

### Replication

The [analysis tree used for the paper](https://github.com/thunderInfy/econ-research/tree/2016c98f07a6f832ec8500f426c7acf5e0e2a742/analysis) contains four studies with their own instructions.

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
