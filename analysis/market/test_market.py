import csv
import unittest
from math import floor, log

from market import (FIELDS, HERE, SIZES, Cost, Demand, best_output, candidates, cases,
                    equilibrium, free_entry, profit, row)


class Power:
    """The smooth benchmark F(b) = tau*b + K*b^p."""

    def __init__(self, p, tau=0.0, K=1.0):
        self.p, self.tau, self.K = p, tau, K

    def overhead(self, b):
        return self.K * b**self.p

    def marginal(self, b):
        return self.tau + self.p * self.K * b ** (self.p - 1)


class SmoothBenchmark(unittest.TestCase):
    def test_count_is_constant_without_delivery(self):
        for p, eta in ((2 / 3, 1.2), (2 / 3, 0.45), (1 / 3, 0.45), (0.5, 0.8)):
            for size in (1e4, 1e8):
                n = free_entry(Power(p), Demand(eta, size))[0]
                self.assertEqual(n, floor(1 / (eta * (1 - p))))

    def test_no_equilibrium_without_an_integer_in_the_window(self):
        # 1/eta = 1.25 and 1/(eta(1-p)) = 1.875.
        self.assertIsNone(free_entry(Power(1 / 3), Demand(0.8, 1e6)))

    def test_profit_is_unbounded_when_demand_is_too_elastic(self):
        cost, demand = Power(0.5), Demand(3.0, 1e4)
        gains = [profit(cost, demand, 1e3, 10.0**k) for k in range(8, 16)]
        self.assertEqual(gains, sorted(gains))
        self.assertGreater(gains[0], 0)

    def test_growth_with_a_price_floor(self):
        # delta/(1+delta) at delta = 2/3, and the same law for saturated demand.
        for cost, eta in ((Power(1 / 3, tau=0.05), 0.8), (Power(1 / 3), None)):
            counts = [free_entry(cost, Demand(eta, s))[0] for s in (1e8, 1e11)]
            self.assertAlmostEqual(log(counts[1] / counts[0]) / log(1e3), 0.4, delta=0.01)


class TrueCost(unittest.TestCase):
    def test_marginal_cost_is_the_derivative(self):
        for tech, beta, tau in (("pure", 0.25, 0.05), ("mixed", 1.0, 0.0)):
            cost = Cost(tech, beta, tau)
            for b in (37.0, 4321.0, 8.7e5):
                h = 1e-4 * b
                slope = tau + (cost.overhead(b + h) - cost.overhead(b - h)) / (2 * h)
                self.assertAlmostEqual(cost.marginal(b) / slope, 1, places=5)

    def test_deviation_check_rejects_a_losing_candidate(self):
        # More firms than free entry allows: the candidate loses money.
        cost, demand = Cost("pure", 0.0, 0.0), Demand(1.2, 1e4)
        self.assertTrue(candidates(cost, demand, 5))
        self.assertIsNone(equilibrium(cost, demand, 5))

    def test_deviation_grid_finds_a_better_output(self):
        cost, demand = Cost("pure", 0.0, 0.05), Demand(1.2, 1e6)
        n, b, own, _ = free_entry(cost, demand)
        rivals = (n - 1) * b
        self.assertGreater(best_output(cost, demand, rivals, 2 * b),
                           profit(cost, demand, rivals, 2 * b))
        self.assertLessEqual(best_output(cost, demand, rivals, 2 * b), own * (1 + 1e-9))


class Saved(unittest.TestCase):
    def setUp(self):
        with open(HERE / "market.csv", newline="") as handle:
            self.rows = list(csv.DictReader(handle))

    def test_every_case_is_present(self):
        saved = [(r["tech"], float(r["beta"]), float(r["tau"]), r["demand"], float(r["S"]))
                 for r in self.rows]
        wanted = [(t, b, tau, "exponential" if e is None else f"eta={e}", s)
                  for t, b, tau, e, s in cases()]
        self.assertEqual(saved, wanted)

    def test_smallest_and_largest_markets_are_current(self):
        # Every setting at the smallest size, and mixed technology at the largest.
        for case, saved in zip(cases(), self.rows):
            if case[-1] == SIZES[0] or (case[0] == "mixed" and case[-1] == SIZES[-1]):
                fresh = row(case)
                for name in FIELDS:
                    with self.subTest(case=case, field=name):
                        if name in ("tech", "demand") or saved[name] == "":
                            self.assertEqual(str(fresh[name]), saved[name])
                        else:
                            a, b = float(fresh[name]), float(saved[name])
                            self.assertAlmostEqual(a, b, delta=1e-4 * abs(b) + 1e-6)

    def test_equilibria_and_licences(self):
        for r in self.rows:
            if r["firms"] == "0":
                self.assertEqual((r["tech"], r["beta"], r["tau"], r["demand"]),
                                 ("mixed", "0.0", "0.0", "eta=0.8"))
                continue
            self.assertGreaterEqual(float(r["profit_over_overhead"]), 0)
            self.assertLessEqual(float(r["best_deviation_gain"]), 1e-9)
            self.assertLessEqual(float(r["license_overhead"]), float(r["merger_overhead"]))
            if r["beta"] != "0.0":
                self.assertLess(float(r["license_overhead"]), float(r["merger_overhead"]))


if __name__ == "__main__":
    unittest.main()
