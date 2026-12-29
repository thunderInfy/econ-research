"""Exercise both the design and the independent comparison with in-memory mutations."""
from copy import deepcopy
from decimal import Decimal as D
import json
from pathlib import Path
import runpy
import unittest

root = Path(__file__).resolve().parent
primary = runpy.run_path(str(root/"tails"/"experiment.py"))
audit = runpy.run_path(str(root/"check-tails"/"audit.py"))
read = audit["read"]
plans = read(root/"tails"/"results.json")
reference = read(root/"check-tails"/"independent.json")
table = read(root/"tails"/"optimum24.json")
steps = {audit["key"](r): r["steps"] for r in table["rows"]}


def inspect(data):
    audit["audit"](data, reference, plans["settings"], steps)


class Design(unittest.TestCase):
    def test_labels(self):
        for args in (("AB","typo"), ("BA","coupled"), ("A","coupled",0),
                     ("AB","coupled",2), ("AB","coupled",-1)):
            with self.subTest(args=args), self.assertRaises(ArithmeticError):
                primary["parameters"](*args)
        for args in ((D(1),"AB","coupled",True), (D(10),"G","separated",True),
                     (D(10),"AB","coupled",True,D(".5")),
                     (D(10),"A","coupled",False,D(".5")),
                     (D(10),"AB","separated",False,D(".5"))):
            with self.subTest(args=args), self.assertRaises(ArithmeticError):
                primary["solve"](*args)

    def test_profile_means(self):
        p = primary["PROFILES"]
        old = p.copy()
        try:
            p.update(A=(2,4), B=(6,8))
            self.assertEqual(primary["parameters"]("AB","coupled",D(".25")),
                             (D("3.75"),D("4.5")))
        finally:
            p.update(old)

    def test_peak_and_clip(self):
        g, k = D(".95"), D(0)
        peak = primary["peak_mass"](g,k)
        self.assertEqual(peak,3)
        self.assertIsNone(primary["peak_mass"](D(1),k))
        level = D(2)
        cap = primary["output"](peak,level,g,k)
        for change, status in (("-1e-12","binding"),("0","peak_equal"),("1e-12","slack")):
            Q = cap+D(change)
            m, point, _, bracket, branch = primary["crossing"](Q,level,g,k)
            self.assertEqual(branch,status)
            self.assertEqual(bracket is None, change != "-1e-12")
            self.assertLessEqual(m,peak)
            primary["diagnostics"](Q,level,g,k,point,min(cap,Q))

    def test_duplicate_member(self):
        with self.assertRaises(ValueError):
            json.loads('{"x":{"m":"1","m":"2"}}',object_pairs_hook=audit["unique"])


class Rejection(unittest.TestCase):
    def test_valid_first(self):
        inspect(plans)
        primary["reread"](plans)

    def test_case_set(self):
        for key in ("duplicate","missing","wrong menu","unknown rule","invalid log",
                    "bad profile","missing field","unexpected field","wrong type"):
            bad = deepcopy(plans)
            rows = bad["rows"]
            if key == "duplicate":
                rows[-1] = rows[0]
            elif key == "missing":
                rows.pop()
            elif key == "wrong menu":
                rows[0]["menu"] = "B"
            elif key == "unknown rule":
                rows[0]["scale"] = "other"
            elif key == "invalid log":
                rows[0]["log_power"] = ".1"
            elif key == "bad profile":
                bad["settings"]["profiles"]["A"][0] = 2
            elif key == "missing field":
                del rows[0]["C"]
            elif key == "unexpected field":
                rows[0]["unexpected"] = True
            else:
                rows[0]["cheap_A"] = 0
            with self.subTest(key=key), self.assertRaises(ValueError):
                inspect(bad)

    def test_corrupt_plan(self):
        for field, val in (("m",plans["rows"][0]["bracket"]["hi"]), ("q","1"),
                           ("copies","1"), ("I","1.000000000000000000000000000000000000001"),
                           ("I","-1"), ("C","0"), ("human","0.25001")):
            bad = deepcopy(plans)
            bad["rows"][0][field] = val
            with self.subTest(field=field, value=val):
                with self.assertRaises(ValueError):
                    inspect(bad)
                with self.assertRaises(ArithmeticError):
                    primary["reread"](bad)

    def test_other_corruption(self):
        for field in ("hi","width","F_lo_minus_Q","F_hi_minus_Q","exact_binding",
                      "bill","remainder","discount","control","null","peak"):
            bad = deepcopy(plans)
            rows = bad["rows"]
            r = rows[0]
            if field in r["bracket"]:
                r["bracket"][field] = "0"
            elif field == "exact_binding":
                r["exact_binding"]["copies"] = 2
            elif field == "bill":
                r["model_bill_shares"]["A"] = "0.5"
            elif field == "remainder":
                r["remaining_AI_only_weight"] = "0"
            elif field == "discount":
                clone = next(s for s in rows if s["cheap_A"] and s["bracket"])
                clone["C"] = str(D(clone["input"])-D(".125")*D(clone["copies"]))
            elif field == "control":
                bad["forbidden_controls"]["staffing_example"]["AI_only_weight"] = "0.5"
            elif field == "null":
                next(s for s in rows if s.get("C_over_leading",1) is None)["C_over_leading"] = "0"
            else:
                next(s for s in rows if s["status"]=="slack")["m"] = "0.98"
            with self.subTest(field=field), self.assertRaises(ValueError):
                inspect(bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
