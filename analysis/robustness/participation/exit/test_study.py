"""Exercise the saved-file checks in memory, without changing results.json."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import unittest

study = runpy.run_path(str(Path(__file__).with_name('study.py')))
check = study['check_saved']
witness = study['witness']
inputs = {key: args for key, *args in study['cases']()}
original = json.loads(Path(__file__).with_name('results.json').read_text())


class SavedPlans(unittest.TestCase):
    def pair(self, name, work):
        saved = deepcopy(original)
        row = saved['results'][name]
        row['planner'] = dict(witness(inputs[name], [80/9, 80/27], work,
                                      [1/9, 1.], [1, 6]), gap=0, iterations=17)
        return saved

    def test_valid_substitutions(self):
        for name in ('pair_A', 'pair_AA'):
            for x in (0., .23, .4):
                with self.subTest(name=name, x=x):
                    check(self.pair(name, [[0., x], [0., .4]]), original)

    def test_invalid_substitutions(self):
        # Each balances both tasks. Check the caps, paid tasks and mandatory hours.
        for name in ('pair_A', 'pair_AA'):
            for work in ([[0., .3], [0., .3]], [[.1, .1], [0., .4]],
                         [[0., .41], [0., .4]], [[0., -.01], [0., .4]]):
                with self.subTest(name=name, work=work):
                    with self.assertRaises(ArithmeticError):
                        check(self.pair(name, work), original)

    def test_accounting_and_endpoints(self):
        for name in ('pair_A', 'pair_AA'):
            for field, value in [('AI_by_model_task', [1., .3]+([0.,0.] if name=='pair_AA' else [])),
                                 ('wages', [1., 5.]), ('bill', 2.), ('surplus', 4.)]:
                with self.subTest(name=name, field=field):
                    saved = self.pair(name, [[0., .2], [0., .4]])
                    saved['results'][name]['planner'][field] = value
                    with self.assertRaises(ArithmeticError):
                        check(saved, original)
            saved = deepcopy(original)
            ends = saved['results'][name]['endpoint_checks']
            ends[1] = ends[0]
            with self.assertRaises(ArithmeticError):
                check(saved, original)

    def test_zero_support(self):
        saved = deepcopy(original)
        sol = saved['regressions']['asym_below']['planner']
        sol['pi'] = [.25, .9]  # alternative valid support below the threshold
        check(saved, original)
        for field, value in [('pi', [.5, .5]), ('pi', [.1, .1]), ('Q', 1e-15),
                             ('bill', 1e-15), ('H', 1e-15), ('work', [[1e-15, 0.]])]:
            with self.subTest(field=field, value=value):
                trial = deepcopy(saved)
                trial['regressions']['asym_below']['planner'][field] = value
                with self.assertRaises(ArithmeticError):
                    check(trial, original)

    def test_strict_rent(self):
        saved = deepcopy(original)
        saved['regressions']['near_1']['clearing']['wage'] = 1
        with self.assertRaises(ArithmeticError):
            check(saved, original)

    def test_reassign_shared_task(self):
        # The first type ties on both tasks. Reserve task one for the second.
        work = study['tied_work']([([2, 2], .5), ([2, 1], .5)],
                                  [study['F'](1, 2)]*2, [1., 1.], 1)
        self.assertEqual(work, [[0., .5], [.5, 0.]])

    def test_review_split(self):
        saved = deepcopy(original)
        sol = saved['regressions']['review_reentry']['planner']
        sol.update(direct=0, review=.8)
        with self.assertRaises(ArithmeticError):
            check(saved, original)


if __name__ == '__main__':
    unittest.main()
