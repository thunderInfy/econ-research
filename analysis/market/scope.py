"""Review scope as a choice: hours plus losses for notes/review-scope.md.

A pool of B jobs shares one library. Each of its 2*eps*x flagged exceptions,
x = B H(z), is read at k sites and leaves an undiscovered flaw with probability
s(k) = k^-alpha, which costs ell on each of the B jobs. Site counts are real
numbers here. With y = (1-eps+eps*k)*x the best count is y + sqrt(y^2+(tau*B+x)y),
unless the limit k <= N binds.
"""

from dataclasses import dataclass
from math import exp, log, sqrt

GOLDEN = (sqrt(5) - 1) / 2


def golden(f, lo, hi, steps=90):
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


@dataclass(frozen=True)
class Scope:
    alpha: float
    tau: float = 0.05
    eps: float = 0.1
    ell: float = 0.01

    def sites(self, B, x, k):
        y = (1 - self.eps + self.eps * k) * x
        return max(k, y + sqrt(y * y + (self.tau * B + x) * y))

    def staff_overhead(self, B, x, k):
        """Operating hours less delivery. Infinite if reviews do not fit."""
        n = self.sites(B, x, k)
        load = (1 - self.eps + self.eps * k) * x / n
        if load >= 1:
            return float("inf")
        return (n + x + self.tau * B * load) / (1 - load)

    def loss(self, B, x, k):
        return 2 * self.eps * self.ell * B * x * k**-self.alpha


@dataclass(frozen=True)
class Plan:
    z: float
    k: float
    sites: float
    hours: float  # less delivery
    loss: float

    @property
    def total(self):
        return self.hours + self.loss


def plan(s, B, z, k, miss):
    x = B * miss(z)
    return Plan(z, k, s.sites(B, x, k), z + s.staff_overhead(B, x, k), s.loss(B, x, k))


def power(a):
    return lambda z: (1 + z) ** -a


def best(s, B, a, *, local=False, borne=1.0):
    """Least hours plus the borne share of losses, for H = (1+z)^-a.

    The objective is convex in (log(1+z), log k), so nested searches find it.
    local=True forces k = 1, as when one-team licensees cannot buy review.
    """
    miss, top = power(a), log(B) * 2 + 5

    def cost(u, v):
        p = plan(s, B, exp(u) - 1, exp(v), miss)
        return p.hours + borne * p.loss

    def scope(u):
        return 0.0 if local else golden(lambda v: cost(u, v), 0, top)

    u = golden(lambda u: cost(u, scope(u)), 0, top)
    return plan(s, B, exp(u) - 1, exp(scope(u)), miss)


def exponents(a, alpha, tau):
    """Claimed growth in B of cost above delivery and of scope, for a > 1/(1+alpha)."""
    b = 1 / (1 + alpha)
    if tau > 0:
        p = 2 / (2 + a - b)
        return p, b * p
    if a <= 1 + alpha:
        return (1 + b) / (1 + a), b
    p = 2 / (1 + a + alpha)
    return p, p


def menu(s, B, options, *, local, borne):
    """Best plan when development offers only the listed (hours, miss rate) pairs."""
    def value(p):
        return p.hours + borne * p.loss

    plans = []
    for z, h in options:
        v = 0.0 if local else golden(
            lambda v: value(plan(s, B, z, exp(v), lambda _: h)), 0, log(B) + 5)
        plans.append(plan(s, B, z, exp(v), lambda _: h))
    return min(plans, key=value)


def report():
    print("growth between B = 1e12 and 1e16: cost above delivery, scope (claimed)")
    for a, alpha, tau in ((2, 1, .05), (1, 1, .05), (1, 3, .05), (2, 2, 0), (1, 1, 0), (4, 1, 0)):
        s = Scope(alpha, tau)
        one, two = best(s, 1e12, a), best(s, 1e16, a)
        step = log(1e4)
        print(a, alpha, tau, *(f"{v:.3f}" for v in (
            log(two.total / one.total) / step, log(two.k / one.k) / step,
            log(two.k / one.k) / log(two.sites / one.sites))),
            *(f"({v:.3f})" for v in exponents(a, alpha, tau)))
    print("a = 2, alpha = 1, tau = 0.05: owner / one-team licensees without a review contract")
    for B in (1e2, 1e3, 1e4, 1e5, 1e6):
        for name, local in (("owner", False), ("licence", True)):
            p = best(Scope(1), B, 2, local=local)
            print(f"{B:.0e} {name:8} z={p.z:.1f} k={p.k:.2f} N={p.sites:.1f} "
                  f"hours={p.hours:.1f} loss={p.loss:.1f} total={p.total:.1f}")
    print("menu example, a quarter of losses borne by producers")
    for name, local in (("owner", False), ("licence", True)):
        p = menu(EXAMPLE, 1000, MENU, local=local, borne=0.25)
        print(f"{name:8} z={p.z:.0f} k={p.k:.2f} hours={p.hours:.1f} loss={p.loss:.1f} "
              f"total={p.total:.1f}")


EXAMPLE = Scope(1, tau=0.05, eps=0.1, ell=0.1)
MENU = ((10, 0.01), (120, 0.0001))  # a basic library and one with almost no misses


if __name__ == "__main__":
    report()
