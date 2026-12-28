"""Check every crossover without repeating the full search."""

import unittest
from decimal import Decimal
from fractions import Fraction

from crossover import BETAS, benchmark, breadth, certified_row, minimum, search, verify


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


if __name__ == "__main__":
    unittest.main()
