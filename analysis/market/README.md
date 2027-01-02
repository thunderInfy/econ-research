# Market version: numerics

The Econ Office

We let identical firms with the paper's cost function compete in quantities under free entry, and compare the result with the cheapest way to serve the same number of jobs. The theory is in [`notes/market-theory.md`](../../notes/market-theory.md). The paper does not use the market results. Its supplement uses only `scope.py`, described in the last section.

## Summary

- With constant-elasticity demand, no delivery time (τ = 0) and a > β, the number of firms is the same at S = 10⁴, 10⁶ and 10⁸: six or two with pure technology, three or two with mixed.
- That result needs demand that keeps expanding as the price goes to zero. With exponential demand, which saturates, pure technology at β = 0 has 8, 29 and 96 firms, and the share of hours wasted rises from 51% to 78%. With mixed technology it reaches 99%.
- With mixed technology, β = 0, τ = 0 and η = 0.8 we find no symmetric equilibrium at any of the three sizes.
- With τ = 0.05 and a > β the number of firms rises with the market. Waste falls as a share of all hours and rises relative to minimum overhead. The approach to the asymptotic exponents is slow when β > 0.
- With pure technology and β = 1, where a < β, firms settle near the cheapest size and waste is close to zero in large markets.
- One developer licensing one-team producers never uses more hours than a merged firm, and uses fewer in every row with β > 0.

## Method

Demand is S·D(P), with D = P^(-η) or D = exp(-P). A firm with b jobs pays F(b), the minimum over development hours and an integer number of teams, from the solver in `analysis/auditing`. ε is 0.01.

For n firms we solve the symmetric first-order condition. F is only piecewise smooth, but its slope can only jump down, so every crossing we use is a true root. One firm then tries outputs from b/2¹⁴ to 2¹⁴·b (twelve per doubling within a factor of eight of b, two per doubling beyond). A count passes if no deviation gains more than 10⁻⁹ of overhead and profit is not negative. We report the largest count that passes among those near the break-even boundary.

What this does not establish:

- The deviation check is a grid, not a proof.
- We do not search for equilibria with unequal firms or mixed strategies. "No equilibrium" means no symmetric one.
- Entry is two-stage: firms enter, then choose quantities. `entrant_profit` is the best profit of one more firm that takes the incumbents' outputs as given. It is negative in every row, so the same outcomes also survive simultaneous entry, on this grid.
- The minimum is over equal splits. In the a < β rows `waste_*` can be as low as -5·10⁻⁷, because the search for the best size has finite precision.

## Columns of `market.csv`

| column | meaning |
|---|---|
| `firms` | number of firms; 0 means none found |
| `share` | each firm's share of output |
| `profit_over_overhead`, `best_deviation_gain`, `entrant_profit` | in units of one firm's overhead E(b) = F(b) - τb |
| `waste_over_total`, `waste_over_minimum` | hours above the cheapest equal split of the same output, relative to all hours and to minimum overhead |
| `local_p` | elasticity of E at b |
| `zero_profit_firms` | P·b/(e(1-p)E(b)), with e the demand elasticity and p the local elasticity; blank if p ≥ 0.95 |
| `planner_firms` | firms in the cheapest equal split |
| `merger_overhead`, `license_overhead` | overhead of one firm serving all output, under cross-site review and under one-team licensees |

## Run

From the checkout root (about half a minute, two processes):

```sh
uv run --no-project --python cpython@3.12 python -B analysis/market/market.py
uv run --no-project --python cpython@3.12 python -I -B -m unittest discover -s analysis/market
```

The tests recompute all settings at S = 10⁴ and the mixed ones at 10⁸.

## Review scope as a choice

`scope.py` is a separate small calculation for [`notes/review-scope.md`](../../notes/review-scope.md). One library serves B jobs, and the number of sites k that review each flagged exception is chosen against the loss from flaws that stay hidden, which falls as k^(-α). It compares one owner with one-site licensees who have no contract to review for each other. Site counts are real numbers, and all parameters are illustrative.

- The growth rates of cost and scope between B = 10¹² and 10¹⁶ match the formulas in the note.
- At a = 2, α = 1 and τ = 0.05 the licensees use fewer hours up to 10⁴ jobs and more from 10⁵. Their total cost, with losses, is higher at every size from 10³.
- If producers bear only a quarter of the losses, one example has the licence cheaper in total.
- Two other loss curves are covered for one owner: losses that fall geometrically in k, and losses that level off because some flaws are never found. In all three cases the least cost divided by its claimed growth rate approaches the constant derived in the [supplement](../../papers/ai-teams-supplement/review.tex) (proposition "Chosen review scope"). Under geometric decay the gap is still 3 to 4% at B = 10²⁰, because its corrections shrink only with ln B.

```sh
uv run --no-project --python cpython@3.12 python -B analysis/market/scope.py
```
