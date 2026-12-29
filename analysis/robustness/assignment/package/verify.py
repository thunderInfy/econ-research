"""Audit saved allocations against a separate design without running the optimizer."""
import json
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from rules import assisted_interval, check_help, require, transfers

EPS = F(1, 10**8)
LIMIT = F(1, 10**22)


def numeric(v):
    if isinstance(v, dict):
        return {k: numeric(t) for k, t in v.items()}
    if isinstance(v, (list, tuple)):
        return tuple(map(numeric, v))
    require(type(v) in (str, int, F), "expected exact input")
    return F(v)


def key(row):
    return row["label"], tuple(sorted(numeric(row["params"]).items()))


def case_set(rows, reference):
    # Frozen independent design includes full inputs, even for nontabulated cases.
    expected = {key(row) for row in reference}
    actual = {key(row) for row in rows}
    require(len(rows) == len(reference) == len(actual) == 144 and actual == expected,
            "missing, duplicate or unexpected case")


def menu(label, par):
    d, s, r = (par.get(k, 0) for k in ("d", "s", "r"))
    if label == "only_reviewed":
        return {"help"+task: (j, (d, 1/par["gamma"][j], r))
                for j, task in enumerate("XY")}
    rates = par["rates"]
    n = len(rates)
    if label == "home":
        require(d+s+r == par["tau"] and min(d, s, r) >= 0, "charge split")
        columns = {}
        for j, task in enumerate("XY"):
            shares = [par["w"], 1-par["w"]]
            if j:
                shares.reverse()
            for flags in product((0, 1), repeat=2):
                sent = [shares[i]*flags[i] for i in range(2)]
                hours = tuple((shares[i]-sent[i]+sent[1-i])/rates[i][j]
                              + (d+r)*sent[i]+s*sent[1-i] for i in range(2))
                columns[task+"%d%d" % flags] = j, hours
        return columns
    columns = {}
    for i, pair in enumerate(rates):
        for j, task in enumerate("XY"):
            if j or label != "required":
                columns[f"solo{i}{task}"] = j, tuple((i == k)/pair[j] for k in range(n))
    if "gamma" in par:
        cost = (d+r, s+1/par["gamma"]) if n == 2 else (d, s+1/par["gamma"], r)
        columns["helpX"] = 0, cost
    return columns


def verify(row):
    label, par = row["label"], numeric(row["params"])
    columns = menu(label, par)
    n = len(next(iter(columns.values()))[1])
    budgets = numeric(row["T"])
    lam = numeric(row["prices"])
    require(budgets == (1,)*n and len(lam) == n and min(lam) >= 0, "budgets/prices")
    quantities = {}
    for (name, j, hours), q in zip(row["methods"], numeric(row["q"]), strict=True):
        require(name not in quantities and type(j) is int and
                columns.get(name) == (j, numeric(hours)), "duplicate or changed method")
        require(q >= 0, "negative allocation")
        quantities[name] = q
    require(quantities.keys() == columns.keys(), "missing method")

    z = [0, 0]
    load = [0]*n
    for name, (j, cost) in columns.items():
        z[j] += quantities[name]
        for i, time in enumerate(cost):
            load[i] += quantities[name]*time
    require(min(z) > 0 and tuple(z) == numeric(row["z"]), "task totals")
    require(max(load) <= 1 and tuple(load) == numeric(row["used"]), "hour limits")
    x, y = z
    p = (2*(y/(x+y))**2, 2*(x/(x+y))**2)
    h = 2*x*y/(x+y)
    upper = sum(lam)
    require(p == numeric(row["p"]) and row["display"] == float(h), "tangent/display")
    for j, cost in columns.values():
        require(sum(l*t for l, t in zip(lam, cost, strict=True)) >= p[j], "dual coverage")
    require(numeric([row[k] for k in ("H", "upper", "gap")]) == (h, upper, upper-h)
            and 0 <= upper-h <= LIMIT, "objective/gap")

    pred = None
    rates = par.get("rates")
    if label == "home":
        w, tau = par["w"], par["tau"]
        sent = transfers(row["methods"], numeric(row["q"]), z, rates, w, tau)
        for i in (0, 1):
            hours = 0
            for j in (0, 1):
                local = (w if i == j else 1-w)*z[j]-sent[j][i]
                require(local >= 0, "origin capacity")
                hours += (local+sent[j][1-i])/rates[i][j]
                hours += (par["d"]+par["r"])*sent[j][i]+par["s"]*sent[j][1-i]
            require(hours == load[i] == 1, "desk accounting")
        a, b = rates[0]
        pred = 1/(w/a+(1-w)*min(1/b, 1/a+tau))
    elif label == "only_reviewed":
        pred = F(1, 2)
        require(load == [F('.05'), F('.625'), 1] and lam == (0, 0, pred), "slack")
    elif label == "free":
        pred = rates[0][0]
    else:
        base = (F(60, 11), F(72, 11)) if n == 2 else (F(6), F(6))
        old = 2/(1/base[0]+1/base[1])
        if label in ("one_best", "three_solo", "duplicate"):
            pred = old
        if "helpX" in columns:
            c = columns["helpX"][1]
            b = [max(a, (base[0]/base[1])**2*v) for a, v in rates]
            bill = sum(t*price for t, price in zip(c, b, strict=True))
            require(bill == (1 if label == "duplicate" else par["bill"]), "bill")
            q = quantities["helpX"]
            if bill == 1:
                # A compulsory allocation only selects from the optional tie
                # set when the two menus attain the same value.
                if label == "required" and upper < old:
                    require(assisted_interval(rates, budgets, base, c)[1] < base[0],
                            "unnecessary compulsory loss")
                else:
                    check_help(rates, budgets, base, c, q, label == "required")
                    require(tuple(z) == base and h == upper == old, "tie totals")
            elif label != "required":
                require((q > 0 and h > old) if bill < 1 else (q == 0 and h == upper == old),
                        "optional decision")
    require(row["prediction"] is None if pred is None else
            numeric(row["prediction"]) == pred == h == upper, "prediction")


def table_rows(report):
    return [numeric(line.strip("|").split("|")) for line in report.splitlines()
            if line.startswith("| ") and line[2].isdigit()]


def tables(report, cases):
    rows = table_rows(report)
    original = table_rows((ROOT/"archive/methods/tables.md").read_text(encoding="utf-8"))
    require(rows == original and len(rows) == 13, "report row design")
    for line in rows:
        if len(line) == 6:
            g, d, s, r, opt, req = line
            for label, reported in [("optional", opt), ("required", req)]:
                match, = [c for c in cases if c["label"] == label and
                          numeric([c["params"][k] for k in ("gamma","d","s","r")])
                          == (g, d/60, s/60, r/60)]
                require(max(abs(F(match[k])-reported) for k in ("H","upper"))
                        < F(1, 2000000), "helper table")
        else:
            spread, free, six, twelve = line
            for label, tau, reported in [("free", 0, free), ("home", F('.1'), six),
                                         ("home", F('.2'), twelve)]:
                match, = [c for c in cases if c["label"] == label and
                          F(c["params"]["rates"][0][0]) == 5+spread and
                          F(c["params"].get("w","1/2")) == F('.5') and
                          F(c["params"].get("tau",0)) == tau]
                require(F(match["H"]) == reported == F(match["upper"]), "spread table")


def audit(data, reference, report):
    cases = data["cases"]
    case_set(cases, reference)
    for i, row in enumerate(cases):
        try:
            verify(row)
        except Exception as exc:
            raise ValueError(f"case {i} ({row['label']}) failed, {exc}") from exc
    high = max(F(row["gap"]) for row in cases)
    require(data["bits"] == 100 and F(data["gap_limit"]) == LIMIT and
            F(data["perturbation"]) == EPS and F(data["max_gap"]) == high, "metadata")
    for t, item in zip((F('.5'), F('.5')+EPS), data["required_loads"], strict=True):
        used = (t/10, 5*t/4, 2*t)
        require(numeric(item["z"]) == (t, t) and numeric(item["used"]) == used
                and item["feasible"] is (max(used) <= 1), "restricted load")
    tables(report, cases)


def review_table(rows):
    """Validate the numeric review table in the audit record against solved plans."""
    lines = (ROOT/"seconds.md").read_text(encoding="utf-8").splitlines()
    cells = [[v.strip() for v in line.strip("|").split("|")]
             for line in lines if line.startswith("| ") and line[2].isdigit()]
    for line, pair in zip(cells, rows, strict=True):
        seconds, total, output, moved = line
        mirror = pair["mirror"]
        require(numeric((seconds, total, output)) ==
                (pair["review_seconds"], pair["total_seconds"], mirror["H"]),
                "review table times/output")
        if "tie_witnesses" in pair:
            volumes = [v["plan"]["sent"][0][1] for v in pair["tie_witnesses"]]
            require(moved == f"Any common volume from {min(volumes)} through {max(volumes)}",
                    "review table interval")
        else:
            volume = mirror["H"]/2 if moved == "H/2" else F(moved)
            require(volume == mirror["sent"][0][1] == mirror["sent"][1][0],
                    "review table transfers")


if __name__ == "__main__":
    audit(json.loads((ROOT/"results.json").read_bytes()),
          json.loads((ROOT/"check-methods/results.json").read_bytes())["cases"],
          (ROOT/"tables.md").read_text(encoding="utf-8"))
    print("144 certificates and 13 table rows passed")
