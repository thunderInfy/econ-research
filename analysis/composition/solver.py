"""Minimum hours for q jobs at one site. Only local staff review exceptions."""

from dataclasses import dataclass
from math import exp, expm1, log, sqrt


@dataclass(frozen=True)
class Plan:
    q: float
    tau: float
    method: str
    z1: float
    z2: float
    H: float
    slack: float  # 1 - qH

    @property
    def n(self):
        return 1 + self.q * (self.tau + 2 * self.H) / self.slack

    @property
    def m(self):
        return self.n + self.z1 + self.z2

    @property
    def elasticity(self):
        """d log q / d log m along this branch, by the envelope theorem."""
        marginal = (self.tau + 2 * self.H) / self.slack**2
        return self.m / (self.q * marginal)


def root(f, low, high):
    """Bisect an increasing sign change, doubling the upper bound as needed."""
    while f(high) < 0:
        low, high = high, 2 * high
    for _ in range(60):
        mid = (low + high) / 2
        if mid == low or mid == high:
            break
        if f(mid) < 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def library(p, a, c):
    """Hours and uncovered share minimizing z + (p/2)(1 + 2z/c)^(-a)."""
    x = max(0.0, log(p * a / c) / (1 + a))
    return c * expm1(x) / 2, exp(-a * x)


def branch(q, tau, method, k=1):
    """Global minimum with task 2's development method fixed."""
    if q <= 0 or tau < 0 or k < 1:
        raise ValueError("Require positive output, nonnegative tau and K >= 1")
    a, c = {"mixed": (2, 1), "native": (0.5, 1), "imitate": (2, k)}[method]
    base = q * (2 + tau * q)

    def residual(p):
        h1 = library(p, 2, 1)[1]
        h2 = library(p, a, c)[1]
        return q * (h1 + h2) / 2 + sqrt(base / p) - 1

    p = root(lambda price: -residual(price), base, 2 * base)
    z1, h1 = library(p, 2, 1)
    z2, h2 = library(p, a, c)
    # Subtraction in 1 - qH loses precision near the feasibility boundary.
    return Plan(q, tau, method, z1, z2, (h1 + h2) / 2, sqrt(base / p))


def pure(q, tau, k=None):
    native = branch(q, tau, "native")
    if k is None:
        return native
    return min(native, branch(q, tau, "imitate", k), key=lambda plan: plan.m)


def switch(tau, k):
    """First departure from native cost. Both methods tie at this output."""
    if k < 1:
        raise ValueError("Require K >= 1")
    # Start at the common shadow price where task 2 shares cross (K > 4)
    # or where imitation first becomes active (K <= 4).
    p = k**2 / 8 if k > 4 else k / 2
    H = (library(p, 2, 1)[1] + library(p, 2, k)[1]) / 2
    q = 1 / (H + 1 / p + sqrt(1 / p**2 + (2 * H + tau) / p))
    if k <= 4:
        return q

    def difference(output):
        return branch(output, tau, "native").m - branch(output, tau, "imitate", k).m

    return root(difference, q, 2 * q)
