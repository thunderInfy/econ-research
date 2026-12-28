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


def firm(b, rates, k):
    """Search over integer sites at output b, reoptimizing both tasks."""
    def cost(n):
        r, minus_dr = rates(n)  # derivative with respect to log N
        base = n + TAU*b
        a = b*r/2
        g = (b*(1 + r*base)/2).sqrt()
        # Newton from above for v = sqrt(u), u = sqrt(1 + 2 z_weak).
        # v^4 - a v^2 - g v - a k/4 = 0
        v = 2*max(a.sqrt(), Decimal(10)**((g.adjusted() + 3)//3), Decimal(1))
        for _ in range(100):
            u = v*v
            step = (u*(u-a) - g*v - a*k/4)/(v*(4*u - 2*a) - g)
            v -= step
            if abs(step) <= Decimal("1e-55")*v:
                break
        else:
            raise ArithmeticError("depth search failed to converge")
        u = v*v
        t = b*(1 + k/(4*u))/(2*u)
        free = 1 - r*t
        if u <= 1 or free <= 0:
            raise ArithmeticError("expected a feasible interior solution")
        z = (k*u + u*u)/2 - 1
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


def search(beta):
    """Scan decades, then bisect on an 18-significant-digit output grid."""
    with localcontext() as ctx:
        ctx.prec = 60
        k = Decimal(4)**(Decimal(1)/3)
        power = Decimal(beta)

        @cache
        def rates(n):
            reach = EPSILON * Decimal(n)**power
            return (1 - EPSILON + reach)/n, (1 - EPSILON + (1-power)*reach)/n

        def compare(q):
            full, one = firm(q, rates, k)
            half, each = firm(q/2, rates, k)
            return half - full, one, each

        lo = Decimal(10)
        if compare(lo)[0] <= 0:
            raise ArithmeticError(f"expected positive starting sign at beta={beta}")
        while compare(10*lo)[0] > 0:
            lo *= 10
        unit = Decimal(1).scaleb(lo.adjusted() - 17)
        left, right = 10**17, 10**18
        while right - left > 1:
            mid = (left + right)//2
            if compare(mid*unit)[0] > 0:
                left = mid
            else:
                right = mid
        lo, hi = left*unit, right*unit
        _, one, each = compare(lo)
        return beta, lo, hi, one, each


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


def certified_row(beta, lo, hi, one, each):
    """Verify both signs and the rounded differences before displaying them."""
    unit = Decimal(1).scaleb(lo.adjusted() - 17)
    if lo <= 0 or lo % unit or Fraction(hi) - Fraction(lo) != Fraction(unit):
        raise ValueError(f"invalid bracket at beta={beta}")
    factor = (Decimal(beta) - Decimal(".5"))**2
    row = [beta, lo, hi, one, each, factor*lo, factor*hi]
    for q, sign in ((lo, 1), (hi, -1)):
        b = Fraction(q)
        full = minimum(b, one, Fraction(beta))
        half = minimum(b/2, each, Fraction(beta))
        lower, upper = half[0] - full[1], half[1] - full[0]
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


def verify():
    with RESULTS.open(encoding="utf-8", newline="") as source:
        header, *rows = csv.reader(source)
    if header != HEADER or [row[0] for row in rows] != list(BETAS):
        raise ValueError("unexpected crossover header or exponent grid")
    for row in rows:
        beta, lo, hi, one, each = row[:5]
        if row != certified_row(beta, Decimal(lo), Decimal(hi), int(one), int(each)):
            raise ValueError(f"stale crossover row at beta={beta}")
    return rows


def benchmark():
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
        return ((Decimal(2).sqrt() - 1)*r/(a*Decimal(2).ln()))**2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", action="store_true", help="regenerate crossovers.csv")
    if parser.parse_args().search:
        data = [certified_row(*search(beta)) for beta in BETAS]
        with RESULTS.open("w", encoding="utf-8", newline="") as out:
            csv.writer(out, lineterminator="\n").writerows([HEADER, *data])
    checked = verify()
    constant = benchmark()
    print(f"Certified {len(checked)} brackets. Critical benchmark C_* = {constant:.11f}")
    for row in checked:
        if row[0] in ("0.51", "0.50001"):
            for value in row[5:7]:
                print(f"At beta={row[0]}, scaled output {value}, "
                      f"C_* is {100*(constant/Decimal(value)-1):.2f}% higher.")
