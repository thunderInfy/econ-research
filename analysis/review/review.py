"""Compare one owner with two equal owners using rational cost bounds."""

import csv
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path


@dataclass(frozen=True)
class Plan:
    sites: int
    strong: Fraction
    other: Fraction
    h: Fraction
    staff: Fraction
    lower: Fraction
    breadth: Fraction

    @property
    def build(self):
        return self.strong + self.other

    @property
    def hours(self):
        """Feasible upper bound at the reported task allocation."""
        return self.build + self.staff

    def remote(self, jobs, e):
        """Cross-site hours at the upper bound on teams per flagged case."""
        return self.staff * jobs * self.h * Fraction(e) * (self.breadth - 1) / self.sites


@cache
def cube_bounds(scale):
    """Adjacent scaled integers enclosing the cube root of four."""
    lo, hi = scale, 2 * scale
    target = 4 * scale**3
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid**3 < target:
            lo = mid
        else:
            hi = mid
    return lo, hi


def breadth_bounds(k, beta, scale):
    """Enclose k**beta on a rational grid, retaining exact roots."""
    power = Fraction(beta)
    if power == 0:
        return Fraction(1), Fraction(1)
    if power == 1:
        return Fraction(k), Fraction(k)
    if power == Fraction(1, 2):
        target = k * scale**2
        root = isqrt(target)
    elif power == Fraction(3, 4):
        target = k**3 * scale**4
        root = isqrt(isqrt(target))
    else:
        raise ValueError("supported review exponents are 0, 1/2, 3/4 and 1")
    exact = root**power.denominator == target
    return Fraction(root, scale), Fraction(root if exact else root + 1, scale)


def fixed(tech, jobs, e, tau, k, digits=24, beta=1, *, bound_breadth=breadth_bounds):
    """Bound minimum hours at k sites by bracketing s = 1 + 2 z_strong."""
    b, e, tau = map(Fraction, (jobs, e, tau))
    if tech not in ("pure", "mixed") or b <= 0 or not 0 <= e <= 1 or tau < 0:
        raise ValueError("invalid model inputs")
    if not isinstance(k, int) or k < 1:
        raise ValueError("site count must be a positive integer")
    base = k + tau * b
    scale = 10**digits
    pure = tech == "pure"
    low, high = bound_breadth(k, beta, scale)
    r_lo = (1 - e + e * low) / k
    r_hi = (1 - e + e * high) / k

    # Clear denominators in D > 0 and s^3 D^2 >= 2 B (1 + r base).
    # At s = m/scale, H = tail/(2 m^2). Use integers in the inner loop.
    square = scale**2

    def bracket(c, r):
        rb = r * b
        rhs = 2 * b * (1 + r * base)
        multiplier = 4 * scale**3 * rb.denominator**2 * rhs.numerator

        def enough(m):
            tail = square + min(m, c) * m if pure else 2 * square
            gap = 2 * m * m * rb.denominator - rb.numerator * tail
            return gap > 0 and gap * gap * rhs.denominator >= multiplier * m

        lo = hi = scale
        while not enough(hi):
            lo, hi = hi, 2 * hi
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if enough(mid):
                hi = mid
            else:
                lo = mid
        return Fraction(lo, scale), Fraction(hi, scale)

    # Raising either c or r moves the first feasible depth satisfying
    # the marginal condition weakly right. Staffing rises in both h and r.
    c_lo, c_hi = cube_bounds(scale) if pure else (None, None)
    left, right = bracket(c_lo, r_lo)
    if c_lo != c_hi or r_lo != r_hi:
        right = bracket(c_hi, r_hi)[1]
    if pure:
        y = max(Fraction(1), right * scale / c_hi)
        other = (y**2 - 1) / 2
        h = (1 / right**2 + 1 / y) / 2
        h_low = (1 / right**2 + min(1, c_lo / (scale * right))) / 2
        build_low = (left + max(1, left * scale / c_hi)**2 - 2) / 2
    else:
        other = (right - 1) / 2
        h_low = h = 1 / right**2
        build_low = left - 1

    def staff(rate, r):
        return (base + b * rate) / (1 - r * b * rate)

    lower = build_low + staff(h_low, r_lo)
    return Plan(k, (right - 1) / 2, other, h, staff(h, r_hi), lower, high)


def solve(tech, jobs, e, tau, beta=1):
    """Find the first rising adjacent pair in the profiled cost sequence."""
    @cache
    def plan(k, digits):
        return fixed(tech, jobs, e, tau, k, digits, beta)

    precision = 24

    def rising(k):
        nonlocal precision
        for digits in (24, 48, 96):
            precision = max(precision, digits)
            a, b = plan(k, digits), plan(k + 1, digits)
            if a.hours < b.lower:
                return True
            if b.hours < a.lower:
                return False
        raise ArithmeticError(f"unresolved site counts {k} and {k + 1}")

    lo, hi = 0, 1
    while not rising(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if rising(mid):
            hi = mid
        else:
            lo = mid
    return plan(hi, precision)


def compare(tech, q, e, tau, beta=1):
    one = solve(tech, q, e, tau, beta)
    half = solve(tech, Fraction(q) / 2, e, tau, beta)
    if 2 * half.lower <= one.hours and one.lower <= 2 * half.hours:
        raise ArithmeticError(f"unresolved ownership comparison at {q}")
    change = 2 * half.hours - one.hours
    return one, half, change, 100 * change / one.hours


GRID = [m * 10**p for p in range(1, 4) for m in (10, 15, 20, 30, 50, 70)] + [100000]
BREADTH_GRID = [round(5000 * 10**(i / 8)) for i in range(17)]
BRACKETS = {"0.01": [2422, 2423], "0.05": [268, 269]}
RESULTS = Path(__file__).with_name("results.csv")


def cases():
    for tau in ("0.05", "0"):
        for e, beta in (("0", "1"), ("0.01", "1"), ("0.05", "1"),
                        ("0.01", "1/2"), ("0.01", "3/4")):
            for tech in ("pure", "mixed"):
                if tau == "0":
                    volumes = [1000, 2000, 5000]
                    if e == "0.01":
                        volumes += [50000, 500000]
                else:
                    volumes = GRID if beta == "1" else []
                    if beta == "1" and tech == "pure":
                        volumes = volumes + BRACKETS.get(e, [])
                    if e == "0.01":
                        volumes = sorted(set(volumes).union(BREADTH_GRID))
                for q in volumes:
                    yield tech, tau, e, beta, q


def csv_number(value):
    """Print 14 significant digits without rounding through binary floats."""
    with localcontext() as ctx:
        ctx.prec = 50
        number = Decimal(value.numerator) / Decimal(value.denominator)
        ctx.prec = 14
        number = number.normalize()
        if -4 <= number.adjusted() < 14:
            return format(number, "f")
        mantissa, exponent = format(number, "e").split("e")
        return f"{mantissa}e{int(exponent):+03d}"


def rows():
    yield ("technology", "tau", "e", "Q", "sites_one", "sites_each",
           "build_one", "build_each", "remote_one", "remote_two",
           "hours_one", "hours_two", "change_hours", "change_pct", "beta")
    for tech, tau, e, beta, q in cases():
        one, half, delta, pct = compare(tech, q, e, tau, beta)
        values = (one.build, half.build, one.remote(q, e),
                  2 * half.remote(Fraction(q, 2), e),
                  one.hours, 2 * half.hours, delta, pct)
        yield (tech, tau, e, q, one.sites, half.sites,
               *(csv_number(x) for x in values), beta)


if __name__ == "__main__":
    with RESULTS.open("w", newline="", encoding="utf-8") as out:
        csv.writer(out, lineterminator="\n").writerows(rows())
