"""Checks of the auditing solver against brute force, the review tables and saved results."""

import csv
import unittest
from dataclasses import replace
from fractions import Fraction
from functools import lru_cache
from math import inf, isclose, log
from pathlib import Path

import experiments
from auditing import (MIXED, PURE, Equal, Setting, audited, best, claimed_constant,
                      claimed_exponent, critical_cost, distributed, fixed, partition, solve)

HERE = Path(__file__).parent


def total_hours(s, jobs, n, z, *, rho, K):
    """Hours written out from the definitions, sharing no code with the solver."""
    x = jobs * s.tech.miss(z)
    more = n**s.beta - 1
    slack = 1 - x / n - rho * s.eps * x * more / n
    if slack <= 0:
        return inf
    return (K + z + (n + s.tau * jobs + x) / slack
            + (1 - rho) * s.lam * s.eps * x * more)


def brute(s, jobs, sites, zs, *, rho, K):
    return min((total_hours(s, jobs, n, z, rho=rho, K=K), n, z) for n in sites for z in zs)


class Minimum(unittest.TestCase):
    def test_global_search(self):
        """No point of a wide grid of sites and development beats the solver."""
        for tech in (PURE, MIXED, Equal(0.25)):
            for beta, tau, rho, lam, jobs in (
                    (0.25, 0.05, 1.0, 1.0, 40), (0.75, 0.05, 0.0, 1.0, 300),
                    (1.0, 0.0, 0.0, 4.0, 300), (1.0, 0.05, 1.0, 1.0, 150),
                    (0.75, 0.0, 0.5, 0.5, 300), (0.0, 0.05, 0.0, 1.0, 40)):
                with self.subTest(tech=tech, beta=beta, tau=tau, rho=rho, jobs=jobs):
                    s = Setting(tech, beta, tau=tau, lam=lam)
                    K = 0.0 if rho == 1 else 10.0
                    plan = solve(s, jobs, rho=rho, K=K)
                    top = 20 * plan.build + 20
                    zs = [top * (i / 150) ** 3 for i in range(151)]
                    found, _, _ = brute(s, jobs, range(1, 4 * plan.sites + 5), zs, rho=rho, K=K)
                    self.assertLessEqual(plan.hours, found * (1 + 1e-12))
                    # A fine grid around the plan comes back to the same hours.
                    near = [plan.build * (1 + (i - 50) / 5000) for i in range(101)]
                    sites = range(max(1, plan.sites - 3), plan.sites + 4)
                    found, n, _ = brute(s, jobs, sites, near, rho=rho, K=K)
                    self.assertTrue(isclose(plan.hours, found, rel_tol=1e-7))
                    self.assertEqual(n, plan.sites)

    def test_every_site_count(self):
        """Hours fall and then rise in the number of sites."""
        for tech, beta, rho in ((PURE, 1.0, 0.0), (PURE, 0.75, 1.0), (MIXED, 0.5, 0.1)):
            s = Setting(tech, beta)
            costs = [fixed(s, 2000, n, rho=rho, K=0).overhead for n in range(1, 1500)]
            signs = [b > a for a, b in zip(costs, costs[1:])]
            self.assertEqual(signs, sorted(signs))
            self.assertEqual(costs.index(min(costs)) + 1, solve(s, 2000, rho=rho, K=0).sites)

    def test_hours_agree_with_definition(self):
        for jobs in (1, 1e3, 1e6):
            s = Setting(PURE, 0.75, lam=2.0, rho=0.1)
            p = audited(s, jobs)
            self.assertTrue(isclose(p.hours, total_hours(s, jobs, p.sites, p.build, rho=0.1, K=s.K),
                                    rel_tol=1e-9))
            self.assertTrue(isclose(p.hours, s.K + p.build + p.audit + p.sites * p.site_hours,
                                    rel_tol=1e-12))

    def test_distributed_matches_review_table(self):
        """The review analysis has its own solver."""
        with (HERE.parent / "review/results.csv").open() as f:
            rows = [r for r in csv.DictReader(f) if r["technology"] in ("pure", "mixed")
                    and 1 <= float(r["Q"]) <= 1e5]
        self.assertGreater(len(rows), 20)
        for r in rows:
            tech = PURE if r["technology"] == "pure" else MIXED
            p = distributed(Setting(tech, float(Fraction(r["beta"])), tau=float(r["tau"]), eps=float(r["e"])),
                            float(r["Q"]))
            self.assertEqual(p.sites, int(r["sites_one"]), r)
            self.assertTrue(isclose(p.hours, float(r["hours_one"]), rel_tol=1e-9), r)

    def test_invalid_inputs(self):
        for bad in (dict(jobs=0, rho=0), dict(jobs=1, rho=2)):
            with self.assertRaises(ValueError):
                solve(Setting(PURE, 1.0), bad["jobs"], rho=bad["rho"], K=0)
        with self.assertRaises(ValueError):
            audited(Setting(PURE, 1.0, lam=300.0), 10)


class Claims(unittest.TestCase):
    def test_setup_is_the_only_cost_at_equal_check_time(self):
        """At lam <= 1 auditing before its setup cost never costs more."""
        for tech in (PURE, MIXED, Equal(0.25)):
            for beta in (0.25, 1.0):
                for jobs in (1, 10, 1e3, 1e6):
                    s = Setting(tech, beta, K=0.0)
                    d = distributed(s, jobs)
                    a = audited(s, jobs)
                    self.assertLessEqual(a.overhead, d.overhead * (1 + 1e-12))
                    x = jobs * d.miss
                    saved = (1 - 0.5) * s.eps * x * (d.sites**beta - 1)
                    half = audited(replace(s, lam=0.5), jobs)
                    self.assertGreaterEqual(d.overhead - half.overhead, saved - 1e-9 * d.overhead)

    def test_levels_approach_claimed_growth(self):
        for tech, beta, tau in ((PURE, 0.25, 0.05), (PURE, 0.75, 0.0), (PURE, 0.9, 0.05),
                                (MIXED, 0.5, 0.05), (MIXED, 1.0, 0.0)):
            s = Setting(tech, beta, tau=tau)
            scale = [claimed_constant(s) * b ** claimed_exponent(tech.a, beta, tau)
                     for b in (1e15, 1e40, 1e80)]
            ratios = [audited(s, b).overhead / c for b, c in zip((1e15, 1e40, 1e80), scale)]
            self.assertGreaterEqual(ratios[0], ratios[1])
            self.assertAlmostEqual(ratios[2], 1, delta=0.01)

    def test_critical_limit(self):
        for tech, beta, tau in ((PURE, 1.0, 0.05), (PURE, 1.0, 0.0), (Equal(1 / 3), 0.5, 0.05)):
            s = Setting(tech, beta, tau=tau)
            unit = [audited(s, b).hours / b for b in (1e6, 1e15, 1e30)]
            self.assertGreater(unit[0], unit[1])
            self.assertGreater(unit[1], unit[2])
            self.assertTrue(isclose(unit[2], critical_cost(s), rel_tol=1e-5))


class Partitions(unittest.TestCase):
    def test_enumeration(self):
        s = Setting(PURE, 1.0, K=2.0)
        costs = [0.0] + [best(s, 40 * b)[0].overhead for b in range(1, 19)]

        @lru_cache(None)
        def parts(q, top):
            if not q:
                return [()]
            return [(b, *rest) for b in range(min(q, top), 0, -1) for rest in parts(q - b, b)]

        for q in range(1, 19):
            loads, total = partition(costs[:q + 1])
            self.assertEqual(sum(loads), q)
            self.assertTrue(isclose(total, min(sum(costs[b] for b in p) for p in parts(q, q)),
                                    rel_tol=1e-12))
            self.assertTrue(isclose(total, sum(costs[b] for b in loads), rel_tol=1e-12))


class SavedTables(unittest.TestCase):
    CHECKED = {
        "adoption": [("pure", 0.05, 1.0, 1.0, 0.0), ("pure", 0.05, 0.75, 1.0, 0.1)],
        "slopes": None, "critical": None, "shares": None,
        "sizes": [("pure", 1.0, 0.05, r) for r in ("distributed", 0.0, 0.1)],
        "falling": [("pure", 1.0, 0.05)],
        "partitions": [("pure", 1.0, 0.05, 2000, 2000), ("pure", 0.75, 0.05, 10**6, 500)],
    }

    def test_rows(self):
        """Regenerate the cheap tables in full and chosen cases of the others."""
        for name, chosen in self.CHECKED.items():
            header, work, cases = experiments.TABLES[name]()
            with (HERE / f"{name}.csv").open() as f:
                saved = list(csv.reader(f))
            self.assertEqual(saved.pop(0), header.split())
            if chosen is None:
                chosen = cases
                self.assertEqual(len(saved), sum(len(work(c)) for c in cases))
            for case in chosen:
                self.assertIn(case, cases)
                for row in work(case):
                    fresh = [str(experiments.digits(v)) for v in row]
                    with self.subTest(table=name, row=fresh[:6]):
                        self.assertTrue(any(same(fresh, old) for old in saved), fresh)


def same(fresh, saved):
    """Equal fields, or numbers that agree to six digits."""
    for a, b in zip(fresh, saved, strict=True):
        if a != b:
            try:
                if not isclose(float(a), float(b), rel_tol=1e-6, abs_tol=1e-6):
                    return False
            except ValueError:
                return False
    return True


if __name__ == "__main__":
    unittest.main()
