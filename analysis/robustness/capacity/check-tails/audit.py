"""Independent checks on serialized feasible plans. No primary imports."""
from decimal import Decimal as D, localcontext, ROUND_FLOOR
import json

ZERO, HALF, ONE = D(0), D(".5"), D(1)
TOL = D("1e-38")


def require(ok, why):
    if not ok:
        raise ValueError(why)


def number(s):
    require(type(s) is str, "decimal string required")
    a = D(s)
    require(a.is_finite(), "nonfinite")
    return a


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def read(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique, parse_float=D,
                      parse_constant=lambda s: number(s))


def key(row):
    q, name, rule, cheap = (row[k] for k in ("Q", "menu", "scale", "cheap_A"))
    k = number(row["log_power"])
    require(type(q) is int and q > 0 and type(cheap) is bool, "bad case types")
    require(name in ("A", "B", "G", "AB") and rule in ("coupled", "separated"),
            "bad case labels")
    require(k in (ZERO, HALF) and (not k or (not cheap and name == "AB"
                                             and rule == "coupled")), "log power")
    require(not cheap or (name == "AB" and q >= 10), "clone design")
    return q, name, rule, "clone" if cheap else "slow" if k else "base"


def indexed(rows, identify):
    result = {}
    for row in rows:
        name = identify(row)
        require(name not in result, ("duplicate row", name))
        result[name] = row
    require(len(result) == 53, "case count")
    return result


def check_tree(got, ref, err, field="row"):
    if type(ref) is dict:
        require(type(got) is dict and got.keys() == ref.keys(), (field, "keys"))
        for k in ref:
            check_tree(got[k], ref[k], err, field+"."+k)
    elif type(ref) is D:
        a = number(got)
        delta = abs(a-ref)/max(ONE, abs(ref))
        err.append(delta)
        require(delta < D("1e-55") and (ref != 0 or a == 0), (field, delta))
    else:
        require(type(got) is type(ref) and got == ref, (field, got, ref))


def production(m, L, g, k, phi):
    return L*m*(1+m)**(g-1)*(phi*m/(1+m)).exp()*(1+(1+m).ln())**k


def audit(data, independent, settings, steps):
    with localcontext() as ctx:
        ctx.prec = 110
        try:
            return recalculate(data, independent, settings, steps)
        except KeyError as exc:
            raise ValueError(f"missing key {exc}") from exc


def recalculate(data, independent, settings, steps):
    require(set(data) == {"settings", "rows", "forbidden_controls"}, "top keys")
    require(data["settings"] == settings, "settings")
    require(all(type(v) is int for name in ("volumes","base_human","rents")
                for v in data["settings"][name]), "input types")
    require(all(type(v) is int for p in data["settings"]["profiles"].values()
                for v in p), "profile types")
    ours = indexed(independent["rows"], lambda r: (r["Q"],r["menu"],r["rule"],r["case"]))
    plans = indexed(data["rows"], key)
    require(plans.keys() == ours.keys() == steps.keys(), "case coverage")
    params = independent["params"]
    phi, supply = map(number, (params["phi"], params["supply"]))
    profiles = params["profiles"]
    errors, records, printed_rows = [], [], {}
    for label, ref in ours.items():
        r = plans[label]
        n, menu, rule, case = label
        Q = D(n)
        L, g, k, star, qstar = (number(ref[s]) for s in ("L","gamma","slow","m","q"))
        m, saved, copies, index, share, h, rest = (number(r[s]) for s in
            ("m","q","copies","I","capacity_share","human","remaining_AI_only_weight"))
        peak = phi/(1-g)-1 if g < 1 else None
        require(m > 0 and (peak is None or m <= peak), "mass")
        q = production(m, L, g, k, phi)
        w = Q/q
        require(0 < q < Q and 0 < saved < Q and w > 1 and copies > 1, "market")
        require(all(0 < i < 1 for i in (index, share, w*(q/Q)**2, copies*(saved/Q)**2,
                                        copies*(q/Q)**2, copies*share**2)), "index")
        require(rest == copies-1 > 0 and number(r["first_copy_weight"]) == 1,
                "weights")
        clone = case == "clone"
        wage = D(params["wage"][int(clone)])
        human = supply if clone else ZERO
        require(0 <= h == human <= supply and (not clone or h <= m/2), "staffing")
        # The first complete recipe has weight one. Price the entire AI-only
        # remainder separately, including the small positive binding remainder.
        fractions = {j: ONE/len(menu) for j in menu}
        first = {j: m*f for j,f in fractions.items()}
        if clone:
            first["A"] -= human
        tail = {j: m*f*(w-1) for j,f in fractions.items()}
        require(min(first.values()) >= 0 and min(tail.values()) >= 0, "negative inputs")
        for j in (0,1):
            total = sum(x*profiles[a][j] for a,x in first.items())
            total += human*params["human"][int(clone)][j]
            require(total == m*sum(f*profiles[a][j] for a,f in fractions.items()),
                    "clone skill")
        first_cost = sum(first.values())*params["rent"] + wage*human
        bills = {a: (first[a]+tail[a])*params["rent"] for a in menu}
        cost = sum(bills.values()) + wage*human
        total = sum(first.values())+human+sum(tail.values())
        discount = (1-wage)*human
        require(abs(cost-(m*w-discount)) < D("1e-95"), "discount")
        require(abs(number(r["C"]) - (first_cost+rest*m)) < D("1e-55")*max(1,cost),
                "first plus remainder")
        require(abs(copies*q/Q-1) < D("1e-55") and abs(copies*saved/Q-1) < D("1e-55"),
                "delivery")
        expected = dict(Q=n, menu=menu, scale=rule, cheap_A=clone, log_power=k,
            gamma=g, level=L, peak=peak, steps=steps[label], m=m, q=q, copies=w,
            capacity_share=q/Q, I=(q/Q)**2+(w-1)*(q/Q)**2, input=total, human=human,
            C=cost, unit_cost=cost/Q, first_copy_cost_share=first_cost/cost,
            first_copy_weight=ONE, remaining_AI_only_weight=w-1,
            model_bill_shares={a: b/cost for a,b in bills.items()},
            human_bill_share=wage*human/cost, AI_bill_share=sum(bills.values())/cost)
        if g > 1:
            expected["C_over_leading"] = cost/number(ref["lead"]) if ref["lead"] else None
        record = dict(key=label, F_minus_Q=q-Q, index=w*(q/Q)**2,
                      cost_minus_optimum=cost-number(ref["cost"]),
                      first=first, human=human, remaining_AI=tail)
        if qstar == Q:
            b = r["bracket"]
            lo, hi, width, low, high = (number(b[s]) for s in
                ("lo","hi","width","F_lo_minus_Q","F_hi_minus_Q"))
            upper = production(hi,L,g,k,phi)-Q
            require(m == lo < star < hi and (peak is None or hi < peak), "root enclosure")
            require(0 < width == hi-lo < TOL*lo, "width")
            require(-TOL*Q < q-Q < 0 < upper < TOL*Q and
                    -TOL*Q < low < 0 < high < TOL*Q, "strict residuals")
            # Recover the padded dyadic cell from the independent root estimate.
            cell = (peak or Q)/(2**steps[label])
            floor = (star/cell).to_integral_value(rounding=ROUND_FLOOR)
            left = (floor-HALF)*cell
            require(abs(low-(q-Q)) < Q*D("1e-55") and abs(high-upper) < Q*D("1e-55")
                    and abs(width-2*cell) < m*D("1e-55"), "endpoint consistency")
            errors.extend([abs(low-(q-Q))/Q, abs(high-upper)/Q, abs(width-2*cell)/m])
            expected.update(status="binding",
                bracket=dict(lo=left, hi=left+2*cell, width=width,
                             F_lo_minus_Q=low, F_hi_minus_Q=high),
                exact_binding=dict(q=n, copies=1, capacity_share=1, I=1,
                    remaining_AI_only_weight=0, first_copy_cost_share=1, human=human,
                    input="m_star", C="m_star - discount", discount=discount))
            record.update(width=width, relative_width=width/m, upper_residual=upper,
                          relative_residual=max(Q-q,upper)/Q, index_gap=1-w*(q/Q)**2)
            require(cost > number(ref["cost"]), "binding cost")
        else:
            require(qstar < Q and peak == m == star, "slack peak")
            expected.update(status="slack", bracket=None, exact_binding=None)
        check_tree(r, expected, errors)
        records.append(record)
        printed_rows[label] = dict(q=saved, copies=copies, cost=number(r["C"]), I=index,
            first_bill_share=number(r["first_copy_cost_share"]),
            shares={"H":number(r["human_bill_share"])},
            ratio=number(r["C_over_leading"]) if r.get("C_over_leading") else None)

    trial = plans[10, "AB", "coupled", "base"]
    m = number(trial["m"])
    ref = ours[10, "AB", "coupled", "base"]
    args = (number(ref["L"]), number(ref["gamma"]), ZERO, phi)
    q, y = (production(t,*args) for t in (m,2*m))
    cost = m*10/q
    forbidden = data["forbidden_controls"]
    check_tree(forbidden, dict(Q=10, menu="AB", scale="coupled", m=2*m, q=y,
        weight=10/y, weighted_cost=20*m/y, feasible_witness_cost=cost,
        staffing_example=dict(m=m, q=q, weight=HALF, human_per_copy=2*supply,
                              aggregate_human=supply, AI_only_weight=10/q-HALF)), errors)
    staff = forbidden["staffing_example"]
    bad = number(staff["human_per_copy"])
    weight = number(staff["weight"])
    require(y > 10 and 20*m/y < cost and q < 10 and supply < bad <= m/2
            and weight*bad == number(staff["aggregate_human"]) == supply
            and abs((weight+number(staff["AI_only_weight"]))*q-10) < D("1e-55"),
            "forbidden controls")
    printed_control = {s:number(forbidden[t]) for s,t in
                       zip(("q","copies","cost"),("q","weight","weighted_cost"))}
    bound = [r for r in records if "width" in r]
    require(len(bound) == 25 and sum(t["key"][3]=="clone" for t in bound) == 4,
            "case split")
    summary = dict(binding=len(bound), slack=len(records)-len(bound),
                   oversized=0, max_scaled_error=max(errors),
                   max_cost_gap=max(r["cost_minus_optimum"] for r in bound),
                   **{"max_"+s:max(r[s] for r in bound)
                      for s in ("width","relative_width","relative_residual","index_gap")})
    return dict(summary=summary, records=records), printed_rows, printed_control
