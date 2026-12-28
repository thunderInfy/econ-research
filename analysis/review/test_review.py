"""Numerical checks independent of the log-convexity reduction where possible."""

import csv
import math
import unittest
from fractions import Fraction

from review import BRACKETS, RESULTS, compare, fixed, rows, solve


def direct(tech, b, e, tau, k):
    """Nested ternary searches in the two task hours at fixed k."""
    exponent = 0.5 if tech == "pure" else 2

    def cost(x, y):
        h = ((1 + 2*x)**-2 + (1 + 2*y)**-exponent) / 2
        q = b / k
        free = 1 - q*h - e*(k - 1)*q*h
        if free <= 0:
            return math.inf
        return x + y + k*(1 + tau*q + q*h) / free

    trial = 1
    while not math.isfinite(cost(trial, trial)):
        trial *= 2
    limit = cost(trial, trial)  # Neither task can cost more at the minimum.

    def minimize(f):
        lo, hi = 0, limit
        for _ in range(85):
            left, right = (2*lo + hi)/3, (lo + 2*hi)/3
            if f(left) < f(right):
                hi = right
            else:  # Includes two infeasible points to the left of the pole.
                lo = left
        return min(f(0), f(hi))

    return minimize(lambda x: minimize(lambda y: cost(x, y)))


class ReviewTest(unittest.TestCase):
    def test_direct_all_counts(self):
        for tech in ("pure", "mixed"):
            for b, e, tau in [(0.25, 0.01, 0), (12, 0.05, 0.05), (5, 1, 0)]:
                best = solve(tech, str(b), str(e), str(tau))
                # Installation alone rules out all omitted counts.
                values = [direct(tech, b, e, tau, k)
                          for k in range(1, math.floor(best.hours) + 1)]
                self.assertEqual(best.sites, values.index(min(values)) + 1)
                self.assertAlmostEqual(float(best.hours), min(values), places=10)

    def test_fixed_counts(self):
        for tech in ("pure", "mixed"):
            for k in (1, 7, 93, 180):
                p = fixed(tech, 1000, ".01", ".05", k)
                self.assertTrue(math.isclose(float(p.hours),
                                             direct(tech, 1000, .01, .05, k),
                                             rel_tol=1e-11))
                self.assertGreater(1 - (.01 + .99/k)*1000*float(p.h), 0)
                a = 0.5 if tech == "pure" else 2
                marginal = a * (1 + 2*float(p.other))**(-1-a)
                self.assertTrue(math.isclose(marginal, 2/(1+2*float(p.strong))**3,
                                             rel_tol=1e-13))

    def test_corners(self):
        for tech in ("pure", "mixed"):
            self.assertEqual(solve(tech, ".1", ".01", ".05").build, 0)
            self.assertEqual(solve(tech, 1000, 1, 0).sites, 1)
            self.assertEqual(fixed(tech, 100, 0, ".05", 1),
                             fixed(tech, 100, 1, ".05", 1))
        corner = fixed("pure", ".25", 0, 0, 1)
        self.assertGreater(corner.strong, 0)
        self.assertEqual(corner.other, 0)
        self.assertGreater(2/(1 + 2*corner.strong)**3, Fraction(1, 2))

    def test_close_counts(self):
        # Opposite sides of the mixed one/two site switch, indistinguishable
        # at double precision. Initial bounds overlap in both cases.
        for offset in (0, 1):
            b = Fraction(2781781832885281299780178688615 + offset, 10**29)
            a, c = (fixed("mixed", b, 0, 0, k) for k in (1, 2))
            self.assertLess(a.lower, c.hours)
            self.assertLess(c.lower, a.hours)
            self.assertEqual(solve("mixed", b, 0, 0).sites, 1 + offset)

    def test_benchmarks(self):
        for tech, k, hours in [("pure", 102, 402.750548), ("mixed", 10, 97.121212)]:
            p = solve(tech, 1000, 0, ".05")
            self.assertEqual(p.sites, k)
            self.assertAlmostEqual(float(p.hours), hours, places=6)
        p, half, delta, pct = compare("mixed", 2000, 0, ".05")
        self.assertEqual((p.sites, half.sites), (14, 10))
        self.assertAlmostEqual(float(delta), 29.39, places=2)
        self.assertAlmostEqual(float(pct), 17.82, places=2)
        # Positive review example from the partial review note.
        p = solve("mixed", 10**6, ".01", 0)
        self.assertEqual(p.sites, 38)
        self.assertAlmostEqual(float(p.hours), 371.25, places=2)

    def test_reversals(self):
        for e, (lo, hi) in BRACKETS.items():
            self.assertEqual(hi, lo + 1)
            for q, sign in [(lo, 1), (hi, -1)]:
                one, half, delta, pct = compare("pure", q, e, ".05")
                self.assertGreater(sign*delta, 0)
                self.assertEqual(delta, 2*half.hours - one.hours)
                self.assertEqual(pct, 100*delta / one.hours)
                self.assertGreater(compare("mixed", q, e, ".05")[2], 0)

    def test_grid(self):
        with RESULTS.open(encoding="utf-8") as f:
            data = list(csv.reader(f))
        self.assertEqual(data, [list(map(str, row)) for row in rows()])
        for tech, tau, e, q, k, j, *_ in data[1:]:
            for b, count in ((Fraction(q), int(k)), (Fraction(q)/2, int(j))):
                p = fixed(tech, b, e, tau, count)
                self.assertLessEqual(p.lower, p.hours)
                self.assertLess(p.hours - p.lower, Fraction(1, 10**16))
                for neighbor in (count - 1, count + 1):
                    if neighbor > 0:
                        gap = fixed(tech, b, e, tau, neighbor).lower - p.hours
                        self.assertGreater(gap, Fraction(".00011"))
                # Reconstruct each site's paid operating time.
                q_site = b/count
                n = p.staff/count
                misses = q_site*p.h
                self.assertEqual(n, 1 + Fraction(tau)*q_site + misses + n*misses
                                 + p.remote(b, e)/count)
                self.assertEqual(p.hours, p.build + count*n)


if __name__ == "__main__":
    unittest.main()
