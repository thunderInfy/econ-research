"""Check every crossover without repeating the full search."""

import unittest
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

from crossover import (BETAS, adjacent_row, benchmark, breadth, certified_row,
                       minimum, search, verify)


class CrossoverTest(unittest.TestCase):
    def test_certificates(self):
        rows = verify()
        self.assertEqual([row[0] for row in rows],
                         ["0.75", "0.60", "0.55", "0.51", "0.501", "0.5001", "0.50001"])
        errors = {"0.51": "53.74", "0.50001": "0.08"}
        for beta, lo, hi, one, each, left, right, dl, dh in rows:
            with self.subTest(beta=beta):
                scale = (Fraction(beta) - Fraction(1, 2))**2
                self.assertEqual(Fraction(left), scale * Fraction(lo))
                self.assertEqual(Fraction(right), scale * Fraction(hi))
                self.assertGreater(Fraction(dl), 0)
                self.assertLess(Fraction(dh), 0)
                if beta in errors:
                    c = benchmark()
                    self.assertEqual(f"{c:.11f}", "406342.50342383058")
                    for value in (left, right):
                        self.assertEqual(f"{100*(c/Decimal(value)-1):.2f}", errors[beta])

    def test_breadth(self):
        # On a coarse grid direct powering is cheap even for denominator 100000.
        for beta in map(Fraction, BETAS):
            low, high = breadth(3, beta, 1000)
            target = 3**beta.numerator
            self.assertLessEqual(low**beta.denominator, target)
            self.assertGreaterEqual(high**beta.denominator, target)
            self.assertLess(high - low, Fraction(1, 100))

    def test_search_and_rejections(self):
        beta, lo, hi, one, each = search("0.75")
        certified_row(beta, lo, hi, one, each)
        for offset in (-1, 1):
            with self.subTest(offset=offset):
                message = f"cannot certify {one+offset} against {one} at {Fraction(lo)}"
                with self.assertRaisesRegex(ArithmeticError, message):
                    minimum(Fraction(lo), one+offset, Fraction(beta))
        with self.assertRaisesRegex(ArithmeticError, "unresolved difference"):
            certified_row(beta, hi, hi + (hi-lo), one, each)


class AdjacentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with patch("crossover.minimum", wraps=minimum) as check:
            cls.rows = verify(adjacent=True)
        cls.loads = [call.args[0] for call in check.call_args_list]

    def test_grid_and_certificates(self):
        grid = [(b, k) for b in ("0.5001", "0.5000001") for k in range(1, 5)]
        self.assertEqual([(r[0], int(r[1])) for r in self.rows], grid)
        loads = []
        for beta, k, lo, hi, n, m, left, right, dl, dh in self.rows:
            with self.subTest(beta=beta, k=k):
                scale = (Fraction(beta) - Fraction(1, 2))**2
                unit = Fraction(10)**(Decimal(lo).adjusted() - 22)
                self.assertEqual(Fraction(hi) - Fraction(lo), unit)
                for q, value in ((lo, left), (hi, right)):
                    self.assertEqual(Fraction(value), scale * Fraction(q))
                    loads.extend([Fraction(q)/int(k), Fraction(q)/(int(k)+1)])
                self.assertGreater(Fraction(dl), 0)
                self.assertLess(Fraction(dh), 0)
        # In particular, never round Q/3 before bounding the minimum.
        self.assertEqual(self.loads, loads)

    def test_refines_equal_split(self):
        old = next(row for row in verify() if row[0] == "0.5001")
        new = self.rows[0]
        self.assertEqual(new[:2], [old[0], "1"])
        self.assertLess(Fraction(old[1]), Fraction(new[2]))
        self.assertLess(Fraction(new[3]), Fraction(old[2]))
        self.assertEqual(new[4:6], old[3:5])

    def test_search_two_against_three(self):
        inputs = search("0.5001", k=2, digits=23)
        self.assertEqual(adjacent_row(*inputs, k=2), self.rows[1])

    def test_overlapping_cost_bounds(self):
        beta, k, lo, hi, n, m, *_ = self.rows[1]
        # Lower endpoints alone give the expected signs at both outputs.
        low = (Fraction(1), Fraction(3))
        high = (Fraction(2), Fraction(4))
        with patch("crossover.minimum", side_effect=[low, high, high, low]):
            with self.assertRaisesRegex(ArithmeticError, "unresolved difference"):
                adjacent_row(beta, Decimal(lo), Decimal(hi), int(n), int(m), int(k))

    def test_displayed_cutoffs(self):
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        for k in range(1, 5):
            entries = []
            for row in self.rows[k-1::4]:
                left, right = (round(Fraction(x)) for x in row[6:8])
                self.assertEqual(left, right)
                entries.append(left)
            first, second = entries
            line = f"| {k} vs {k+1} | {first:,} | {second:,} | {round(benchmark(k)):,} |"
            self.assertIn(line, readme)
        self.assertEqual(benchmark(1), benchmark())
        self.assertEqual(round(2*benchmark(1)), 812685)
        self.assertLess(benchmark(2), 2*benchmark(1))
        self.assertLess(2*benchmark(1), benchmark(3))

    def test_rejections_at_large_counts(self):
        beta, k, lo, hi, n, m, *_ = self.rows[5]
        lo, hi = Decimal(lo), Decimal(hi)
        k, n, m = int(k), int(n), int(m)
        for offset in (-1, 1):
            for a, b in ((n+offset, m), (n, m+offset)):
                with self.assertRaisesRegex(ArithmeticError, "cannot certify"):
                    adjacent_row(beta, lo, hi, a, b, k)
            shift = offset*(hi-lo)
            with self.assertRaisesRegex(ArithmeticError, "unresolved difference"):
                adjacent_row(beta, lo+shift, hi+shift, n, m, k)
        with self.assertRaisesRegex(ValueError, "invalid bracket"):
            adjacent_row(beta, lo, hi+(hi-lo), n, m, k)
        with patch("crossover.csv_number", return_value="8.7792902756432e-33"):
            with self.assertRaisesRegex(ArithmeticError, "unresolved rounding"):
                adjacent_row(beta, lo, hi, n, m, k)


if __name__ == "__main__":
    unittest.main()
