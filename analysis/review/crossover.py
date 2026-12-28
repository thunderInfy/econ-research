"""Find equal-split reversals with Decimal and certify endpoints with rationals."""

import argparse
import csv
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from math import ceil, floor, isqrt
from pathlib import Path

from review import csv_number, fixed


BETAS = ("0.75", "0.60", "0.55", "0.51", "0.501", "0.5001", "0.50001")
EPSILON, TAU = Decimal(".01"), Decimal(".05")
RESULTS = Path(__file__).with_name("crossovers.csv")
HEADER = ["beta", "Q_lo", "Q_hi", "sites_one", "sites_each", "scaled_lo",
          "scaled_hi", "delta_at_lo", "delta_at_hi"]
ADJACENT = RESULTS.with_name("adjacent.csv")
ADJACENT_GRID = [(beta, k) for beta in ("0.5001", "0.5000001") for k in range(1, 5)]
ADJACENT_DIGITS = 23
ADJACENT_HEADER = ["beta", "k", "Q_lo", "Q_hi", "sites_k", "sites_k_plus_1",
                   "scaled_lo", "scaled_hi", "delta_at_lo", "delta_at_hi"]


def firm(b, rates, j):
    """Search over integer sites at output b, reoptimizing both tasks."""
    def cost(n):
        r, minus_dr = rates(n)  # derivative with respect to log N
        base = n + TAU*b
        a = b*r/2
        g = (b*(1 + r*base)/2).sqrt()
        # Newton from above for v = sqrt(u), u = sqrt(1 + 2 z_weak).
        # v^4 - a v^2 - g v - a j/4 = 0
        v = 2*max(a.sqrt(), Decimal(10)**((g.adjusted() + 3)//3), Decimal(1))
        for _ in range(100):
            u = v*v
            step = (u*(u-a) - g*v - a*j/4)/(v*(4*u - 2*a) - g)
            v -= step
            if abs(step) <= Decimal("1e-55")*v:
                break
        else:
            raise ArithmeticError("depth search failed to converge")
        u = v*v
        t = b*(1 + j/(4*u))/(2*u)
        free = 1 - r*t
        if u <= 1 or free <= 0:
            raise ArithmeticError("expected a feasible interior solution")
        z = (j*u + u*u)/2 - 1
        bill = z + (base + t)/free
        slope = n*free - (base + t)*t*minus_dr
        return bill/b, slope

    # Bracket the minimum in log N, then compare the two integer bills.
    lo, hi = 1, 2
    while cost(hi)[1] < 0:
        lo, hi = hi, 2*hi
    while hi - lo > 1:
        mid = (lo + hi)//2
        if cost(mid)[1] < 0:
            lo = mid
        else:
            hi = mid
    return min((cost(n)[0], n) for n in (lo, hi))


def search(beta, k=1, digits=18):
    """Scan decades, then bisect on a grid of total outputs for k vs k+1."""
    with localcontext() as ctx:
        ctx.prec = 60
        j = Decimal(4)**(Decimal(1)/3)
        power = Decimal(beta)

        @cache
        def rates(n):
            reach = EPSILON * Decimal(n)**power
            return (1 - EPSILON + reach)/n, (1 - EPSILON + (1-power)*reach)/n

        def compare(q):
            before, sites_k = firm(q/k, rates, j)
            after, sites_next = firm(q/(k+1), rates, j)
            return after - before, sites_k, sites_next

        lo = Decimal(10)
        if compare(lo)[0] <= 0:
            raise ArithmeticError(f"expected positive starting sign at beta={beta}")
        while compare(10*lo)[0] > 0:
            lo *= 10
        unit = Decimal(1).scaleb(lo.adjusted() + 1 - digits)
        left, right = 10**(digits-1), 10**digits
        while right - left > 1:
            mid = (left + right)//2
            if compare(mid*unit)[0] > 0:
                left = mid
            else:
                right = mid
        lo, hi = left*unit, right*unit
        _, sites_k, sites_next = compare(lo)
        if compare(hi)[1:] != (sites_k, sites_next):
            raise ArithmeticError("site counts differ across endpoints, refine the grid")
        return beta, lo, hi, sites_k, sites_next


def breadth(n, beta, scale):
    """Enclose n**beta via dyadic exponents and outward integer square roots."""
    bits = scale.bit_length()
    scaled = beta * 2**bits

    def bound(exponent, up):
        value = scale
        # Read numerator bits from the least significant end. Each step
        # sends the accumulated exponent x to (x + bit)/2.
        for _ in range(bits):
            exponent, bit = divmod(exponent, 2)
            value = isqrt(value * scale * (n if bit else 1)) + up
        if exponent:
            raise ValueError("exponent outside the dyadic grid")
        return Fraction(value, scale)

    return bound(floor(scaled), 0), bound(ceil(scaled), 1)


def minimum(b, n, beta):
    """Prove the proposed integer wins and return bounds in hours per job."""
    def bounds(count):
        plan = fixed("pure", b, EPSILON, TAU, count, digits=64, beta=beta,
                     bound_breadth=breadth)
        low, high = plan.lower/b, plan.hours/b
        if plan.staff <= 0 or not 0 <= high - low < Fraction(1, 10**55):
            raise ArithmeticError(f"invalid cost enclosure at {b}, {count} sites")
        return low, high

    low, high = bounds(n)
    for neighbor in (n-1, n+1):
        if neighbor >= 1 and bounds(neighbor)[0] <= high:
            raise ArithmeticError(f"cannot certify {n} against {neighbor} at {b}")
    return low, high


def certified_row(beta, lo, hi, sites_k, sites_next, *, k=1, digits=18):
    """Verify both signs and the rounded differences before displaying them."""
    unit = Decimal(1).scaleb(lo.adjusted() + 1 - digits)
    if lo <= 0 or lo % unit or Fraction(hi) - Fraction(lo) != Fraction(unit):
        raise ValueError(f"invalid bracket at beta={beta}")
    factor = (Decimal(beta) - Decimal(".5"))**2
    row = [beta, lo, hi, sites_k, sites_next, factor*lo, factor*hi]
    for q, sign in ((lo, 1), (hi, -1)):
        # Divide only after conversion. Q/3 need not terminate in decimal.
        b = Fraction(q)
        before = minimum(b/k, sites_k, Fraction(beta))
        after = minimum(b/(k+1), sites_next, Fraction(beta))
        lower, upper = after[0] - before[1], after[1] - before[0]
        if min(sign*lower, sign*upper) <= 0:
            raise ArithmeticError(f"unresolved difference at beta={beta}, Q={q}")
        # Check the entire interval against the rounding cell in exact arithmetic.
        shown = csv_number(lower)
        center = Fraction(shown)
        radius = Fraction(10)**(Decimal(shown).adjusted() - 13) / 2
        if not center - radius < lower <= upper < center + radius:
            raise ArithmeticError(f"unresolved rounding at beta={beta}, Q={q}")
        row.append(shown)
    return list(map(str, row))


def adjacent_row(beta, lo, hi, sites_k, sites_next, k):
    row = certified_row(beta, lo, hi, sites_k, sites_next, k=k, digits=ADJACENT_DIGITS)
    row.insert(1, str(k))
    return row


def verify(adjacent=False):
    path = ADJACENT if adjacent else RESULTS
    with path.open(encoding="utf-8", newline="") as source:
        header, *rows = csv.reader(source)
    if adjacent:
        grid = [[beta, str(k)] for beta, k in ADJACENT_GRID]
        if header != ADJACENT_HEADER or [row[:2] for row in rows] != grid:
            raise ValueError("unexpected adjacent header or comparison grid")
    elif header != HEADER or [row[0] for row in rows] != list(BETAS):
        raise ValueError("unexpected crossover header or exponent grid")
    for row in rows:
        lo, hi, sites_k, sites_next, *_ = row[2:] if adjacent else row[1:]
        inputs = row[0], Decimal(lo), Decimal(hi), int(sites_k), int(sites_next)
        expected = adjacent_row(*inputs, int(row[1])) if adjacent else certified_row(*inputs)
        if row != expected:
            raise ValueError(f"stale crossover row at beta={row[0]}")
    return rows


def benchmark(k=1):
    """Evaluate the critical first-order condition as a numerical comparison."""
    with localcontext() as ctx:
        ctx.prec = 60
        j = Decimal(4)**(Decimal(1)/3)
        c = 1/Decimal(8).sqrt()
        lo, hi = Decimal(0), Decimal(2)/3
        for _ in range(200):
            s = (lo + hi)/2
            if (2 - 3*s)*EPSILON*c*(1-s).sqrt() > TAU*s*s:
                lo = s
            else:
                hi = s
        free = 1 - s
        x = EPSILON*c/(s*free.sqrt())
        y, a = x*free, 2*x
        processing_and_local = c/(x.sqrt()*free) + a*(1-EPSILON)/(EPSILON*y.sqrt())
        strong_task = (j*x + a/j**2)/(2*x).sqrt()
        r = processing_and_local + strong_task
        step = Decimal(k+1).sqrt() - Decimal(k).sqrt()
        return (step*r/(a*(Decimal(k+1)/k).ln()))**2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adjacent", action="store_true", help="use adjacent.csv")
    parser.add_argument("--search", action="store_true", help="regenerate the selected CSV")
    args = parser.parse_args()
    if args.search:
        if args.adjacent:
            path, header = ADJACENT, ADJACENT_HEADER
            data = [adjacent_row(*search(beta, k, ADJACENT_DIGITS), k)
                    for beta, k in ADJACENT_GRID]
        else:
            path, header = RESULTS, HEADER
            data = [certified_row(*search(beta)) for beta in BETAS]
        with path.open("w", encoding="utf-8", newline="") as out:
            csv.writer(out, lineterminator="\n").writerows([header, *data])
    checked = verify(args.adjacent)
    if args.adjacent:
        print(f"Certified {len(checked)} adjacent brackets.")
        for beta, k, _, _, _, _, left, right, *_ in checked:
            print(f"beta={beta}, k={k}, scaled output ({left}, {right}), "
                  f"s_{k} = {benchmark(int(k)):.11f}")
        return
    constant = benchmark()
    print(f"Certified {len(checked)} brackets. Critical benchmark C_* = {constant:.11f}")
    for row in checked:
        if row[0] in ("0.51", "0.50001"):
            for value in row[5:7]:
                print(f"At beta={row[0]}, scaled output {value}, "
                      f"C_* is {100*(constant/Decimal(value)-1):.2f}% higher.")


if __name__ == "__main__":
    main()
