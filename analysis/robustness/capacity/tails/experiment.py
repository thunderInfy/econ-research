"""Deterministic fixed-output comparisons. Standard library only."""
from pathlib import Path
import argparse
from decimal import Decimal as D, getcontext, localcontext
import json
import math
import os

os.umask(0o077)

getcontext().prec = 60
ONE = D(1)
Z, PHI, MU, W = map(D, ("0.9", "0.2", "0.25", "0.5"))
PROFILES = {"A": (1, 3), "B": (3, 1), "G": (2, 2)}
VOLUMES = (1, 10, 1000, 10**6, 10**12)
TOL = D("1e-38")
FLOAT_TOL = 2e-13
MAX_STEPS = 240
OUT = Path(__file__).with_name("results.json")
TABLE = OUT.with_name("optimum24.json")
MENUS = ("A", "B", "AB", "G")
RULES = ("separated", "coupled")
ZERO, HALF = D(0), D("0.5")


def require(condition, msg):
    if not condition:
        raise ArithmeticError(msg)


def close(a, b):
    require(abs(a-b) <= TOL * max(ONE, abs(a), abs(b)), f"{a} != {b}")


def parameters(menu, rule, share=None):
    require(menu in MENUS and rule in RULES, "unknown menu or scale")
    require(menu == "AB" or share is None, "share requires AB")
    s = HALF if share is None else D(share)
    require(s.is_finite() and 0 <= s <= 1, "invalid B share")
    weights = {"A": 1-s, "B": s} if menu == "AB" else {menu: ONE}
    u, v = (sum(f*D(PROFILES[j][i]) for j, f in weights.items())
            for i in (0, 1))
    require(min(u, v) > 0, "nonpositive skill")
    return 2*u*v/(u+v), Z if rule == "separated" else Z*u*v/3


def peak_mass(g, k):
    require(k >= 0 and PHI > 0 and g > 0, "invalid technology")
    if g >= 1:
        return None
    require(k == 0 and PHI > 1-g, "unsupported peak branch")
    return PHI/(1-g)-1


def case_parameters(Q, menu, rule, cheap, k):
    require(type(Q) is D and Q in VOLUMES and type(cheap) is bool, "invalid design")
    require(not cheap or (menu == "AB" and Q >= 10), "invalid clone")
    require(k == 0 or (k == HALF and menu == "AB" and rule == "coupled"
                       and not cheap), "invalid slow factor")
    return parameters(menu, rule)


def output(m, level, g, k):
    x = (1+m).ln()
    return level*m*((g-1)*x + PHI*m/(1+m) + k*(1+x).ln()).exp()


def crossing(Q, level, g, k):
    peak = peak_mass(g, k)
    hi = peak or Q
    cap = output(hi, level, g, k)
    if peak and cap <= Q:
        return peak, peak, 0, None, "slack" if cap < Q else "peak_equal"
    require(cap > Q, "no strict upper bracket")
    lo = ZERO
    for steps in range(1, MAX_STEPS+1):
        mid = (lo+hi)/2
        if output(mid, level, g, k) >= Q:
            hi = mid
        else:
            lo = mid
        if hi-lo <= TOL*mid/8:
            break
    else:
        raise ArithmeticError("failed bisection")
    # Pad by half a final cell on each side to keep signs clear of roundoff.
    point, pad = (lo+hi)/2, (hi-lo)/2
    lo, hi = lo-pad, hi+pad
    lower = output(lo, level, g, k)-Q
    upper = output(hi, level, g, k)-Q
    require(0 < lo < hi and hi-lo < TOL*lo and
            -TOL*Q < lower < 0 < upper < TOL*Q, "lost crossing")
    return lo, point, steps, dict(lo=lo, hi=hi, width=hi-lo,
                                  F_lo_minus_Q=lower, F_hi_minus_Q=upper), "binding"


def diagnostics(Q, level, g, k, point, target):
    """Binary diagnostics on the optimum estimate only."""
    t = float(format(point, ".24g"))
    ref = float(level)*t*(1+t)**(float(g)-1)*math.exp(float(PHI)*t/(1+t))
    ref *= (1+math.log1p(t))**float(k)
    residual = abs(ref/float(format(target, ".24g"))-1)
    peak = peak_mass(g, k)
    limit = math.log(float(peak)) if peak is not None else None
    base = math.log(float(Q)/float(level))
    x = base
    for _ in range(100):
        a = math.exp(x)
        y = math.log1p(a)
        x = base - (float(g)-1)*y - float(PHI)*a/(1+a) - float(k)*math.log1p(y)
        if limit is not None:
            x = min(limit, x)
    error = abs(math.exp(x)/t-1)
    require(max(error, residual) <= FLOAT_TOL, "binary diagnostic")
    return dict(float_mass_error=error, float_relative_residual=residual)


def account(Q, menu, rule, cheap, k, m, q, steps):
    level, g = case_parameters(Q, menu, rule, cheap, k)
    copies, share = Q/q, q/Q
    index = copies*share**2
    require(0 < q <= Q and copies >= 1 and 0 < index <= 1, "market fit")
    close(copies*share, ONE)
    close(index, share)
    M = m*copies
    h = MU if cheap else ZERO
    require(0 <= h <= MU and h <= m/2, "human does not fit")
    C = M-(1-W)*h
    bill_first = m-h+W*h
    close(bill_first+(copies-1)*m, C)
    close((M-h)/C + W*h/C, ONE)
    bills = {"A": M/2-h, "B": M/2} if menu == "AB" else {menu: M}
    require(min(bills.values()) >= 0, "negative AI mass")
    close(sum(bills.values()) + W*h, C)
    result = dict(Q=int(Q), menu=menu, scale=rule, log_power=k, cheap_A=cheap,
                  level=level, gamma=g, m=m, q=q, copies=copies, I=index,
                  capacity_share=share, input=M, human=h, C=C, unit_cost=C/Q,
                  human_bill_share=W*h/C, AI_bill_share=(M-h)/C,
                  model_bill_shares={name: cost/C for name, cost in bills.items()},
                  first_copy_cost_share=bill_first/C, first_copy_weight=ONE,
                  remaining_AI_only_weight=copies-1, steps=steps)
    if g > 1:
        # First-order inversion of A*m^g*(log m)^k.
        a = 1/g
        result["C_over_leading"] = (C / (Q/(level*PHI.exp()))**a
                                    / ((Q.ln()/g)**(-k*a) if k else ONE)
                                    if Q > 1 or not k else None)
    return result


def binding_identities(Q, cheap):
    return dict(q=int(Q), copies=1, I=1, capacity_share=1,
                remaining_AI_only_weight=0, first_copy_cost_share=1,
                human=MU if cheap else ZERO, input="m_star",
                C="m_star - discount", discount=(1-W)*MU if cheap else ZERO)


def solve(Q, menu, rule, cheap=False, k=ZERO):
    level, g = case_parameters(Q, menu, rule, cheap, k)
    m, point, steps, bracket, status = crossing(Q, level, g, k)
    # The rounded table evaluates analytical identities at the estimated optimum.
    target = Q if status != "slack" else output(point, level, g, k)
    close(output(point, level, g, k), target)
    table = account(Q, menu, rule, cheap, k, point, target, steps)
    table.update(diagnostics(Q, level, g, k, point, target))
    # Only this record is a plan. Never replace its output with demand.
    witness = account(Q, menu, rule, cheap, k, m, output(m, level, g, k), steps)
    witness.update(status=status, peak=peak_mass(g, k), bracket=bracket,
                   exact_binding=None if status == "slack" else binding_identities(Q, cheap))
    return witness, table


def controls(x, table=False):
    Q = D(10)
    big = 2*x["m"]
    y = output(big, *parameters("AB", "coupled"), ZERO)
    require(y > Q and big*Q/y < x["C"], "market-fit control")
    require(MU < 2*MU <= x["m"]/2, "clone substitution impossible")
    example = dict(m=x["m"], q=x["q"], weight=HALF, human_per_copy=2*MU,
                   aggregate_human=MU, AI_only_weight=x["copies"]-HALF)
    cost_key = "feasible_min" if table else "feasible_witness_cost"
    return dict(Q=10, menu="AB", scale="coupled", m=big, q=y,
                weight=Q/y, weighted_cost=big*Q/y, staffing_example=example,
                **{cost_key: x["C"]})


def run():
    rows, table = [], []

    def add(*args, **kwargs):
        plan, estimate = solve(*args, **kwargs)
        rows.append(plan)
        table.append(estimate)
        return plan

    for volume in VOLUMES:
        Q = D(volume)
        for rule in ("separated", "coupled"):
            cases = {name: add(Q, name, rule) for name in ("A", "B", "AB", "G")}
            for field in ("C", "m", "q", "I", "level", "gamma"):
                close(cases["A"][field], cases["B"][field])
                close(cases["G"][field], cases["AB"][field])
            require(cases["AB"]["C"] < cases["A"]["C"], "mix comparison")
            for s, name in ((ZERO, "A"), (ONE, "B")):
                require(parameters("AB", rule, s) == parameters(name, rule),
                        "unmatched endpoint")
            if rule == "separated":
                base = cases
            else:
                close(cases["A"]["C"], base["A"]["C"])
                require(cases["AB"]["C"] < base["AB"]["C"], "scale comparison")
                add(Q, "AB", rule, k=ONE/2)
            if Q >= 10:
                extra = add(Q, "AB", rule, cheap=True)
                close(extra["C"]+(1-W)*MU, cases["AB"]["C"])
                close(extra["I"], cases["AB"]["I"])
    require(len(rows) == 53, "incomplete design")
    trial, estimate = solve(D(10), "AB", "coupled")
    settings = dict(profiles=PROFILES, coordination=Z, phi=PHI,
                    rents=[1, 1, 1], volumes=VOLUMES,
                    base_human=[1, 1], base_wage=2, human_supply=MU,
                    alternate_human="A", alternate_wage=W,
                    precision=getcontext().prec, tolerance=TOL,
                    float_tolerance=FLOAT_TOL, float_steps=100,
                    max_steps=MAX_STEPS)
    return (dict(settings=settings, rows=rows, forbidden_controls=controls(trial)),
            dict(settings=settings, rows=table, forbidden_controls=controls(estimate, True)))


def reread(data):
    """Check parsed masses and plans at higher precision, before writing."""
    with localcontext() as ctx:
        ctx.prec = 90
        for row in data["rows"]:
            Q, m, q, w, i, h, k = (D(row[name]) for name in
                                    ("Q", "m", "q", "copies", "I", "human", "log_power"))
            menu, rule, cheap = row["menu"], row["scale"], row["cheap_A"]
            level, g = case_parameters(Q, menu, rule, cheap, k)
            actual = output(m, level, g, k)
            require(0 < actual < Q and 0 < q < Q and w > 1 and 0 < i < 1
                    and 0 < w*(q/Q)**2 < 1 and 0 < w*(actual/Q)**2 < 1,
                    "serialized fit")
            require(h == (MU if cheap else ZERO) and h <= m/2
                    and D(row["first_copy_weight"]) == ONE, "serialized staffing")
            expected = account(Q, menu, rule, cheap, k, m, actual, row["steps"])
            for field, val in expected.items():
                if isinstance(val, D):
                    require(abs(val-D(row[field])) < D("1e-55")*max(ONE, abs(val)), field)
            peak = peak_mass(g, k)
            if peak and output(peak, level, g, k) < Q:
                require(m == peak and row["status"] == "slack"
                        and row["bracket"] is row["exact_binding"] is None, "slack")
            else:
                b = row["bracket"]
                hi = D(b["hi"])
                require(m == D(b["lo"]) and 0 < hi-m < TOL*m
                        and -TOL*Q < actual-Q < 0 < output(hi, level, g, k)-Q < TOL*Q,
                        "serialized bracket")
                require(D(b["F_lo_minus_Q"]) < 0 < D(b["F_hi_minus_Q"]), "signs")


def encode(value):
    if isinstance(value, D) and value.is_finite():
        return format(value, ".24g") if value else "0"
    raise ValueError(f"bad result {value!r}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    plans, optimum = run()
    for path, data, formatter in [(OUT, plans, str), (TABLE, optimum, encode)]:
        body = json.dumps(data, default=formatter, allow_nan=False, indent=2,
                          sort_keys=True) + "\n"
        if path == OUT:
            reread(json.loads(body))
        if args.check:
            require(body == path.read_text(), "saved output differs")
        else:
            path.write_text(body)
    print("OK", len(plans["rows"]), "rows, max table float residual",
          max(row["float_relative_residual"] for row in optimum["rows"]))
