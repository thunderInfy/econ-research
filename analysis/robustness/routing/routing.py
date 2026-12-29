"""Eight-site routing calculation. Run with Python 3.10+ and assertions enabled."""
import json
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")
getcontext().prec = 56
B, T = 80, 4  # jobs and delivery hours
g0 = F("1.587401051968199474751705639272")
g1 = g0 + F(1, 10**30)
assert g0**3 < 4 < g1**3
g = D(4) ** (D(1)/3)


def library(u, a=g):
    x = a*u
    return (x+u*u-2)/2, B*(1/x**2+1/u)/2


def incidence(e, s, rotation):
    # Rows are (multiplicity, output share, outside flags' origin mass
    # in units of all flags). First row is the designated site or its peer.
    return [(1, s, (1-s)/7 if rotation else 1-s),
            (7, (1-s)/7, (1-(1-s)/7)/7 if rotation else s/7)]


def staffing(t, e, s, rotation):
    total = deriv = 0
    for sites, share, incoming in incidence(e, s, rotation):
        w = share+e*incoming
        slack = 1-t*w
        if slack <= 0:
            return None, None
        total += sites*(1+(T+t)*share)/slack
        deriv += sites*(share+(1+T*share)*w)/slack**2
    return total, deriv


def best_share(t, e):
    k, L = (1-e)*t, T+t
    A, R = 1-e*t, 8-(1+e)*t
    if min(A, R) <= 0:
        return None
    a, b = (k+L*A).sqrt(), (k+L*(1-e*t/7)).sqrt()
    return max(D(0), (A-R*a/(a+7*b))/k)


def solve(e, mode):
    lo, hi = D(1), D(100)
    for _ in range(155):
        u = (lo+hi)/2
        _, t = library(u)
        s = best_share(t, e) if mode == "free" else D(1)/8
        slope = None if s is None else staffing(t, e, s, mode == "uniform")[1]
        if slope is None or slope > 2*u**3/B:
            lo = u
        else:
            hi = u
    assert abs(slope - 2*u**3/B) < D("1e-39")
    return u, s


def bill(u, e, s, rotation=False):
    z, t = library(u)
    rows = []
    for count, f, w in incidence(e, s, rotation):
        slack = 1-t*(f+e*w)
        rows.append(dict(count=count, jobs_each=B*f, incoming_each=2*e*t*w,
                         slack_each=slack, staff_each=(1+(T+t)*f)/slack if slack>0 else None))
    valid = min(r["slack_each"] for r in rows) > 0
    out = dict(z=z, z_strong=(g*u-1)/2, z_weak=(u*u-1)/2, h=t/B, processing=t,
               exceptions=2*t, flags=2*e*t, outside_deliveries=2*e*t,
               flag_receipts_including_source=4*e*t, all_receipts=2*t*(1+e),
               setup=8, delivery=T, sites=rows, positive_slack=valid,
               positive_loads=0<s<1, largest_site=max(s,(1-s)/7), largest_owner=1)
    if valid:
        n = sum(r["count"]*r["staff_each"] for r in rows)
        local = sum(r["count"]*r["staff_each"]*r["jobs_each"] for r in rows)*t/B
        outside = sum(r["count"]*r["staff_each"]*r["incoming_each"]/2 for r in rows)
        assert abs(n-8-T-t-local-outside) < D("1e-48")
        out.update(staff=n, local_review=local, outside_review=outside,
                   review=local+outside, paid=z+n, overhead=z+n-T)
    return out


# Exact verification. Polynomials in processing hours t, low coefficient first.
class Poly:
    def __init__(self, *coeff):
        self.c = list(map(F, coeff))

    def __add__(self, other):
        b = other.c if isinstance(other, Poly) else [other]
        r = [F(0)]*max(len(self.c), len(b))
        for v in (self.c, b):
            for i, x in enumerate(v):
                r[i] += x
        return Poly(*r)

    __radd__ = __add__

    def __mul__(self, other):
        b = other.c if isinstance(other, Poly) else [other]
        r = [F(0)]*(len(self.c)+len(b)-1)
        for i, x in enumerate(self.c):
            for j, y in enumerate(b):
                r[i+j] += x*y
        return Poly(*r)

    __rmul__ = __mul__

    def __sub__(self, other):
        return self + other*(-1)

    def __rsub__(self, other):
        return other + self*(-1)

    def interval_coefficients(self, end):
        n = len(self.c)-1
        a = [v*end**i/comb(n,i) for i,v in enumerate(self.c)]
        return [sum(a[j]*comb(i,j) for j in range(i+1)) for i in range(n+1)]


def halves(row):
    left, right = [], []
    while row:
        left.append(row[0])
        right.append(row[-1])
        row = [(x+y)/2 for x,y in zip(row,row[1:])]
    return left, right[::-1]


def nonnegative_any(rows, depth=0):
    # On each piece at least one entire polynomial is nonnegative.
    if any(min(row)>=0 for row in rows):
        return 1
    assert depth < 80
    return sum(nonnegative_any(piece, depth+1) for piece in zip(*(halves(r) for r in rows)))


def certificate(u, e, s, mode):
    # A rational feasible upper trial, including a tiny positive hub if needed.
    u, e, s = F(u), F(e), F(s)
    z, t0 = library(u, g0)
    trial_s = s or F(1,10**16)
    cost = z + staffing(t0, e, trial_s, mode == "uniform")[0]
    floor = cost - F(1,10**10)
    # Lower bound z + p t by separate minima over the two tasks.
    p = 2*u**3/B
    dual = z+p*library(u, g1)[1]
    t = Poly(0,1)
    need = floor-dual+p*t
    L = T+t
    if mode == "free" and e == F(1,10):
        k, A, R = t*(1-e), 1-t*e, 8-t*(1+e)
        a, b = k+L*A, k+L*(1-t*(e/7))
        diff = R*(k*need+8*L)-a-49*b
        tests = [diff*(-1), 196*a*b-diff*diff]
        end = 8/(1+e)
    else:
        if mode == "free":
            assert e == F(1,4) and s == 0
        (_, f, w), (_, j, v) = incidence(e, s, mode=="uniform")
        r, l = f+e*w, j+e*v
        dh, dl = 1-t*r, 1-t*l
        tests = [(1+L*f)*dl+7*(1+L*j)*dh-need*dh*dl]
        end = 1/max(r,l)
    leaves = nonnegative_any([a.interval_coefficients(end) for a in tests])
    return dict(lower_1e12=floor*10**12//1, upper_1e12=-(-cost*10**12//1),
                pieces=leaves, trial_hub_share=float(trial_s))


def experiment(e):
    sol = {m:solve(e,m) for m in ("uniform","equal","free")}
    U, E, R = [bill(u,e,s,m=="uniform") for m,(u,s) in sol.items()]
    at_U = bill(sol["uniform"][0], e, D(1)/8)
    at_E = bill(sol["equal"][0],e,D(1)/8,True)
    out = dict(epsilon=e, uniform=U, designated_equal=E, designated_relaxed=R,
               designated_equal_at_uniform_depth=at_U, uniform_at_designated_equal_depth=at_E,
               equal_premium=E["paid"]-U["paid"], relaxed_gap=R["paid"]-U["paid"],
               certificates={m:certificate(u,e,s,m) for m,(u,s) in sol.items()})
    assert all(a["positive_slack"] for a in (U,E,R,at_E))
    assert at_U["outside_deliveries"] == U["outside_deliveries"]
    assert abs(out["equal_premium"]-(E["z"]-U["z"]+E["processing"]-U["processing"]
               +E["review"]-U["review"])) < D("1e-48")
    for m, a in zip(sol, (U,E,R)):
        cert = out["certificates"][m]
        assert cert["lower_1e12"] <= a["paid"]*10**12 <= cert["upper_1e12"]
    if at_U["positive_slack"]:
        u = sol["uniform"][0]
        fixed = bill(u,e,best_share(U["processing"],e))
        out["designated_relaxed_at_uniform_depth"] = fixed
        assert fixed["paid"] < U["paid"] < E["paid"] < at_U["paid"]
        out.update(incidence=at_U["paid"]-U["paid"], adjustment=E["paid"]-at_U["paid"])
    else:
        assert 1-e*U["processing"] < 0 and R["sites"][0]["jobs_each"] == 0
        out["positive_approach"] = bill(sol["free"][0],e,D("1e-6"))
        out.update(incidence=E["paid"]-at_E["paid"], adjustment=at_E["paid"]-U["paid"])
    return out


# Recompute the printed examples independently with Decimal.
def firm(B, n, tau, beta, method):
    e = D(".01")
    r = (1-e+e*D(n)**beta)/n
    multiplier = D(100 if method=="imitate" else 1)
    ratio = multiplier**(D(1)/3)
    rhs = 2*B*(1+r*(n+tau*B))

    def values(x):
        if method=="pure":
            u = max(D(1),x/g)
            return (x+u*u-2)/2, (x**(-2)+1/u)/2
        v = max(D(1),x/ratio)
        return (x-1+multiplier*(v-1))/2, (x**(-2)+v**(-2))/2

    def enough(x):
        slack = 1-r*B*values(x)[1]
        return slack>0 and x**3*slack**2 >= rhs

    lo = hi = D(1)
    if not enough(lo):
        while not enough(hi):
            hi *= 2
        for _ in range(136):
            mid = (lo+hi)/2
            if enough(mid):
                hi = mid
            else:
                lo = mid
    z,h = values(hi)
    t = B*h
    slack = 1-r*t
    staff = (n+tau*B+t)/slack
    return dict(count=n, hours=z+staff, z=z, staff=staff, h=h, processing=t,
                local=staff*t/n, outside=staff*t*(r-D(1)/n), staff_each=staff/n,
                elasticity=(z+staff)*slack**2/(B*(tau+2*h)) if n==1 else None)


def local_audit():
    def best(Q,tau):
        def trial(n):
            return firm(D(Q),n,tau,D(0),"mixed")
        # Enumerate all counts up to an achievable overhead.
        limit = int(trial(1)["hours"]-tau*Q)
        candidates = [trial(i) for i in range(1,limit+1)]
        return candidates[0], min(candidates,key=lambda a:a["hours"]), min(
            candidates[1::2],key=lambda a:a["hours"])

    records = []
    for Q,rate in [(1000,".05"),(2000,".05"),(2000,"0"),(2000,".01")]:
        tau = D(rate)
        one, free, even = best(Q,tau)
        _, half, _ = best(Q//2,tau)
        gap = 2*half["hours"]-free["hours"]
        records.append(dict(jobs=Q,tau=tau,integrated=one,unrestricted_count=free,
                            open_equal_split=even,internal_each=half,
                            internal_total=2*half["hours"], extra_hours=gap,
                            extra_percent=100*gap/free["hours"],
                            open_extra=even["hours"]-free["hours"]))
    return records


def switch():
    def pair(q):
        return [firm(q,1,D(".05"),D(0),m) for m in ("pure","imitate","mixed")]
    def comparison(q):
        a,b,c = pair(q)
        return dict(q=q,native=a,imitated=b,mixed=c,
                    ratio=min(a["hours"],b["hours"])/c["hours"])
    lo, hi = D(30), D(31)
    for _ in range(95):
        q = (lo+hi)/2
        a,b,_ = pair(q)
        if a["hours"] < b["hours"]:
            lo = q
        else:
            hi = q
    assert abs(a["hours"]-b["hours"]) < D("1e-24")
    return [comparison(q) for q in (D(30),q,D(1000))]


def split(Q,beta,method="pure"):
    def best(load):
        cache = {}
        def cost(n):
            if n not in cache:
                cache[n] = firm(load,n,D(".05"),beta,method)
            return cache[n]["hours"]
        left, right = 1, 2
        while cost(right)>cost(2*right):
            right *= 2
        right *= 2
        while left < right:
            mid = (left+right)//2
            if cost(mid+1)>cost(mid):
                right = mid
            else:
                left = mid+1
        assert left>1 and cost(left)<min(cost(left+1),cost(left-1))
        return cache[left]
    whole,half = best(Q),best(Q/2)
    delta = {k:2*half[k]-whole[k] for k in ("z","outside","hours")}
    delta.update(rest=delta["hours"]-delta["z"]-delta["outside"],
                 percent=100*delta["hours"]/whole["hours"])
    return dict(Q=str(Q),beta=beta,method=method,whole=whole,half=half,change=delta)


def rotation_audit():
    labels = [split(D(5000),D(1),m) for m in ("pure","mixed")]
    labels += [split(D(q),D(beta)) for q,beta in (
        (5000,".75"),(50000,".5"),(50000,".75"),(50000,"1"),(500000,".75"))]
    signs = []
    for a,b,beta in [("52559.9","52560.1",".75"),
                     ("2643058965.33767332","2643058965.33767333",".51")]:
        low,high = [split(D(q),D(beta)) for q in (a,b)]
        assert low["change"]["hours"]>0>high["change"]["hours"]
        signs.extend([low,high])
    return dict(figure2=labels,sign_checks=signs)


if __name__=="__main__":
    report = dict(inputs=dict(jobs=B,delivery_tau=T/B,sites=8,owners=1,beta="1/3",
                              access="internal",technology="pure native"),
                  matched=[experiment(D(e)) for e in (".1",".25")],
                  manuscript=dict(local=local_audit(),imitation=switch(),**rotation_audit()))
    print(json.dumps(report, default=float, indent=2, sort_keys=True, allow_nan=False))
