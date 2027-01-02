import json
import random
import unittest
from collections import Counter
from itertools import combinations
from math import exp, log

import discovery as d


def mixed_counts(n, law, mass, scale=1):
    """Expected counts when a share mass of flaws is never found."""
    return Counter({x: scale * ((1 - mass) * exp(law(x)) + mass * (x == 0))
                    for x in range(n + 1)})


def misses(row):
    """The ten original reviews only."""
    return not any("1" in runs for model, runs in row.items() if not model.endswith("question"))


class Curves(unittest.TestCase):
    def test_unfound_is_the_average_over_subsets(self):
        rng = random.Random(4)
        flaws = [[rng.random() < p for _ in range(6)] for p in (0, .1, .3, .3, .8)]
        tally = Counter(map(sum, flaws))
        for k in range(1, 7):
            sets = list(combinations(range(6), k))
            direct = sum(not any(f[i] for i in s) for f in flaws for s in sets)
            self.assertAlmostEqual(d.unfound(tally, 6, k), direct / len(sets) / len(flaws))

    def test_a_union_list_forces_the_curve_to_zero(self):
        tally = Counter({0: 50, 1: 3, 4: 2})
        self.assertGreater(d.unfound(tally, 4, 4), .9)
        self.assertEqual(d.union_bias(tally, 4)[-1], 0)

    def test_probabilities_sum_to_one(self):
        self.assertAlmostEqual(sum(exp(d.log_pmf(x, 9, .3, 2)) for x in range(10)), 1)
        self.assertAlmostEqual(sum(exp(d.log_binomial(x, 9, .3)) for x in range(10)), 1)

    def test_fitted_curve_matches_the_fitted_counts(self):
        counts = mixed_counts(12, lambda x: d.log_pmf(x, 12, .4, 1.3), .2)
        for k in (1, 3, 12):
            self.assertAlmostEqual(d.unfound(counts, 12, k),
                                   d.fitted_unfound(dict(a=.4, b=1.3, mass=.2), k))

    def test_slope_of_a_beta_tends_to_its_first_parameter(self):
        fitted = dict(a=.4, b=2., mass=0)
        fall = log(d.fitted_unfound(fitted, 10**5) / d.fitted_unfound(fitted, 2 * 10**5))
        self.assertAlmostEqual(fall / log(2), .4, places=4)


class Fits(unittest.TestCase):
    def test_exact_counts_return_the_true_parameters(self):
        found = d.fit(mixed_counts(20, lambda x: d.log_pmf(x, 20, .6, 1.), .3, 1000),
                      20, "beta+mass")
        for name, value in (("a", .6), ("b", 1.), ("mass", .3)):
            self.assertAlmostEqual(found[name], value, places=2)
        found = d.fit(mixed_counts(20, lambda x: d.log_binomial(x, 20, .2), .3, 1000),
                      20, "common+mass")
        self.assertAlmostEqual(found["p"], .2, places=5)
        self.assertAlmostEqual(found["mass"], .3, places=5)

    def test_moving_a_mass_off_zero_changes_little(self):
        # Mass w at p=0 or at p=e: no count probability moves by more than w*n*e.
        n, w, e = 10, .4, 1e-4
        for x in range(n + 1):
            moved = w * abs((x == 0) - exp(d.log_binomial(x, n, e)))
            self.assertLessEqual(moved, w * n * e)

    def test_gain_slope_ignores_flaws_never_found(self):
        tally = Counter({0: 20, 1: 6, 2: 5, 5: 3, 10: 1})
        more = tally + Counter({0: 500})
        self.assertAlmostEqual(d.gain_slope(tally, 10), d.gain_slope(more, 10))

    def test_independent_misses(self):
        self.assertAlmostEqual(d.unrelated([5, 2], 10, 1), .65)
        self.assertAlmostEqual(d.unrelated([5, 2], 10, 2), .4)

    def test_chance_that_everybody_misses(self):
        # Two reviewers find 1 of 2 flaws each: they coincide, missing one, half the time.
        law = d.overlap([1, 1], 2)
        self.assertAlmostEqual(law[1], .5)
        self.assertAlmostEqual(law[0], .5)
        groups = {"x": (2, Counter({0: 1, 2: 1})), "y": (2, Counter({1: 2}))}
        self.assertAlmostEqual(d.all_miss(groups, {"x": [1, 1], "y": [1, 1]}, 0), .25)

    def test_floor_test_is_one_sided_binomial(self):
        share = .5 ** 2 / (.5 ** 2 + 2 * .5 ** 2 + .5 ** 2)
        self.assertAlmostEqual(d.floor_test(Counter({0: 2}), 2, .5), share ** 2)

    def test_slope_error_against_simulation(self):
        n, flaws = 10, 2000
        value, error = d.slope_error(n, .6, 1., .3)
        rng, seen = random.Random(5), []
        for _ in range(200):
            tally = Counter()
            for _ in range(flaws):
                p = 0 if rng.random() < .3 else rng.betavariate(.6, 1)
                tally[sum(rng.random() < p for _ in range(n))] += 1
            seen.append(d.gain_slope(tally, n))
        mean = sum(seen) / len(seen)
        spread = (sum((s - mean) ** 2 for s in seen) / len(seen)) ** .5
        self.assertAlmostEqual(mean, value, delta=.01)
        self.assertAlmostEqual(spread / (error / flaws ** .5), 1, delta=.15)


class Sources(unittest.TestCase):
    """Totals that the sources themselves publish."""

    @classmethod
    def setUpClass(cls):
        cls.rows = d.detections()

    def test_ten_pass_totals(self):
        for dataset, flaws, found in (("validation", 227, 54), ("martian", 66, 39)):
            tally = d.total(d.clusters(self.rows, dataset, "haiku")[0])
            self.assertEqual(sum(tally.values()), flaws)
            self.assertEqual(flaws - tally[0], found)

    def test_merged_bugs_missed_by_all_ten(self):
        merged = d.matrix(self.rows, ("merged",))
        self.assertEqual(len(merged), 68)
        for row in merged.values():
            self.assertEqual(sum(len(runs) for model, runs in row.items()
                                 if not model.endswith("question")), 10)
        self.assertEqual(sum(map(misses, merged.values())), 36)

    def test_wrong_patches_that_pass_two_and_five(self):
        tally = Counter(sum(r == "1" for r in row.values())
                        for row in d.matrix(self.rows, ("patches-wrong",)).values())
        self.assertEqual(round(100 * d.unfound(tally, 11, 2), 1), 23.1)
        self.assertEqual(round(100 * d.unfound(tally, 11, 5), 1), 9.4)

    def test_inspections(self):
        groups, found = d.tallies()["inspection"], d.yields()
        self.assertEqual(sum(sum(t.values()) for _, t in groups.values()), 109)
        for name, (n, tally) in groups.items():
            self.assertEqual(len(found[name]), n)
            self.assertEqual(sum(found[name]), sum(x * m for x, m in tally.items()))


class Saved(unittest.TestCase):
    """discovery.json agrees with the counts; bootstrap intervals are not redrawn."""

    @classmethod
    def setUpClass(cls):
        cls.saved = json.loads(d.RESULTS.read_text(encoding="utf-8"))
        cls.rows = d.detections()

    def close(self, left, right, tolerance=1e-4):
        self.assertEqual(len(left), len(right))
        for a, b in zip(left, right):
            self.assertAlmostEqual(a, b, delta=tolerance * max(1, abs(b)))

    def test_repeated(self):
        for name, cell in self.saved["repeated"].items():
            parts, n = d.clusters(self.rows, *name.split("/"))
            tally = d.total(parts)
            self.close(cell["tally"], [tally[x] for x in range(n + 1)])
            self.close(cell["curve"], [d.unfound(tally, n, k) for k in range(1, n + 1)])
            for model, saved in cell["fits"].items():
                found = d.fit(tally, n, model)
                self.close(list(saved.values()), list(found.values()), 1e-3)
                self.assertLessEqual(found["loglik"], cell["saturated"] + 1e-3)

    def test_three_tails_fit_the_same_counts(self):
        cell = self.saved["repeated"]["validation/haiku"]
        floor = d.free_fit(Counter(dict(enumerate(cell["tally"]))), 10, .01, False)
        self.close(floor["horizons"], cell["free"]["floor_0.01"]["horizons"])
        for other in (floor, cell["free"]["mass"]):
            self.assertGreater(other["loglik"], cell["fits"]["beta"]["loglik"])
        self.assertLess(floor["horizons"][-1], .001)
        self.assertGreater(cell["free"]["mass"]["horizons"][-1], .7)

    def test_pairs_and_people(self):
        opus, sonnet = "claude-opus-5.6", "claude-sonnet-5.6"
        merged = d.matrix(self.rows, ("merged",))
        teams = (dict([(opus, 2)]), dict([(sonnet, 2)]), dict([(opus, 1), (sonnet, 1)]))
        self.close(self.saved["pairs"]["merged"]["unfound"],
                   [sum(d.missed_by(row, t) for row in merged.values()) / 68 for t in teams])
        people = d.humans(d.tallies()["inspection"], d.yields())
        for name in ("curve", "unrelated_curve"):
            self.close(self.saved["humans"][name], people[name])
        self.assertAlmostEqual(self.saved["humans"]["unrelated_chance"],
                               people["unrelated_chance"], places=6)

    def test_profile_ranges(self):
        cell = self.saved["repeated"]["martian/haiku"]
        tally, best = Counter(dict(enumerate(cell["tally"]))), cell["fits"]["beta+mass"]
        self.close(cell["mass_profile"], d.mass_range(tally, 10, best), 2e-3)
        self.close(cell["a_profile"], d.alpha_range(tally, 10, best), 2e-3)
        self.assertAlmostEqual(cell["floor_test_0.05"], d.floor_test(tally, 10, .05), places=6)

    def test_design(self):
        row = self.saved["design"][-2]
        need, _ = d.flaws_needed(row["reviews"], row["a"], row["b"], row["mass"])
        self.assertAlmostEqual(need / row["flaws"], 1, places=3)


if __name__ == "__main__":
    unittest.main()
