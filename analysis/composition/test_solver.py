import unittest
from math import isclose

from solver import branch, pure, switch


def minimum(f, upper):
    """Direct convex search, including the right endpoint (zero investment)."""
    low, high = 0, upper
    for _ in range(76):
        step = (high - low) / 3
        if f(low + step) < f(high - step):
            high -= step
        else:
            low += step
    return (low + high) / 2


def direct(q, tau, a, c):
    """Independent primal check in the two uncovered shares."""
    def hours(h1, h2):
        load = q * (h1 + h2) / 2
        if load >= 1:
            return float("inf")
        return ((1 + q * tau + load) / (1 - load)
                + (h1**-0.5 - 1) / 2 + c * (h2**(-1/a) - 1) / 2)

    def conditional(h1):
        return minimum(lambda h2: hours(h1, h2), min(1, 2/q - h1))

    x = minimum(lambda h1: hours(h1, conditional(h1)), min(1, 2/q))
    y = conditional(x)
    return hours(x, y), x, y


class SolverTests(unittest.TestCase):
    def test_direct_minima(self):
        for tau in (0, 0.05):
            for q in (0.1, 0.4, 1, 3, 30, 1000):
                for method, a, c in (("mixed", 2, 1), ("native", 0.5, 1),
                                     ("imitate", 2, 5), ("imitate", 2, 100)):
                    with self.subTest(q=q, tau=tau, method=method, c=c):
                        plan = branch(q, tau, method, c)
                        m, x, y = direct(q, tau, a, c)
                        self.assertTrue(isclose(plan.m, m, rel_tol=1e-10))
                        self.assertTrue(isclose((1+2*plan.z1)**-2, x, rel_tol=1e-5))
                        self.assertTrue(isclose((1+2*plan.z2/c)**-a, y, rel_tol=1e-5))
                        self.assertLess(q * plan.H, 1)
                        self.assertAlmostEqual(plan.n, 1 + q*tau + q*plan.H*(1+plan.n))

    def test_mixed(self):
        plan = branch(1000, 0.05, "mixed")
        self.assertAlmostEqual(plan.m, 129.95922723, places=8)
        self.assertEqual(plan.z1, plan.z2)
        self.assertTrue(isclose(plan.H, (1 + plan.z1 + plan.z2)**-2))
        self.assertEqual(pure(1000, 0.05, 1).m, plan.m)
        self.assertEqual(pure(0.1, 0).m, 1 + 0.2/0.9)

    def test_switches(self):
        for tau in (0, 0.05):
            for k in (1, 4, 5, 10, 100):
                q = switch(tau, k)
                left, right = branch(q, tau, "native"), branch(q, tau, "imitate", k)
                self.assertTrue(isclose(left.m, right.m, rel_tol=1e-12))
                if k > 4:
                    self.assertLess(left.elasticity, right.elasticity)
                    self.assertLess(left.z2, right.z2)
                self.assertEqual(pure(q * 0.999, tau, k).method, "native")
                self.assertEqual(pure(q * 1.001, tau, k).method, "imitate")

    def test_elasticity(self):
        for tau in (0, 0.05):
            for q in (0.1, 1, 50, 1e4):
                for k in (None, 1, 100):
                    plan = pure(q, tau, k)
                    step = q * 1e-5
                    delta = pure(q + step, tau, k).m - pure(q - step, tau, k).m
                    estimate = 2 * step * plan.m / (q * delta)
                    self.assertTrue(isclose(plan.elasticity, estimate, rel_tol=1e-8))

    def test_large_output(self):
        q = 1e10
        for tau in (0, 0.05):
            native = pure(q, tau)
            self.assertTrue(isclose(native.m, q*q/8, rel_tol=1e-4))
            self.assertTrue(isclose(native.elasticity, 0.5, rel_tol=1e-4))
        self.assertTrue(isclose(pure(q, 0, 10).m / q**0.5,
                                ((1 + 10**(2/3))/2)**1.5, rel_tol=0.01))
        self.assertTrue(isclose(pure(q, 0.05, 10).m / q, 0.05, rel_tol=0.02))


if __name__ == "__main__":
    unittest.main()
