"""Finite labor minima for a = 2 and one installation hour per team."""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache


def staff(q, t, tau):
    """Local hours at positive load q and depth t - 1."""
    if t < 1 or q <= 0 or t * t <= q:
        raise ValueError("require t >= 1 and 0 < q < t^2")
    return 1 + q * (tau * t * t + 2) / (t * t - q)


@dataclass(frozen=True)
class Plan:
    teams: int
    load: F
    depth: F
    local: F  # per team
    build: F  # total
    floor: F
    excess: F
    error: F  # upper bound on excess hours due to depth rounding

    @property
    def hours(self):
        return self.floor + self.excess


@dataclass(frozen=True)
class Market:
    output: F
    tau: F = 0
    rho: F = 0

    def __post_init__(self):
        for name in ("output", "tau", "rho"):
            object.__setattr__(self, name, F(getattr(self, name)))
        if self.output <= 0 or self.tau < 0 or not 0 <= self.rho <= 1:
            raise ValueError("require Q > 0, tau >= 0, 0 <= rho <= 1")

    def coefficients(self, k):
        # R(t) = k + d(t - 1) + b/(t^2 - q).
        q = self.output / k
        return q, 1 + self.rho * (k - 1), (self.tau * self.output + 2 * k) * q

    def at(self, k, bits=72):
        """Reoptimize depth for k equal teams. Round up to a dyadic grid."""
        if not isinstance(k, int) or k < 1:
            raise ValueError("require a positive integer count")
        q, d, b = self.coefficients(k)
        scale = 1 << bits
        # Test t = s/scale against the derivative root, clearing denominators.
        m, n = q.as_integer_ratio()
        target = 2 * b * n**2 * scale**3 / d
        offset = m * scale**2

        def above(s):
            gap = n * s * s - offset
            return gap > 0 and gap * gap * target.denominator >= s * target.numerator

        lo = hi = scale
        while not above(hi):
            lo, hi = hi, 2 * hi
        while hi - lo > 1:
            mid = (hi + lo) // 2
            if above(mid):
                hi = mid
            else:
                lo = mid
        t = F(hi, scale)
        build = d * (t - 1)
        excess = k + build + b / (t * t - q)
        # The decreasing term can only offset the extra development.
        return Plan(k, q, t - 1, staff(q, t, self.tau), build,
                    self.tau * self.output, excess, d * (hi - lo) / scale)

    def solve(self, *, even=False):
        """All optimal counts, restricting to even totals for an open 50/50 split."""
        if even and self.rho:
            raise ValueError("open split requires full inheritance")
        step = 2 if even else 1
        at = cache(self.at)

        def compare(i):
            k = step * i
            bits = 72
            while True:
                a, b = at(k, bits), at(k + step, bits)
                low = max(a.excess - a.error, b.excess - b.error)
                high = min(a.excess, b.excess)
                if low > high:
                    return 1 if a.excess > b.excess else -1
                if _tie(self, a.teams, self, b.teams, low, high):
                    return 0
                bits *= 2

        # Strict convexity after profiling in log count gives a single turn.
        lo = hi = 1
        while compare(hi) > 0:
            lo, hi = hi + 1, 2 * hi
        while lo < hi:
            mid = (lo + hi) // 2
            if compare(mid) > 0:
                lo = mid + 1
            else:
                hi = mid
        counts = (lo, lo + 1) if compare(lo) == 0 else (lo,)
        return tuple(at(step * i, 72) for i in counts)


def _value_polynomial(market, k):
    """Polynomial in minimum excess hours, coefficients in ascending order."""
    q, d, b = market.coefficients(k)
    if q < 1 and d * (1 - q)**2 >= 2 * b:
        return [-k - b / (1 - q), F(1)]
    # Discriminant in t of (u - d*t)(t^2 - q) - b with u = R + d - k.
    coeffs = [4*q, 4*b, -8*d**2*q**2, -36*d**2*q*b, 4*d**4*q**3 - 27*d**2*b**2]
    poly = []
    for c in coeffs:
        poly = [x + (d - k) * y for x, y in zip([c] + poly, poly + [0])]
    return poly


def _tie(left, k, right, j, low, high):
    """Detect an exact common minimum in overlapping rational cost bounds."""
    for market, count in ((left, k), (right, j)):
        q, d, _ = market.coefficients(count)
        u = low + d - count
        if u <= 0 or u**2 <= d**2 * q:
            return False  # refine until the whole interval is on the feasible branch

    a, b = _value_polynomial(left, k), _value_polynomial(right, j)
    while b:  # polynomial gcd over the rationals
        while len(a) >= len(b):
            ratio = a[-1] / b[-1]
            for i, c in enumerate(reversed(b), 1):
                a[-i] -= ratio * c
            while a and not a[-1]:
                a.pop()
        a, b = b, a
    # Each polynomial has just one root here and it is simple.
    def evaluate(x):
        return sum(c * x**i for i, c in enumerate(a))

    return evaluate(low) * evaluate(high) <= 0


def split(market, internal):
    """Optimal 50/50 plans as (copies, plan) pairs. Each copy pays its own build."""
    if market.rho:
        raise ValueError("split comparison requires full inheritance")
    if internal:
        half = Market(market.output / 2, market.tau)
        return tuple((2, plan) for plan in half.solve())
    return tuple((1, plan) for plan in market.solve(even=True))
