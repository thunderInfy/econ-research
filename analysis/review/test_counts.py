"""Check Figure 4 data without importing the plotting library."""

import unittest
from decimal import Decimal

from counts import diagram
from crossover import EPSILON, TAU, benchmark


class CountsTest(unittest.TestCase):
    def test_steps(self):
        self.assertEqual((EPSILON, TAU), (Decimal(".01"), Decimal(".05")))
        steps, _ = diagram()
        self.assertEqual([n for n, _, _ in steps], [1, 2, 3, 4, 5])
        self.assertEqual(steps[0][1], 0)
        for n, left, right in steps:
            self.assertLess(left, right)
            if n < 5:
                self.assertEqual(right, float(benchmark(n)))
                self.assertEqual(right, steps[n][1])
        self.assertEqual([round(right) for _, _, right in steps],
                         [406343, 699193, 987129, 1273503, 1500000])
        self.assertLess(steps[-1][2], benchmark(5))

    def test_twice_first_cutoff(self):
        steps, (x, n) = diagram()
        self.assertEqual(x, 2 * steps[0][2])
        self.assertEqual(round(x), 812685)
        self.assertEqual(n, 3)
        self.assertLess(steps[2][1], x)
        self.assertLess(x, steps[2][2])


if __name__ == "__main__":
    unittest.main()
