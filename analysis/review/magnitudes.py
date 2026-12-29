"""Compare four equal allocations at each of two fixed invoice volumes.

The Econ Office. Model calculations from Section 7.4 and Appendix H.6 of
Specialization, Coordination, and the Size of AI Firms. Pure teams share internally without
imitation and rotate outside reviews uniformly. Positive changes mean
more hours than three equal firms, negative changes mean savings.
These finite comparisons do not identify the best partition or a cutoff.
"""

import argparse
import csv
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

import crossover


MARKETS = (("0.51", 8_000_000_000), ("0.5001", 80_000_000_000_000))
RESULTS = Path(__file__).with_name("magnitudes.csv")
HEADER = ["beta", "epsilon", "tau", "Q", "scaled_Q", "k", "sites_per_firm",
          "hours_per_job", "excess_hours_per_million_invoices_vs_3",
          "change_pct_of_full_3_firm_bill", "change_total_hours_vs_3"]


def rounded(lo, hi, places, *, signed=False):
    """Require one rounding cell for the entire rational interval."""
    if lo == hi == 0:
        return "0"
    scale = 10**places
    units = round(lo * scale)
    center, radius = Fraction(units, scale), Fraction(1, 2*scale)
    if not units or not center - radius < lo <= hi < center + radius:
        raise ArithmeticError("unresolved sign or rounding")
    whole, part = divmod(abs(units), scale)
    sign = "-" if units < 0 else ("+" if signed else "")
    return f"{sign}{whole}.{part:0{places}d}"


def changes(cost, baseline, q):
    """Compare full bills Q f(Q/k) and Q f(Q/3) before rounding."""
    lo, hi = cost
    base_lo, base_hi = baseline
    if not (0 < lo <= hi and 0 < base_lo <= base_hi):
        raise ValueError("invalid unit cost bounds")
    lower, upper = lo - base_hi, hi - base_lo
    if lower <= 0 <= upper:
        raise ArithmeticError("unresolved difference from three firms")
    # Bound the ratio of positive costs first, even when the change is negative.
    return [rounded(1_000_000*lower, 1_000_000*upper, 6, signed=True),
            rounded(100*(lo/base_hi - 1), 100*(hi/base_lo - 1), 9, signed=True),
            rounded(q*lower, q*upper, 2, signed=True)]


def market(beta, q):
    if (beta, q) not in MARKETS or not isinstance(q, int):
        raise ValueError("unexpected invoice market")
    power = Decimal(beta)
    scaled = (Fraction(power) - Fraction(1, 2))**2 * q
    if scaled != 800_000:
        raise ValueError("unexpected scaled output")

    def rates(n):
        reach = crossover.EPSILON * Decimal(n)**power
        local = 1 - crossover.EPSILON
        return (local + reach)/n, (local + (1-power)*reach)/n

    with localcontext() as ctx:
        ctx.prec = 60
        j = Decimal(4)**(Decimal(1)/3)
        sites = {k: crossover.firm(Decimal(q)/k, rates, j)[1] for k in range(1, 5)}

    # Decimal search only proposes counts. Reoptimize at each count and both
    # neighbors with exact firm output, including the nonterminating thirds.
    costs = {k: crossover.minimum(Fraction(q, k), n, Fraction(power))
             for k, n in sites.items()}
    rows = []
    for k, n in sites.items():
        # The reference bill cancels identically, even with nonzero bound width.
        delta = ["0"] * 3 if k == 3 else changes(costs[k], costs[3], q)
        row = [beta, crossover.EPSILON, crossover.TAU, q, scaled, k, n,
               rounded(*costs[k], 12), *delta]
        rows.append(list(map(str, row)))
    return rows


def verify(*, write=False):
    rows = [row for beta, q in MARKETS for row in market(beta, q)]
    if write:
        with RESULTS.open("w", encoding="utf-8", newline="") as out:
            csv.writer(out, lineterminator="\n").writerows([HEADER, *rows])
    with RESULTS.open(encoding="utf-8", newline="") as source:
        saved = list(csv.reader(source))
    if saved != [HEADER, *rows]:
        raise ValueError("stale magnitudes.csv")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate magnitudes.csv")
    checked = verify(write=parser.parse_args().write)
    print(f"Certified {len(checked)} equal allocations.")
