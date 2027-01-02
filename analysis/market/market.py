"""Free-entry Cournot equilibria when firms have the paper's true cost F_beta.

Demand is S*D(P), with D = P^-eta or D = exp(-P). The second saturates: even at
a zero price buyers want only S jobs. Firms are identical and each pays
F(b) = tau*b + E(b). The number of firms and of teams are integers.

For n firms we find outputs b that solve the symmetric first-order condition,
then let one firm deviate to any output on a wide grid, with the exact F. The
free-entry count is the largest n whose candidate survives and breaks even.
"""

import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import exp, inf, log
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "auditing"))
from auditing import MIXED, PURE, Setting, distributed  # noqa: E402

TECH = {"pure": PURE, "mixed": MIXED}
SIZES = (1e4, 1e6, 1e8)
FIELDS = ("tech", "beta", "tau", "demand", "S", "firms", "output_per_firm", "price",
          "share", "profit_over_overhead", "best_deviation_gain", "entrant_profit",
          "waste_over_total", "waste_over_minimum", "local_p", "zero_profit_firms",
          "planner_firms", "merger_overhead", "license_overhead")
STEPS = 12  # deviation grid points per factor of two near b
TOLERANCE = 1e-9


class Cost:
    """E and F' at any output. Costs are cached because many n revisit them."""

    def __init__(self, tech, beta, tau):
        self.setting = Setting(TECH[tech], beta, tau=tau)
        self.tau = tau
        self.plan = lru_cache(maxsize=None)(lambda b: distributed(self.setting, b))

    def overhead(self, b):
        return self.plan(b).overhead

    def marginal(self, b):
        """Derivative of F with sites and development held at their optimum."""
        s, plan = self.setting, self.plan(b)
        n, h = plan.sites, plan.miss
        r = (1 - s.eps + s.eps * n**s.beta) / n
        d = 1 - r * b * h
        return ((s.tau + h) * d + (n + s.tau * b + b * h) * r * h) / (d * d)


class Demand:
    """Inverse demand. eta = None means D(P) = exp(-P)."""

    def __init__(self, eta, size):
        self.eta, self.size = eta, size

    def price(self, q):
        if self.eta is None:
            return max(0.0, log(self.size / q))
        return (self.size / q) ** (1 / self.eta)

    def revenue_slope(self, n, b):
        """Marginal revenue of one of n firms that each sell b."""
        q = n * b
        if self.eta is None:
            return log(self.size / q) - 1 / n
        return self.price(q) * (1 - 1 / (self.eta * n))


def candidates(cost, demand, n):
    """Outputs where marginal revenue falls through marginal cost.

    F' jumps down where the number of teams changes, so the gap between
    marginal revenue and F' only jumps up. Every downward crossing is then a
    true root, and bisection keeping gap(lo) > 0 >= gap(hi) converges to one.
    """
    def gap(y):
        b = exp(y)
        return demand.revenue_slope(n, b) - cost.marginal(b)

    top = log(demand.size * 1e6 if demand.eta else demand.size / n)
    grid = [top * i / 48 for i in range(-4, 49)]
    values = [gap(y) for y in grid]
    found = []
    for lo, hi, v, w in zip(grid, grid[1:], values, values[1:]):
        if v > 0 >= w:
            for _ in range(40):
                mid = (lo + hi) / 2
                if gap(mid) > 0:
                    lo = mid
                else:
                    hi = mid
            found.append(exp(lo))
    return found


def profit(cost, demand, rivals, x):
    return x * (demand.price(rivals + x) - cost.tau) - cost.overhead(x)


def best_output(cost, demand, rivals, b):
    """Highest profit on a grid from b/2^14 to b*2^14, dense near b."""
    near = (b * 2 ** (i / STEPS) for i in range(-3 * STEPS, 3 * STEPS + 1))
    far = (b * 2.0 ** (sign * i / 2) for i in range(7, 29) for sign in (-1, 1))
    return max(profit(cost, demand, rivals, x) for x in (*near, *far))


def equilibrium(cost, demand, n):
    """A verified symmetric equilibrium (b, profit, deviation gain), or None."""
    for b in candidates(cost, demand, n):
        own = profit(cost, demand, (n - 1) * b, b)
        if own < 0:
            continue
        # Staying out earns zero, which own >= 0 already beats.
        gain = best_output(cost, demand, (n - 1) * b, b) - own
        if gain <= TOLERANCE * cost.overhead(b):
            return b, own, gain
    return None


def breaks_even(cost, demand, n):
    return any(profit(cost, demand, (n - 1) * b, b) >= 0
               for b in candidates(cost, demand, n))


def free_entry(cost, demand):
    """Largest n with a verified equilibrium, searching down from break-even.

    With constant elasticity marginal revenue is positive only if n > 1/eta, so
    the search starts there. We assume that break-even fails once and for all as
    n rises, and test a few counts on both sides of the boundary because jumps
    in F' could break that order.
    """
    first = int(1 / demand.eta) + 1 if demand.eta else 1
    lo, hi = first - 1, first
    while breaks_even(cost, demand, hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if breaks_even(cost, demand, mid):
            lo = mid
        else:
            hi = mid
    for n in range(lo + 3, max(first - 1, lo - 6), -1):
        found = equilibrium(cost, demand, n)
        if found:
            return n, *found
    return None


def cheapest_split(cost, q):
    """Least overhead of q jobs over equal firms, and how many firms.

    Average cost is scanned on a coarse grid, then a finer one around its
    minimizer. One firm and the two counts nearest the minimizer are compared.
    """
    grid = [q * 2 ** (-i / 4) for i in range(int(4 * log(q, 2)) + 1)]
    average = lambda b: cost.overhead(b) / b  # noqa: E731
    small = min(grid, key=average)
    small = min((min(q, small * 2 ** (i / 200)) for i in range(-50, 51)), key=average)
    counts = {1, max(1, int(q / small)), int(q / small) + 1}
    return min((k * cost.overhead(q / k), k) for k in counts)


def local_exponent(cost, b):
    return log(cost.overhead(1.1 * b) / cost.overhead(b / 1.1)) / (2 * log(1.1))


def row(case):
    tech, beta, tau, eta, size = case
    cost, demand = Cost(tech, beta, tau), Demand(eta, size)
    out = dict.fromkeys(FIELDS, "")
    out.update(tech=tech, beta=beta, tau=tau, S=size,
               demand="exponential" if eta is None else f"eta={eta}")
    found = free_entry(cost, demand)
    if found is None:
        out["firms"] = 0  # no symmetric pure-strategy equilibrium breaks even
        return out
    n, b, own, gain = found
    q = n * b
    spent = n * cost.overhead(b)
    least, planner = cheapest_split(cost, q)
    p = local_exponent(cost, b)
    price = demand.price(q)
    elasticity = eta if eta else price
    values = dict(
        output_per_firm=b, price=price, share=1 / n,
        profit_over_overhead=own / cost.overhead(b),
        best_deviation_gain=max(0.0, gain) / cost.overhead(b),
        entrant_profit=best_output(cost, demand, q, b) / cost.overhead(b),
        waste_over_total=(spent - least) / (spent + tau * q),
        waste_over_minimum=(spent - least) / least,
        local_p=p,
        merger_overhead=cost.overhead(q),
        license_overhead=Cost(tech, 0.0, tau).overhead(q))
    if p < 0.95:
        # Smooth zero-profit count at this output: P/(eta n) = (1-p) E(b)/b.
        # It is meaningless where average overhead has stopped falling.
        values["zero_profit_firms"] = price * b / (elasticity * (1 - p) * cost.overhead(b))
    out.update(firms=n, planner_firms=planner)
    out.update({k: float(f"{v:.6g}") for k, v in values.items()})
    return out


def cases():
    groups = [("pure", beta, tau, eta)
              for beta in (0.0, 0.25, 1.0) for tau in (0.0, 0.05) for eta in (0.45, 1.2, None)]
    groups += [("mixed", beta, tau, eta)
               for beta in (0.0, 1.0) for tau in (0.0, 0.05) for eta in (0.45, 0.8, None)]
    return [(*g, s) for g in groups for s in SIZES]


def write(path, rows):
    with open(path, "w", newline="") as handle:
        out = csv.DictWriter(handle, FIELDS, lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as pool:
        write(HERE / "market.csv", pool.map(row, cases()))
