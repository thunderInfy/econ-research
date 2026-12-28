"""Numerical checks independent of the log-convexity reduction where possible."""

import csv
import math
import unittest
from fractions import Fraction

from review import BREADTH_GRID, BRACKETS, RESULTS, breadth_bounds, compare, fixed, rows, solve


def direct(tech, b, e, tau, k, beta=1):
    """Nested ternary searches in the two task hours at fixed k."""
    exponent = 0.5 if tech == "pure" else 2
    off_site = e * (k**beta - 1) / (k - 1) if k > 1 else 0

    def cost(x, y):
        h = ((1 + 2*x)**-2 + (1 + 2*y)**-exponent) / 2
        q = b / k
        free = 1 - q*h - off_site*(k - 1)*q*h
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
            for b, e, tau, beta in [(0.25, 0.01, 0, 1), (12, 0.05, 0.05, 1),
                                    (5, 1, 0, 1), (40, 0.01, 0, 0.5),
                                    (40, 0.01, 0.05, 0.75)]:
                best = solve(tech, str(b), str(e), str(tau), beta)
                # Installation alone rules out all omitted counts.
                values = [direct(tech, b, e, tau, k, beta)
                          for k in range(1, math.floor(best.hours) + 1)]
                self.assertEqual(best.sites, values.index(min(values)) + 1)
                self.assertAlmostEqual(float(best.hours), min(values), places=10)

    def test_direct_splits(self):
        for tech in ("pure", "mixed"):
            for beta in (0.5, 0.75):
                for q in (5000, 50000, 500000):
                    one, half, delta, pct = compare(tech, q, ".01", ".05", beta)
                    full = direct(tech, q, .01, .05, one.sites, beta)
                    split = 2 * direct(tech, q/2, .01, .05, half.sites, beta)
                    self.assertAlmostEqual(float(delta), split - full, places=7)
                    self.assertAlmostEqual(float(pct), 100*(split - full)/full, places=9)
                    saves = tech == "pure" and beta == 0.75 and q == 500000
                    self.assertEqual(delta < 0, saves)

    def test_breadth_bounds(self):
        for beta in (Fraction(1, 2), Fraction(3, 4)):
            for k in (1, 2, 16, 332, 18341):
                for scale in (10, 10**24, 10**48):
                    lo, hi = breadth_bounds(k, beta, scale)
                    self.assertLessEqual(lo**beta.denominator, k**beta.numerator)
                    self.assertGreaterEqual(hi**beta.denominator, k**beta.numerator)
                    self.assertLessEqual(hi - lo, Fraction(1, scale))
                    self.assertEqual(lo == hi, k in (1, 16))
        with self.assertRaises(ValueError):
            breadth_bounds(2, "1/3", 10**24)

    def test_review_endpoints(self):
        for tech in ("pure", "mixed"):
            for beta in (0, 0.5, 0.75, 1):
                self.assertEqual(fixed(tech, 100, ".01", ".05", 1, beta=beta),
                                 fixed(tech, 100, 0, ".05", 1))
            for tau in (0, ".05"):
                local = solve(tech, 5000, ".01", tau, 0)
                no_flags = solve(tech, 5000, 0, tau)
                self.assertEqual((local.sites, local.lower, local.hours),
                                 (no_flags.sites, no_flags.lower, no_flags.hours))
                self.assertEqual(local.remote(5000, ".01"), 0)
        for tech, k, j, hours, pct in [("pure", 270, 170, -240.46, -7.85),
                                       ("mixed", 21, 15, 44.20, 12.46)]:
            result = compare(tech, 5000, ".01", ".05", 1)
            self.assertEqual(result, compare(tech, 5000, ".01", ".05"))
            one, half, delta, change = result
            self.assertEqual((one.sites, half.sites), (k, j))
            self.assertAlmostEqual(float(delta), hours, places=2)
            self.assertAlmostEqual(float(change), pct, places=2)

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
        for e, tau, beta, start in [(0, 0, 1, 2781781832885281299780178688615),
                                    (".01", ".05", "1/2", 1662854118812213921453582925530),
                                    (".01", ".05", "3/4", 1674352335620534405389592678621)]:
            for offset in (0, 1):
                b = Fraction(start + offset, 10**29)
                a, c = (fixed("mixed", b, e, tau, k, beta=beta) for k in (1, 2))
                self.assertLess(a.lower, c.hours)
                self.assertLess(c.lower, a.hours)
                self.assertEqual(solve("mixed", b, e, tau, beta).sites, 1 + offset)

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

    def test_csv_rounding(self):
        with RESULTS.open(encoding="utf-8") as f:
            mixed = {(r["Q"], r["tau"], r["e"], r["beta"]): r
                     for r in csv.DictReader(f) if r["technology"] == "mixed"}
        self.assertEqual(mixed["5000", "0", "0.01", "1/2"]["change_pct"], "57.961258975505")
        self.assertEqual(mixed["700", "0.05", "0", "1"]["build_each"], "16.410347685123")

    def test_grid(self):
        with RESULTS.open(encoding="utf-8") as f:
            data = list(csv.reader(f))
        self.assertEqual(data, [list(map(str, row)) for row in rows()])
        keys = {(t, tau, e, beta, int(q)) for t, tau, e, q, *_, beta in data[1:]}
        self.assertEqual(len(keys), len(data) - 1)
        for tech in ("pure", "mixed"):
            for beta in ("1/2", "3/4", "1"):
                for q in BREADTH_GRID:
                    self.assertIn((tech, "0.05", "0.01", beta, q), keys)
                for q in (5000, 50000, 500000):
                    for tau in ("0", "0.05"):
                        self.assertIn((tech, tau, "0.01", beta, q), keys)
        for tech, tau, e, q, k, j, *_, beta in data[1:]:
            for b, count in ((Fraction(q), int(k)), (Fraction(q)/2, int(j))):
                p = fixed(tech, b, e, tau, count, beta=beta)
                self.assertLessEqual(p.lower, p.hours)
                self.assertLess(p.hours - p.lower, Fraction(1, 10**16))
                for neighbor in (count - 1, count + 1):
                    if neighbor > 0:
                        other = fixed(tech, b, e, tau, neighbor, beta=beta)
                        floor = ".00011" if beta == "1" else ".0000019"
                        self.assertGreater(other.lower - p.hours, Fraction(floor))
                # Reconstruct each site's paid operating time.
                q_site = b/count
                n = p.staff/count
                misses = q_site*p.h
                self.assertEqual(n, 1 + Fraction(tau)*q_site + misses + n*misses
                                 + p.remote(b, e)/count)
                self.assertEqual(p.hours, p.build + count*n)


if __name__ == "__main__":
    unittest.main()
