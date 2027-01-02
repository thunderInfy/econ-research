import sys
import unittest
from math import gamma, log
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scope import (EXAMPLE, MENU, Beta, Geometric, Plateau, Scope, best, chosen, exponents,
                   limit, menu, plan, power)


class ScopeTest(unittest.TestCase):
    def test_site_count_and_search_beat_a_grid(self):
        for tau in (0, 0.05):
            s, miss = Scope(1, tau), power(2)
            p = best(s, 1e5, 2)
            x = 1e5 * miss(p.z)
            y = (1 - s.eps + s.eps * p.k) * x
            for n in (p.k, p.sites * 0.9, p.sites * 1.1):
                if n >= p.k and n > y:
                    other = p.z + (n + x + tau * 1e5 * y / n) / (1 - y / n)
                    self.assertGreaterEqual(other, p.hours * (1 - 1e-12))
            for dz in (0.5, 0.9, 1.1, 2):
                for dk in (0.5, 0.9, 1, 1.1, 2):
                    q = plan(s, 1e5, p.z * dz, max(1, p.k * dk), miss)
                    self.assertGreaterEqual(q.total, p.total * (1 - 1e-9))

    def test_growth_exponents(self):
        for a, alpha, tau in ((2, 1, .05), (1, 1, .05), (2, 2, 0), (1, 1, 0), (4, 1, 0)):
            s = Scope(alpha, tau)
            one, two = best(s, 1e12, a), best(s, 1e16, a)
            cost, scope = exponents(a, alpha, tau)
            self.assertAlmostEqual(log(two.total / one.total) / log(1e4), cost, delta=0.01)
            self.assertAlmostEqual(log(two.k / one.k) / log(1e4), scope, delta=0.01)

    def test_scope_constant_with_delivery(self):
        s = Scope(1)
        p = best(s, 1e18, 2)
        self.assertAlmostEqual(p.k / (2 * s.ell * p.sites / s.tau) ** 0.5, 1, delta=0.03)

    def test_licence_without_review_contract(self):
        s = Scope(1)
        small = best(s, 1e4, 2), best(s, 1e4, 2, local=True)
        large = best(s, 1e5, 2), best(s, 1e5, 2, local=True)
        self.assertLess(small[1].hours, small[0].hours)
        self.assertGreater(large[1].hours, large[0].hours)
        for owner, licence in (small, large):
            self.assertLess(owner.total, licence.total)
        one, two = (best(s, B, 2, local=True) for B in (1e12, 1e16))
        for field in ("hours", "total"):
            rate = log(getattr(two, field) / getattr(one, field)) / log(1e4)
            self.assertAlmostEqual(rate, 2 / 3, delta=0.01)

    def test_cost_constant_with_delivery(self):
        for a, alpha in ((2, 1), (3, 2)):
            s, b = Scope(alpha), 1 / (1 + alpha)
            weight = (s.eps * (1 + alpha) / alpha * (2 * alpha * s.ell) ** b
                      * s.tau ** (1 - b))
            root = 2 + a - b
            claimed = root * (weight * a ** -a * (1 - b) ** (b - 1)) ** (1 / root)
            p = best(s, 1e20, a)
            self.assertAlmostEqual(p.total / 1e20 ** (2 / root) / claimed, 1, delta=0.03)

    def test_search_beats_a_grid_for_other_curves(self):
        for s, a in ((Beta(1), 2), (Geometric(.5), .5), (Plateau(1), 1.5), (Plateau(1), .5)):
            p = chosen(s, 1e6, a)
            for i in range(1, 120):
                for j in range(40):
                    q = plan(s, 1e6, p.z * 1.1 ** (i - 60), 1.3 ** j, power(a))
                    self.assertGreaterEqual(q.total, p.total * (1 - 1e-9))

    def test_power_law_in_the_limit_only(self):
        for a, alpha in ((2, 1), (1, 2)):  # s is not a power law at small k
            s, b = Beta(alpha), 1 / (1 + alpha)
            p = chosen(s, 1e20, a)
            self.assertAlmostEqual(p.total / limit(s, 1e20, a), 1, delta=0.001)
            scope = (2 * alpha * s.ell * gamma(alpha + 1) * p.sites / s.tau) ** b
            self.assertAlmostEqual(p.k / scope, 1, delta=0.001)

    def test_geometric_detection_gives_logarithmic_scope(self):
        for a in (0.5, 2):
            s = Geometric(0.5)
            gaps = []
            for B in (1e10, 1e20, 1e40):
                p = chosen(s, B, a)
                gaps.append((p.total / limit(s, B, a) - 1, 1 - s.alpha * p.k / log(p.sites)))
            for i in (0, 1):
                self.assertGreater(gaps[0][i], gaps[1][i])
                self.assertGreater(gaps[1][i], gaps[2][i])
                self.assertTrue(0 < gaps[2][i] < 0.05)

    def test_flaws_never_found_move_the_threshold_to_one(self):
        for alpha in (1, 3):  # 1/(1+alpha) is below a = 0.8 in both cases
            s = Plateau(alpha)
            for a in (1.5, 2):
                p = chosen(s, 1e20, a)
                self.assertAlmostEqual(p.total / limit(s, 1e20, a), 1, delta=0.001)
            one, two = (chosen(s, B, 0.8).total / B for B in (1e12, 1e20))
            self.assertAlmostEqual(log(two / one) / log(1e8), 2 / 1.8 - 1, delta=0.01)
            one, two = (chosen(Scope(alpha), B, 0.8).total / B for B in (1e12, 1e20))
            self.assertLess(two, one / 10)

    def test_cost_per_job_grows_below_the_power_law_threshold(self):
        for a, alpha in ((0.25, 1), (0.1, 3)):
            b = 1 / (1 + alpha)
            one, two = (chosen(Scope(alpha), B, a).total / B for B in (1e12, 1e20))
            self.assertAlmostEqual(log(two / one) / log(1e8), (b - a) / (1 + a), delta=0.02)

    def test_licence_hours_grow_faster_without_delivery(self):
        for a, alpha in ((2, 2), (4, 1)):
            s = Scope(alpha, tau=0)
            one, two = (best(s, B, a, local=True) for B in (1e12, 1e16))
            rate = log(two.hours / one.hours) / log(1e4)
            self.assertAlmostEqual(rate, 2 / (1 + a), delta=0.01)
            self.assertGreater(rate, exponents(a, alpha, 0)[0] + 0.05)

    def test_licence_can_win_when_losses_are_not_all_borne(self):
        owner = menu(EXAMPLE, 1000, MENU, local=False, borne=0.25)
        licence = menu(EXAMPLE, 1000, MENU, local=True, borne=0.25)
        self.assertEqual((owner.z, licence.z), (10, 120))
        self.assertLess(licence.total, owner.total - 30)
        owner = menu(EXAMPLE, 1000, MENU, local=False, borne=1)
        licence = menu(EXAMPLE, 1000, MENU, local=True, borne=1)
        self.assertLessEqual(owner.total, licence.total + 1e-9)

    def test_detection_primitive(self):
        # Detectability with density alpha p^(alpha-1): E(1-p)^k = alpha B(alpha, k+1).
        for alpha in (0.5, 1, 2):
            steps, k = 200_000, 60
            mean = sum((1 - ((i + 0.5) / steps) ** (1 / alpha)) ** k
                       for i in range(steps)) / steps
            exact = gamma(alpha + 1) * gamma(k + 1) / gamma(k + alpha + 1)
            self.assertAlmostEqual(mean / exact, 1, delta=1e-3)
            self.assertAlmostEqual(exact * k ** alpha / gamma(alpha + 1), 1, delta=0.06)


if __name__ == "__main__":
    unittest.main()
