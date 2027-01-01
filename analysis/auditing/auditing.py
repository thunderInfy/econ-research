"""Minimum hours of a firm that reviews across sites itself or hires auditors.

Three ways to organize review share one formula. A fraction rho of the
cross-site checks stays with the operators of the receiving sites and the rest
goes to auditors at lam/2 hours per check, after a setup cost of K hours.

    distributed   rho = 1, K = 0        (the paper's F_beta)
    specialist    rho = 0
    hybrid        0 < rho < 1

We minimize overhead, total hours less delivery tau*B. Subtracting tau*B from a
computed total would lose digits at large B.
"""

from dataclasses import dataclass
from math import exp, expm1, inf, log, sqrt

CUBE = 4 ** (1 / 3)
GOLDEN = (sqrt(5) - 1) / 2
INTEGER_SEARCH = 200_000  # Above this site count we search real N, then round.


@dataclass(frozen=True)
class Pure:
    """One developer type, task exponents (2, 1/2). x = 1 + 2 z on the strong task."""
    a: float = 0.5
    c: float = 1 / sqrt(8)

    def point(self, x):
        """Development z, H(z), -1/H'(z), dz/dlog(x), dlog(-1/H')/dlog(x)."""
        root = max(1.0, x / CUBE)
        build = (x - 1) / 2 + (root * root - 1) / 2
        dz = x / 2 + (root * root if root > 1 else 0.0)
        return build, (1 / (x * x) + 1 / root) / 2, x**3 / 2, dz, 3.0

    def miss(self, z):
        """H(z) by its definition, independently of point()."""
        if z <= (CUBE - 1) / 2:
            return ((1 + 2 * z) ** -2 + 1) / 2
        # x + (x/CUBE)^2 = 2z + 2
        x = CUBE**2 * (sqrt(1 + 4 * (2 * z + 2) / CUBE**2) - 1) / 2
        return (x**-2 + CUBE / x) / 2


@dataclass(frozen=True)
class Equal:
    """Equal task exponents, H = (1+z)^-a. At a = 2 this is the mixed team."""
    a: float
    c: float = 1.0

    def point(self, x):
        return x - 1, x**-self.a, x ** (self.a + 1) / self.a, x, self.a + 1

    def miss(self, z):
        return (1 + z) ** -self.a


PURE, MIXED = Pure(), Equal(2.0)


@dataclass(frozen=True)
class Setting:
    tech: object
    beta: float
    tau: float = 0.05
    eps: float = 0.01
    K: float = 10.0
    lam: float = 1.0
    rho: float = 0.0


@dataclass(frozen=True)
class Plan:
    jobs: float
    sites: float
    build: float
    miss: float
    slack: float
    setup: float
    staff_overhead: float  # operating hours less delivery
    audit: float
    tau: float
    x: float

    @property
    def overhead(self):
        return self.setup + self.build + self.staff_overhead + self.audit

    @property
    def hours(self):
        return self.overhead + self.tau * self.jobs

    @property
    def site_hours(self):
        return (self.staff_overhead + self.tau * self.jobs) / self.sites


def fixed(s, jobs, n, *, rho, K, guess=1.0):
    """Least overhead at n sites.

    H is convex in z and hours are convex and increasing in B H(z), so the
    first-order condition has one root in log(x). We bracket it and take Newton
    steps, falling back to bisection. Hours are flat at the root, so an error
    of 1e-9 in log(x) moves them by about one part in 10^18.
    """
    kept = rho * s.eps
    others = expm1(s.beta * log(n))
    r = (1 + kept * others) / n
    audit = (1 - rho) * s.lam * s.eps * others
    delivery = s.tau * jobs
    top = 1 + r * (n + delivery)
    point = s.tech.point

    def condition(y):
        """log(-1/H') less log of the hours one unit of H costs, and its slope."""
        _, h, inverse, dz, power = point(exp(y))
        d = 1 - r * jobs * h
        if d <= 0:
            return None, 0.0
        need = top / (d * d) + audit
        return (log(inverse / (jobs * need)),
                power + 2 * top * r * jobs * dz / (inverse * d**3 * need))

    value, slope = condition(0.0)
    y = 0.0
    if value is None or value < 0:
        lo, hi, y = 0.0, inf, max(log(guess), 1e-3)
        while hi - lo > 1e-9:
            value, slope = condition(y)
            if value is not None and value >= 0:
                hi = y
            else:
                lo = y
            step = None if value is None else -value / slope
            if step is not None and abs(step) < 1e-9:
                break
            if step is not None and lo < y + step < hi:
                y += step
            else:
                y = (lo + hi) / 2 if hi < inf else y + 1
    x = exp(y)
    build, h = point(x)[:2]
    t = jobs * h
    d = 1 - r * t
    return Plan(jobs, n, build, h, d, K, (n + t + delivery * r * t) / d, audit * t, s.tau, x)


def solve(s, jobs, *, rho, K):
    """Minimize over integer sites.

    Write 1/D as a power series. Hours are then a sum of positive powers of
    N and x_1, x_2 plus constants, provided the coefficient of B H(z),
    2 - rho*eps - (1-rho)*lam*eps, is nonnegative. Such a sum is convex in
    logarithms, and so is its minimum over x_1, x_2. Hours therefore fall and
    then rise in N, and the first rise marks the minimum.
    """
    if jobs <= 0 or not 0 <= rho <= 1 or not 0 <= s.beta <= 1:
        raise ValueError("invalid inputs")
    if rho * s.eps + (1 - rho) * s.lam * s.eps > 2:
        raise ValueError("the site search is only justified for lam*eps <= 2")
    plans = {}
    x = 1.0

    def cost(n):
        nonlocal x
        if n not in plans:
            plans[n] = fixed(s, jobs, n, rho=rho, K=K, guess=x)
            x = plans[n].x
        return plans[n].overhead

    hi = 1
    while cost(hi) > cost(2 * hi):
        hi *= 2
    lo, hi = max(1, hi // 2), 2 * hi  # the minimum lies in [lo, hi]
    if hi <= INTEGER_SEARCH:
        while lo < hi:
            mid = (lo + hi) // 2
            if cost(mid) <= cost(mid + 1):
                hi = mid
            else:
                lo = mid + 1
        return plans[lo] if lo in plans else fixed(s, jobs, lo, rho=rho, K=K)
    y = golden(lambda y: cost(exp(y)), log(lo), log(hi))
    near = round(exp(y))
    return min((fixed(s, jobs, n, rho=rho, K=K) for n in (near - 1, near, near + 1)),
               key=lambda p: p.overhead)


def golden(f, lo, hi, steps=40):
    """Minimizer of a unimodal function."""
    a, b = hi - GOLDEN * (hi - lo), lo + GOLDEN * (hi - lo)
    fa, fb = f(a), f(b)
    for _ in range(steps):
        if fa <= fb:
            hi, b, fb = b, a, fa
            a = hi - GOLDEN * (hi - lo)
            fa = f(a)
        else:
            lo, a, fa = a, b, fb
            b = lo + GOLDEN * (hi - lo)
            fb = f(b)
    return a if fa <= fb else b


def distributed(s, jobs):
    return solve(s, jobs, rho=1.0, K=0.0)


def audited(s, jobs):
    """Specialist auditing at s.rho = 0, the hybrid otherwise."""
    return solve(s, jobs, rho=s.rho, K=s.K)


def best(s, jobs):
    """The cheaper plan, and whether it pays for auditors."""
    d, a = distributed(s, jobs), audited(s, jobs)
    return (a, True) if a.overhead < d.overhead else (d, False)


def partition(costs):
    """Least-cost split of len(costs)-1 units, where costs[b] is for b units.

    Returns the loads of one optimal partition, largest first.
    """
    total = [0.0]
    choice = [0]
    for q in range(1, len(costs)):
        options = list(map(float.__add__, costs[1:q + 1], reversed(total)))
        value = min(options)
        total.append(value)
        choice.append(options.index(value) + 1)
    loads, q = [], len(costs) - 1
    while q:
        loads.append(choice[q])
        q -= choice[q]
    return sorted(loads, reverse=True), total[-1]


# Exponents and leading constants claimed in the auditing extension.

def claimed_exponent(a, beta, tau):
    if tau == 0:
        return (1 + beta) / (1 + a * (1 + beta))
    return max(2 / (2 + a), (1 + 2 * beta) / ((1 + a) * (1 + beta)))


def distributed_exponent(a, beta, tau):
    """The paper's overhead exponent, for a > beta."""
    return (1 if tau == 0 else 2) / ((1 if tau == 0 else 2) + a - beta)


def _sum_min(k, s):
    """min over u > 0 of u + k u^-s."""
    u = (s * k) ** (1 / (1 + s))
    return u + k * u**-s


def claimed_constant(s):
    a, c, beta, kappa = s.tech.a, s.tech.c, s.beta, s.lam * s.eps
    if s.tau == 0:
        return _sum_min(kappa * c ** (1 + beta), a * (1 + beta))
    if a < 2 * beta:
        v = (s.tau / (beta * kappa)) ** (1 / (1 + beta))
        return _sum_min(c * (s.tau / v + kappa * v**beta), a)
    if a > 2 * beta:
        return _sum_min(2 * sqrt(s.tau * c), a / 2)

    def profile(y):
        v = exp(y)
        return v + _sum_min(c * (s.tau / v + kappa * v**beta), a)
    return profile(golden(profile, -30, 30, 100))


def critical_cost(s):
    """The claimed limit M_S of hours per job at a = beta/(1+beta)."""
    a, c, beta, kappa = s.tech.a, s.tech.c, s.beta, s.lam * s.eps
    if s.tau == 0:
        return _sum_min(kappa * c ** (1 + beta), a * (1 + beta))

    def given(yu):
        u = exp(yu)
        x = c * u**-a

        def inner(yw):  # v = x (1 + w)
            w = exp(yw)
            return s.tau * (1 + w) / w + kappa * x ** (1 + beta) * (1 + w) ** beta
        return u + inner(golden(inner, -30, 30, 100))
    return given(golden(given, -25, 15, 100))
