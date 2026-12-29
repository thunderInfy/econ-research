"""Small fixed-roster problems. All optimization and checks use rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import argparse
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rules import assisted_interval, check_help, transfers

ZERO, ONE = F(0), F(1)
BITS = 100
GAP = F(1, 10**22)
EPS = F(1, 10**8)


def check(condition, context):
    if not condition:
        raise ArithmeticError(context)


def dot(a, b):
    return sum((x*y for x, y in zip(a, b, strict=True)), ZERO)


def unit(n, i):
    return tuple(F(i == j) for j in range(n))


def square(rows, rhs):
    """Exact elimination. A dependent set of active constraints is not a basis."""
    m = [list(row)+[b] for row, b in zip(rows, rhs, strict=True)]
    for i in range(len(m)):
        k = next((j for j in range(i, len(m)) if m[j][i]), None)
        if k is None:
            return None
        m[i], m[k] = m[k], m[i]
        m[i] = [x/m[i][i] for x in m[i]]
        for j, row in enumerate(m):
            if j != i:
                m[j] = [x-row[i]*y for x, y in zip(row, m[i], strict=True)]
    return tuple(row[-1] for row in m)


def bases(rows, rhs, n):
    for ix in combinations(range(len(rows)), n):
        v = square([rows[i] for i in ix], [rhs[i] for i in ix])
        if v is not None and min(v) >= 0:
            yield v


def vertices(A, T):
    # A has one row per person, one column per method, q >= 0.
    n = len(A[0])
    yield (ZERO,)*n
    for k in range(1, min(n, len(T))+1):
        for cols in combinations(range(n), k):
            rows = [tuple(row[j] for j in cols) for row in A]
            for v in bases(rows, T, k):
                if all(dot(row, v) <= t for row, t in zip(rows, T, strict=True)):
                    q = [ZERO]*n
                    for j, x in zip(cols, v, strict=True):
                        q[j] = x
                    yield tuple(q)


def harmonic(z):
    x, y = z
    return 2*x*y/(x+y) if x+y else ZERO


def solve(methods, T):
    """Method = (label, task index, hours per accepted unit by person)."""
    names, tasks, costs = zip(*methods)
    A = tuple(zip(*costs, strict=True))
    check(len(A) == len(T) and min(T) > 0 and set(tasks) == {0, 1}
          and all(min(a) >= 0 and max(a) > 0 for a in costs), "invalid inputs")
    Z = [tuple(F(t == i) for t in tasks) for i in (0, 1)]

    def totals(q):
        return tuple(dot(row, q) for row in Z)

    # Every edge of the projected polygon joins two projected vertices.
    pts = sorted({totals(q): q for q in vertices(A, T)}.items())
    value, z, q = max((harmonic(v), v, w) for v, w in pts)
    for ((x, y), u), ((X, Y), v) in combinations(pts, 2):
        dx, dy = X-x, y-Y
        if dx <= 0 or dy <= 0 or dx*y*y <= dy*x*x or dx*Y*Y >= dy*X*X:
            continue  # monotone chord or best at endpoint
        ratio = dx/dy
        s = F(isqrt(ratio.numerator), isqrt(ratio.denominator))
        if s*s != ratio:
            s = F(isqrt((ratio * (1 << (2*BITS))) // 1), 1 << BITS)
        t = max(ZERO, min(ONE, (s*y-x)/(dx+s*dy)))
        w = tuple(a+t*(b-a) for a, b in zip(u, v, strict=True))
        h = totals(w)
        if harmonic(h) > value:
            value, z, q = harmonic(h), h, w

    used = tuple(dot(row, q) for row in A)
    check(min(z) > 0 and min(q) >= 0 and totals(q) == z and harmonic(z) == value
          and all(a <= b for a, b in zip(used, T, strict=True)), "primal feasibility")
    # Independently minimize the cost of an upper bound at this tangent.
    x, y = z
    p = (2*(y/(x+y))**2, 2*(x/(x+y))**2)
    m = len(T)
    rows = costs + tuple(unit(m, i) for i in range(m))
    rhs = tuple(p[t] for t in tasks) + (ZERO,)*m
    dual = [(dot(lam, T), lam) for lam in bases(rows, rhs, m)
            if all(dot(lam, a) >= b for a, b in zip(rows, rhs, strict=True))]
    check(bool(dual), "no dual certificate")
    upper, lam = min(dual)
    check(0 <= upper-value <= GAP, ("duality gap", names, upper-value))
    return dict(T=T, methods=methods, q=q, used=used, z=z, H=value, p=p,
                prices=lam, upper=upper, gap=upper-value, display=float(value))


def solo(rates):
    return [(f"solo{i}{'XY'[k]}", k, tuple(v/F(rate) for v in unit(len(rates), i)))
            for i, pair in enumerate(rates) for k, rate in enumerate(pair)]


def home(rates, w, d, s, r):
    # An extreme assignment sends all or none of each desk's share of a task.
    cols = []
    for k in (0, 1):
        for flags in product((0, 1), repeat=2):
            cost = [ZERO, ZERO]
            for owner, flag in enumerate(flags):
                mass = w if owner == k else 1-w
                worker = 1-owner if flag else owner
                cost[worker] += mass/F(rates[worker][k])
                if flag:
                    cost[owner] += mass*(d+r)
                    cost[worker] += mass*s
            cols.append((f"{'XY'[k]}{flags[0]}{flags[1]}", k, tuple(cost)))
    return cols


def run():
    results = []

    def case(label, methods, expected=None, **params):
        try:
            row = solve(methods, (ONE,)*len(methods[0][2]))
            if expected is not None:
                check(row["H"] <= expected <= row["upper"], "formula outside bounds")
        except Exception as err:
            raise RuntimeError((label, params)) from err
        results.append(dict(label=label, params=params, prediction=expected, **row))
        return row

    g = F(5)
    rank, stop = F(8, 45), F(8, 9)
    for spread in map(F, range(5)):
        a, b = g+spread, g-spread
        rates = ((a, b), (b, a))
        free = case("free", solo(rates), a, rates=rates, equal_time=g)
        check(free["z"] == (a, a), "free allocation")
        for w in ([F(1, 2), F(9, 10), F(19, 20)] if spread in (0, 4) else [F(1, 2)]):
            for tau in [ZERO, F(1, 10), rank-EPS, rank, rank+EPS, F(1, 5),
                        stop-EPS, stop, stop+EPS, ONE]:
                d, s, r = tau/4, tau/4, tau/2
                pred = 1/(w/a+(1-w)*min(1/b, 1/a+tau))
                row = case("home", home(rates, w, d, s, r), pred,
                           rates=rates, w=w, d=d, s=s, r=r, tau=tau)
                transfers(row["methods"], row["q"], row["z"], rates, w, tau)

    best = ((F(25, 4), 9), (F(15, 4), 1))
    base = case("one_best", solo(best), F(720, 121), rates=best, equal_time=g)
    check(base["z"] == (F(60, 11), F(72, 11)), "one best")
    c = (ZERO, F(4, 15))
    duplicate = case("duplicate", solo(best)+[("helpX", 0, c)],
                     base["H"], rates=best, gamma=F(15, 4), d=ZERO, s=ZERO, r=ZERO)
    check_help(best, base["T"], base["z"], c, duplicate["q"][-1])
    # One person delegates and checks, the other executes and sends results.
    # Input tuples below express charges in six-second ticks.
    charges = [(6, 10, r) for r in (0, 18, 24, 30, 36)]
    charges += [(d, 10, 24) for d in (0, 12)] + [(6, s, 24) for s in (5, 15)]
    charges += [(6, 5, 29), (6, 15, 19), (0, 0, 0), (1, 50, 2), (6, 10, 150)]
    trials = [(F(6), F(d, 600), F(s, 600), F(r, 600)) for d, s, r in charges]
    trials += [(v, F(1, 100), F(1, 60), F(1, 25))
               for v in [F(15, 4), F(5), F(25, 4)]]
    trials += [(F(6), F(1, 100), F(1, 60), F(1, 25)+sign*EPS) for sign in (-1, 1)]
    for gamma, d, s, r in trials:
        c = (d+r, s+1/gamma)
        bill = dot(c, (F(25, 4), F(15, 4)))
        args = dict(rates=best, gamma=gamma, d=d, s=s, r=r, bill=bill)
        add = ("helpX", 0, c)
        for required in (False, True):
            menu = [v for v in solo(best) if not required or v[1] == 1]+[add]
            row = case("required" if required else "optional", menu, **args)
            if required:
                cap = min(1/a for a in c if a)
                beta = 9*c[0]+c[1]
                residual = 10-beta*cap
                lo, hi = row["H"], row["upper"]
                if residual**2 >= beta*cap**2:
                    check(lo <= harmonic((cap, residual)) <= hi, "required corner")
                else:
                    # Compare to 20/(1+sqrt(beta))**2 without rounding.
                    check(20/lo-1-beta >= 0 and (20/lo-1-beta)**2 >= 4*beta
                          and max(0, 20/hi-1-beta)**2 <= 4*beta, "required interior")
                if s == F(1, 12):
                    check(bill < 1 and hi < base["H"], "compulsion reversal")
            if not required and bill < 1:
                check(row["H"] > base["upper"] and row["q"][-1] > 0, "strict entry")
            if bill > 1:
                if required:
                    check(row["upper"] < base["H"], "required loss")
                else:
                    check(row["H"] == base["H"] and row["q"][-1] == 0, "excluded")
            if bill == 1:
                tie = best, base["T"], base["z"], c
                if required and assisted_interval(*tie)[1] < base["z"][0]:
                    check(row["upper"] < base["H"], "compulsory loss at optional tie")
                else:
                    check(row["H"] == row["upper"] == base["H"], "tie")
                    check_help(*tie, row["q"][-1], required)

    # Independent delegator, executor and reviewer. At equality no positive tie.
    three = ((4, 1), (2, 1), (1, 6))
    base = case("three_solo", solo(three), F(6), rates=three)
    for d, r in [(4, 6), (5, 5), (6, 4), (5, 4), (5, 6), (4, 5), (6, 5)]:
        c = (F(d, 100), F(1, 4), F(r, 100))
        bill = dot(c, (4, 2, 6))
        row = case("three_help", solo(three)+[("helpX", 0, c)],
                   rates=three, gamma=4, d=c[0], s=ZERO, r=c[2], bill=bill)
        if bill < 1:
            check(row["H"] > base["upper"] and row["q"][-1] > 0, "three entry")
        else:
            check(row["H"] == row["upper"] == base["H"], "three solo value")
            if bill == 1:
                check_help(three, base["T"], base["z"], c, row["q"][-1])
            else:
                check(row["q"][-1] == 0, "three exclusion")

    restricted = [("helpX", 0, (F(1, 20), F(1, 4), ONE)),
                  ("helpY", 1, (F(1, 20), ONE, ONE))]
    slack = case("only_reviewed", restricted, F(1, 2), gamma=(4, 1), d=F(1, 20), r=ONE)
    check(slack["used"] == (F(1, 20), F(5, 8), ONE) and
          slack["prices"] == (0, 0, F(1, 2)), "slack budgets")
    # Independent feasibility controls for a specified load on this menu.
    loads = []
    for t in [F(1, 2), F(1, 2)+EPS]:
        used = tuple((a+b)*t for a, b in zip(restricted[0][2], restricted[1][2]))
        check((max(used) <= 1) == (t == F(1, 2)), "capacity")
        loads.append(dict(z=(t, t), used=used, feasible=max(used) <= 1))
    return dict(bits=BITS, gap_limit=GAP, perturbation=EPS, max_gap=max(
        row["gap"] for row in results), cases=results, required_loads=loads)


def encode(out):
    return (json.dumps(out, sort_keys=True, indent=2, default=str)+"\n").encode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="compare to saved file")
    args = parser.parse_args()
    out = run()
    path = Path(__file__).with_name("results.json")
    data = encode(out)
    if args.check:
        check(path.read_bytes() == data, "results.json differs")
    else:
        path.write_bytes(data)
    print(f'{len(out["cases"])} cases passed, max certified gap {float(out["max_gap"]):.3g}')
