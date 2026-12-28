"""One owner versus two equal owners. All inputs and cost bounds are rational."""

import csv
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from pathlib import Path


@dataclass(frozen=True)
class Plan:
    sites: int
    strong: Fraction
    other: Fraction
    h: Fraction
    staff: Fraction
    lower: Fraction

    @property
    def build(self):
        return self.strong + self.other

    @property
    def hours(self):
        """Feasible upper bound at the reported task allocation."""
        return self.build + self.staff

    def remote(self, jobs, e):
        """Hours spent reviewing exceptions from other sites of this firm."""
        return self.staff * jobs * self.h * Fraction(e) * (1 - Fraction(1, self.sites))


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


def fixed(tech, jobs, e, tau, k, digits=24):
    """Bound minimum hours at k sites by bracketing s = 1 + 2 z_strong."""
    b, e, tau = map(Fraction, (jobs, e, tau))
    if tech not in ("pure", "mixed") or b <= 0 or not 0 <= e <= 1 or tau < 0:
        raise ValueError("invalid model inputs")
    if not isinstance(k, int) or k < 1:
        raise ValueError("site count must be a positive integer")
    r = e + (1 - e) / k
    base = k + tau * b
    scale = 10**digits
    pure = tech == "pure"

    # Clear denominators in D > 0 and s^3 D^2 >= 2 B (1 + r base).
    # At s = m/scale, H = tail/(2 m^2). Use integers in the inner loop.
    rb = r * b
    rhs = 2 * b * (1 + r * base)
    multiplier = 4 * scale**3 * rb.denominator**2 * rhs.numerator
    square = scale**2

    def bracket(c):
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

    if pure:
        c_lo, c_hi = cube_bounds(scale)
        # Larger c raises H at fixed s, moving the depth root to the right.
        left = bracket(c_lo)[0]
        right = bracket(c_hi)[1]
        y = max(Fraction(1), right * scale / c_hi)
        other = (y**2 - 1) / 2
        h = (1 / right**2 + 1 / y) / 2
        h_low = (1 / right**2 + min(1, c_lo / (scale * right))) / 2
        build_low = (left + max(1, left * scale / c_hi)**2 - 2) / 2
    else:
        left, right = bracket(None)
        other = (right - 1) / 2
        h_low = h = 1 / right**2
        build_low = left - 1

    def staff(rate):
        return (base + b * rate) / (1 - rb * rate)

    lower = build_low + staff(h_low)
    return Plan(k, (right - 1) / 2, other, h, staff(h), lower)


def solve(tech, jobs, e, tau):
    """Find the first rising adjacent pair in the profiled cost sequence."""
    @cache
    def plan(k, digits):
        return fixed(tech, jobs, e, tau, k, digits)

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


def compare(tech, q, e, tau):
    one = solve(tech, q, e, tau)
    half = solve(tech, Fraction(q) / 2, e, tau)
    if 2 * half.lower <= one.hours and one.lower <= 2 * half.hours:
        raise ArithmeticError(f"unresolved ownership comparison at {q}")
    change = 2 * half.hours - one.hours
    return one, half, change, 100 * change / one.hours


GRID = [m * 10**p for p in range(1, 4) for m in (10, 15, 20, 30, 50, 70)] + [100000]
BRACKETS = {"0.01": [2422, 2423], "0.05": [268, 269]}
RESULTS = Path(__file__).with_name("results.csv")


def rows():
    yield ("technology", "tau", "e", "Q", "sites_one", "sites_each",
           "build_one", "build_each", "remote_one", "remote_two",
           "hours_one", "hours_two", "change_hours", "change_pct")
    for tau in ("0.05", "0"):
        for e in ("0", "0.01", "0.05"):
            for tech in ("pure", "mixed"):
                volumes = GRID if tau == "0.05" else [1000, 2000, 5000]
                if tech == "pure" and tau == "0.05":
                    volumes = sorted(volumes + BRACKETS.get(e, []))
                for q in volumes:
                    one, half, delta, pct = compare(tech, q, e, tau)
                    values = (one.build, half.build, one.remote(q, e),
                              2 * half.remote(Fraction(q, 2), e),
                              one.hours, 2 * half.hours, delta, pct)
                    yield (tech, tau, e, q, one.sites, half.sites,
                           *(format(float(x), ".14g") for x in values))


if __name__ == "__main__":
    with RESULTS.open("w", newline="", encoding="utf-8") as out:
        csv.writer(out, lineterminator="\n").writerows(rows())
