"""Independent finite checks. Run from the repository root with unittest discover."""

import math
import unittest
from fractions import Fraction as F
from itertools import product

from experiment import FLOORS, REPEAT, results, rows
from solver import Market, _tie, split, staff


def direct(groups, rho):
    """Return total hours from (number of teams, jobs each, depth, tau) tuples."""
    build = (1 - rho) * max(z for _, _, z, _ in groups)
    total = build
    for count, q, z, tau in groups:
        w = q / (1 + z)**2
        if w >= 1:
            return math.inf
        total += count * (rho * z + (1 + tau * q + w) / (1 - w))
    return total


def brute(q, tau, rho, halves=False):
    """Exhaust every count below a trial bill. Use a derivative-free depth search."""
    def cost(counts, z):
        return direct([(k, q / (len(counts) * k), z, tau) for k in counts], rho)

    start = (1, 1) if halves else (1,)
    bound = cost(start, math.sqrt(q))
    best = bound
    for k in range(len(start), math.floor(bound) + 1):
        # Include odd totals and every imbalance for two equal-output owners.
        for counts in ([(i, k - i) for i in range(1, k)] if halves else [(k,)]):
            lo = max(0, math.sqrt(q / (len(counts) * min(counts))) - 1)
            hi = bound  # development alone costs at least z
            for _ in range(90):
                x, y = (2*lo + hi) / 3, (lo + 2*hi) / 3
                if cost(counts, x) < cost(counts, y):
                    hi = y
                else:
                    lo = x
            best = min(best, cost(counts, hi))
    return best


class FiniteTests(unittest.TestCase):
    def test_exhaustive(self):
        for q, tau in product((0.05, 1, 12, 100), (0, 0.05)):
            for rho in REPEAT:
                p, = Market(q, tau, rho).solve()
                self.assertAlmostEqual(float(p.hours), brute(q, tau, float(rho)), places=9)
            (_, p), = split(Market(q, tau), False)
            self.assertAlmostEqual(float(p.hours), brute(q, tau, 0, True), places=9)

    def test_unequal_depth_and_load_grid(self):
        for rho, tau in product(REPEAT, FLOORS):
            best = Market(100, tau, rho).solve()[0].hours
            for q, z, w in product((1, 10, 33, 49, 50), range(0, 17, 2), range(8, 17)):
                cost = direct([(1, q, z, tau), (1, 100 - q, w, tau)], float(rho))
                self.assertGreaterEqual(cost + 1e-10, float(best))

    def test_examples(self):
        for q, one, two in [(100, 15.89, 17.97), (10**6, 1062.75, 1029.35)]:
            m = Market(q, 0, F(1, 3))
            for k, expected in enumerate((one, two), 1):
                self.assertAlmostEqual(float(m.at(k).hours), expected, places=2)
            self.assertEqual(m.solve()[0].teams, 1 if one < two else 2)
        for tau, k, added in [(0, 6, 24.20244), (F(1, 20), 14, 29.38565)]:
            m = Market(2000, tau)
            p, = m.solve()
            self.assertEqual(p.teams, k)
            self.assertEqual(split(m, False), ((1, p),))
            self.assertAlmostEqual(float(2 * split(m, True)[0][1].hours - p.hours),
                                   added, places=5)

    def test_pole_and_corners(self):
        for q in (4, 5):
            with self.assertRaises(ValueError):
                staff(q, 2, 0)
        self.assertGreater(staff(F(4) - F(1, 10**20), 2, 0), 10**20)
        self.assertEqual(Market(F(1, 10)).solve()[0].depth, 0)
        self.assertGreater(Market(1).solve()[0].depth, 0)
        for args in [(0,), (1, -1), (1, 0, 2)]:
            with self.assertRaises(ValueError):
                Market(*args)
        with self.assertRaises(ValueError):
            Market(5).at(0)

    def test_exact_tie_and_near_miss(self):
        # Different objectives with the same stationary minimum R = 11/2.
        a = Market(4, F(5, 8))
        b = Market(F(39, 8), F(4, 117))
        for m, k in ((a, 1), (b, 2)):
            self.assertEqual(m.at(k).excess, F(11, 2))
        interval = (F(549, 100), F(551, 100))
        self.assertTrue(_tie(a, 1, b, 2, *interval))
        self.assertFalse(_tie(a, 1, Market(b.output, b.tau + F(1, 10**30)), 2, *interval))

    def test_conservation(self):
        for r in rows():
            k, q, n, z = (r[key] for key in ("teams", "jobs_per_team", "staff_per_team", "depth"))
            w = q / (1 + z)**2
            self.assertLess(w, 1)
            self.assertEqual(q * k, r["Q"])
            self.assertEqual(n, 1 + r["tau"] * q + (1 + n) * w)
            copies = 2 if r["access"] == "internal" and r["shares"] == "halves" else 1
            self.assertEqual(r["development"], z * (copies + F(r["rho"]) * (k - copies)))
            self.assertEqual(r["total"], k * n + r["development"])
            self.assertEqual(r["floor"], r["tau"] * r["Q"])
            self.assertEqual(r["total"], r["floor"] + r["excess"])

    def test_odd_and_denominator(self):
        for tau in (F(1, 20), F(1, 100)):
            data = list(results(2000, tau))
            for access in ("internal", "open"):
                p, half = [r for r in data if r["rho"] == "0" and r["access"] == access]
                self.assertEqual(p["shares"], "one" if access == "internal" else "partitions")
                self.assertEqual(half["added_hours"], half["total"] - p["total"])
                self.assertEqual(half["added_pct"], 100 * half["added_hours"] / p["total"])
                if access == "open":
                    self.assertEqual(half["added_hours"] > 0, p["teams"] % 2 == 1)
        p, = Market(1000).solve()
        self.assertEqual(p.teams, 5)
        (_, other), = split(Market(1000), False)
        self.assertEqual(other.teams, 4)
        self.assertAlmostEqual(float(other.hours - p.hours), 0.08823, places=5)

    def test_large_output_limits(self):
        q = 10**24
        for tau in FLOORS:
            for rho, k in [(1, 1), (F(1, 3), 2), (F(1, 10), 9)]:
                p, = Market(q, tau, rho).solve()
                self.assertEqual(p.teams, k)
                b = float(1 + (k - 1)*rho) / math.sqrt(k)
                approx = (1.5*b**(2/3)*(2*float(tau))**(1/3)*q**(2/3)
                          if tau else b*math.sqrt(q))
                self.assertAlmostEqual(float(p.excess) / approx, 1, delta=1e-4)
            p, = Market(q, tau).solve()
            t = (math.sqrt(2*math.sqrt(tau)*q) if tau else
                 (2*(3 + 2*math.sqrt(2))*q)**(1/3))
            k = t/2 if tau else (math.sqrt(2)-1)*t/2
            n = float(tau)*q/k if tau else 1 + math.sqrt(2)
            for value, approx in [(p.depth + 1, t), (p.teams, k), (p.local, n)]:
                self.assertAlmostEqual(float(value) / approx, 1, delta=1e-6)
