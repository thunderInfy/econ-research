"""Targeted mutations exercise the validators before any byte comparison."""
from copy import deepcopy
from fractions import Fraction as F

import experiment as exp
import review_only as review
import verify
from rules import assisted_interval, check_help, require, transfers


def rejects(reason, function, *args):
    try:
        function(*args)
    except ValueError as error:
        require(reason in str(error), f"expected {reason}, got {error}")
    else:
        raise ValueError(f"accepted invalid input ({reason})")


def mutations(data, reference, report):
    cases = data["cases"]
    rejects("unexpected case", verify.case_set, cases[:-1], reference)
    changed = cases.copy()
    changed[2] = cases[3]  # preserve the count
    rejects("unexpected case", verify.case_set, changed, reference)
    changed[2] = deepcopy(cases[2])
    changed[2]["params"]["w"] = "1/3"
    rejects("unexpected case", verify.case_set, changed, reference)
    changed[2] = dict(cases[2], label="unplanned")
    rejects("unexpected case", verify.case_set, changed, reference)

    row = next(c for c in cases if c["label"] == "home" and F(c["params"]["tau"]) > 0)
    unused = next(i for i, q in enumerate(row["q"]) if not F(q))
    for field, value in [(0, "X99"), (1, 1-row["methods"][unused][1]), (2, ["0","0"])]:
        changed = deepcopy(row)
        changed["methods"][unused][field] = value
        rejects("changed method", verify.verify, changed)
    changed = deepcopy(row)
    changed["methods"].pop(unused)
    changed["q"].pop(unused)
    rejects("missing method", verify.verify, changed)
    changed = deepcopy(row)
    changed["methods"].append(row["methods"][unused])
    changed["q"].append(0)
    rejects("duplicate", verify.verify, changed)
    changed = deepcopy(row)
    changed["q"][unused] = "-1/100000000"
    rejects("negative allocation", verify.verify, changed)
    # Keep totals and costs consistent but exceed the reviewer's budget.
    slack = next(c for c in cases if c["label"] == "only_reviewed")
    over = data["required_loads"][1]
    rejects("hour limits", verify.verify, dict(slack, q=over["z"], **over))
    required = next(c for c in cases if c["label"] == "required")
    solo = next(c for c in cases if c["label"] == "one_best")
    changed = deepcopy(required)
    changed["methods"].append(solo["methods"][0])
    changed["q"].append(0)
    rejects("changed method", verify.verify, changed)
    changed = deepcopy(required)
    changed["params"]["bill"] = 99
    rejects("bill", verify.verify, changed)
    rejects("prediction", verify.verify, dict(solo, prediction=0))
    rejects("objective/gap", verify.verify, dict(solo, gap="1/100"))
    rejects("metadata", verify.audit, dict(data, max_gap="0"), reference, report)
    loads = deepcopy(data["required_loads"])
    loads[1]["feasible"] = True
    rejects("restricted load", verify.audit, dict(data, required_loads=loads), reference, report)
    lines = [s for s in report.splitlines() if s.startswith("| ") and s[2].isdigit()]
    rejects("report row design", verify.tables, report.replace(lines[1], lines[0]), cases)


def endpoints(extras):
    # Compare actual volumes with arbitrary binary choices on zero shares.
    rates = review.MIRROR
    count = 0
    for w in map(F, ("0", ".5", ".9", ".95", "1")):
        for tau in map(F, ("0", ".2", "8/9", "1")):
            methods = exp.home(rates, w, tau/4, tau/4, tau/2)
            row = exp.solve(methods, (F(1),)*2)
            sent = transfers(methods, row["q"], row["z"], rates, w, tau)
            require(row["gap"] == 0, "endpoint optimum")
            count += 1
            if w not in (0, 1):
                continue
            for bit in (0, 1):
                q = []
                for name, j, _ in methods:
                    absent = j if not w else 1-j
                    actual = 1-absent
                    flag = int(actual != j and tau < F(8,9))
                    chosen = int(name[1+absent]) == bit and int(name[1+actual]) == flag
                    q.append(row["z"][j] if chosen else 0)
                par = dict(rates=rates, w=w, d=tau/4, s=tau/4, r=tau/2, tau=tau)
                witness = review.certify(dict(row, label="home", params=par, q=q,
                                              prediction=row["H"]))
                require(all(witness["sent"][j][j if not w else 1-j] == 0 for j in (0,1)),
                        "absent origin sent files")
                if tau != F(8,9):
                    require(witness["sent"] == sent, "irrelevant flag changed volume")
    require(count == extras["endpoint_checks"], "endpoint coverage")
    # Generalists can exchange all files at zero cost. Idle time still loses.
    methods = exp.home(review.GENERAL, F('.5'), 0, 0, 0)
    q = [F(0), F(0), F(0), F(5)]*2
    require(transfers(methods, q, (5,5), review.GENERAL, F('.5'), 0) ==
            [[F('2.5')]*2]*2, "free generalist transfers")
    rejects("mirror totals", transfers, methods, [v/2 for v in q], (F('2.5'),)*2,
            review.GENERAL, F('.5'), 0)


def file_ties(rows):
    stop, = [r["mirror"] for r in rows if r["review_seconds"] == 3104]
    # Keeping only one task's transfers breaks the individual budgets at the tie.
    rejects("hour limits", review.tie_witness, stop, F(1), F(0))
    rejects("negative allocation", review.tie_witness, stop, F('1.001'))
    rates = review.MIRROR
    methods = stop["methods"]
    z = stop["z"]
    q = [z[j] if name in ("X01","Y00") else 0 for name, j, _ in methods]
    rejects("unequal", transfers, methods, q, z, rates, review.W, F(8,9))
    q = [z[j] if name.endswith("11") else 0 for name, j, _ in methods]
    rejects("outbound", transfers, methods, q, z, rates, review.W, F(8,9))
    for tau, remote in [(F('.2'), False), (F(1), True)]:
        m = 1/(F(1,9)+min(tau, F(8,9))/2)
        q = [m if name == (("X01","Y10")[j] if remote else "XY"[j]+"00")
             else 0 for name, j, _ in methods]
        rejects("wrong slow", transfers, methods, q, (m,m), rates, review.W, tau)


def assisted_ties(extras):
    leader = ((F(25,4),9), (F(15,4),1))
    trio = ((4,1), (2,1), (1,6))
    # The last synthetic test binds D/(1-k) strictly before capacity.
    fixtures = [
        (trio, (F('.05'), F('.25'), F('.05')), F(0)),
        (trio, (F('.25'), 0, 0), F(4)),
        (leader, (0, F(4,15)), F(15,4)),
        (leader, (F(1,20), F(11,60)), F(60,11)),
        (leader, (F('.1'), F('.1')), F(30,11)),
    ]
    require(extras["partial_tie_range"] == [0,4], "referee partial interval")
    weights = tuple(map(F, extras["full_tie_weights"]))
    require(weights == (0, F(1,3), 1), "referee tie samples")
    for rates, c, limit in fixtures:
        budgets = (F(1),)*len(rates)
        solo = exp.solo(rates)
        base = exp.solve(solo, budgets)
        tie = rates, budgets, base["z"], c
        require(assisted_interval(*tie) == (0, limit), "wrong assisted interval")
        methods = solo+[("helpX", 0, c)]
        opt = exp.solve(methods, budgets)
        require(opt["H"] == opt["upper"] == base["H"], "optional tie")
        check_help(*tie, opt["q"][-1])
        for weight in weights:
            q = weight*limit
            check_help(*tie, q)
            # Construct residual solo work from strict choices and fixed writing.
            if rates == trio:
                plan = (4*(1-c[0]*q), 0, 2*(1-c[1]*q), 0, 0, 6, q)
            else:
                second = F(15,4)*(1-c[1]*q)
                plan = (base["z"][0]-q-second, base["z"][1], second, 0, q)
            for i in range(len(rates)):
                require(sum(m[2][i]*v for m,v in zip(methods,plan,strict=True)) == 1,
                        "assisted load")
            totals = tuple(sum(v for m,v in zip(methods,plan,strict=True) if m[1] == j)
                           for j in (0,1))
            require(min(plan) >= 0 and totals == base["z"], "assisted witness")
        rejects("outside optimal", check_help, *tie, -exp.EPS)
        rejects("outside optimal", check_help, *tie, limit+exp.EPS)
        rejects("compulsory tie", check_help, *tie, limit/2, True)
        required = exp.solve([m for m in methods if m[1] or m[0] == "helpX"], budgets)
        if limit < base["z"][0]:
            require(required["upper"] < base["H"], "required partial loss")
        else:
            require(required["H"] == base["H"], "required tie")
            check_help(*tie, required["q"][-1], True)
