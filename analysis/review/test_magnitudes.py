"""Check the invoice comparisons against unrounded market bills."""

import unittest
from fractions import Fraction
from io import StringIO
from unittest.mock import patch

import crossover
import magnitudes


class MagnitudesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bounds = {}
        minimum = crossover.minimum

        def record(b, n, beta):
            cls.bounds[beta, b, n] = minimum(b, n, beta)
            return cls.bounds[beta, b, n]

        with patch("crossover.minimum", side_effect=record):
            cls.rows = magnitudes.verify()

    def test_markets_and_bills(self):
        markets = [("0.51", 8_000_000_000), ("0.5001", 80_000_000_000_000)]
        self.assertEqual(len(self.rows), 8)
        for i, (beta, q) in enumerate(markets):
            rows = self.rows[4*i:4*i+4]
            bills = []
            for k, row in enumerate(rows, 1):
                self.assertEqual(row[:6], [beta, "0.01", "0.05", str(q), "800000", str(k)])
                # Look up the certificate at the exact load, especially Q/3.
                unit = self.bounds[Fraction(beta), Fraction(q, k), int(row[6])]
                for value in unit:
                    self.assertEqual(Fraction(row[7]), round(value, 12))
                bills.append([q*value for value in unit])

            for k, (row, bill) in enumerate(zip(rows, bills), 1):
                if k == 3:
                    self.assertEqual(row[8:], ["0", "0", "0"])
                    continue
                sign = "-" if beta == "0.51" and k == 4 else "+"
                self.assertTrue(all(field.startswith(sign) for field in row[8:]))
                # Check all endpoint pairs using the full three-firm denominator.
                for total in bill:
                    for base in bills[2]:
                        diff = total - base
                        expected = [round(diff*1_000_000/q, 6),
                                    round(100*diff/base, 9), round(diff, 2)]
                        self.assertEqual(list(map(Fraction, row[8:])), expected)

    def test_reject_bad_market_and_site_count(self):
        with self.assertRaises(ValueError):
            magnitudes.market("0.51", 80_000_000_000_000)
        wrong = int(self.rows[0][6]) + 1
        with patch("crossover.firm", return_value=(None, wrong)):
            with self.assertRaisesRegex(ArithmeticError, "cannot certify"):
                magnitudes.market("0.51", 8_000_000_000)

    def test_reject_changed_csv(self):
        saved = magnitudes.RESULTS.read_text(encoding="utf-8")
        changed = saved.replace("-84298.09", "+84298.09")
        with patch("magnitudes.RESULTS") as path:
            path.open.return_value = StringIO(changed)
            with self.assertRaisesRegex(ValueError, "stale"):
                magnitudes.verify()

    def test_unresolved_bounds(self):
        with self.assertRaisesRegex(ArithmeticError, "difference"):
            magnitudes.changes((Fraction(1), Fraction(3)), (Fraction(2), Fraction(4)),
                               8_000_000_000)
        for sign in (-1, 1):
            mid = sign * Fraction("0.005")
            with self.assertRaisesRegex(ArithmeticError, "rounding"):
                magnitudes.rounded(mid - Fraction("0.0001"), mid + Fraction("0.0001"), 2)


if __name__ == "__main__":
    unittest.main()
