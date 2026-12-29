"""One-ray scale choices, matched paths and replication. Standard library only."""
import argparse
from dataclasses import asdict, dataclass, replace
from decimal import Decimal as Dec, getcontext, localcontext
from fractions import Fraction as Fr
from math import exp, expm1, isclose, isfinite, log, log1p, sqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
TOL = dict(root_width=2e-14, root_residual=3e-12, value=3e-11,
           derivative=2e-8, derivative_step=1e-5, match=2e-14,
           peak_abs=2e-9, tail_log_error=3.1e-13)
getcontext().prec = 50


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def close(a, b, tol="value"):
    require(isfinite(a) and isfinite(b) and isclose(a, b, rel_tol=TOL[tol],
            abs_tol=TOL[tol]), (tol, a, b))


def root(f, lo, hi, scale=1.0):
    """Increasing sign crossing only. Check the bracket and final residual."""
    left, right = f(lo), f(hi)
    require(isfinite(left) and isfinite(right) and left <= 0 <= right,
            ("bracket", lo, hi, left, right))
    for _ in range(120):
        mid = (lo + hi) / 2
        y = f(mid)
        require(isfinite(y), ("nonfinite", mid))
        if y == 0 or hi-lo <= TOL["root_width"]*max(1, mid):
            require(abs(y) <= scale*TOL["root_residual"], ("residual", mid, y))
            return mid
        if y < 0:
            lo = mid
        else:
            hi = mid
    raise ArithmeticError(("iteration limit", lo, hi))


@dataclass(frozen=True)
class Ray:
    L: float = 1.
    z: float = .94
    phi: float = .3
    p: float = 1.
    tau: float = 1.
    b: float = 0.
    d: float = 0.
    h: float = 0.
    M: float = 0.

    def evaluate(self, m):
        x, u = log1p(m), 1/(1+m)
        t = max(0., x-log1p(self.M))
        v = exp(-t)
        J = t + expm1(-2*t)/2
        adjust = self.d*(x+expm1(-x)) - self.h*J
        k = self.z + (adjust/x if m else 0.)
        D = (self.z-self.tau + self.phi*self.p*u**self.p
             + self.d*(1-u) - self.h*(1-v*v) + self.b*v*(1-v)*(3*v-1))
        B = self.L*exp(-self.phi*expm1(-self.p*x) + (self.z-self.tau)*x
                       + adjust + self.b*v*(1-v)**2)
        return dict(m=m, k=k, D=D, elasticity=1+m*u*D, B=B, F=m*B)

    def tail(self):
        # Keep the exact decimal boundary at one before conversion to float.
        gamma = sum(Dec(str(x)) for x in (1, self.z, -self.tau, self.d, -self.h))
        return dict(gamma=float(gamma),
                    A=self.L*exp(self.phi-self.d+self.h*(log1p(self.M)+.5)))


# Independent objective. Multiply the four factors at high precision.
def objective(a):
    c = decimal_parameters(a)

    def B(m):
        w = 1+m
        r = max(Dec(1), w/(1+c["M"]))
        gain = (c["phi"]*(1-w**(-c["p"]))).exp()
        coord = (w**(c["z"]+c["d"]) * (-c["d"]*m/w).exp()
                 * r**(-c["h"]) * (c["h"]*(1-1/r**2)/2).exp())
        att = (c["b"]*(r-1)**2/r**3).exp()/w**c["tau"]
        return c["L"]*gain*coord*att
    return B


def independent_peak(B, right):
    # Only on proved unimodal intervals. Tie keeps the middle third.
    lo, hi = Dec(0), Dec(str(right))
    for _ in range(105):
        a, b = (2*lo+hi)/3, (lo+2*hi)/3
        fa, fb = B(a), B(b)
        if fa <= fb:
            lo = a
        if fa >= fb:
            hi = b
    require(hi-lo < Dec("1e-12"), ("peak width", hi-lo))
    return float((lo+hi)/2)


def decimal_parameters(a):
    return {k: Dec(str(v)) for k, v in asdict(a).items()}


def slope(a, m):
    c = decimal_parameters(a)
    u = 1/(1+m)
    v = min(Dec(1), (1+c["M"])*u)
    return (c["z"]-c["tau"] + c["phi"]*c["p"]*u**c["p"]
            + c["d"]*(1-u) - c["h"]*(1-v*v)
            + c["b"]*v*(1-v)*(3*v-1))


def zero(f, lo, hi):
    """Decimal bisection for stationary points with known sign order."""
    lo, hi = Dec(lo), Dec(hi)
    require(f(lo) <= 0 <= f(hi), "stationary bracket")
    for _ in range(150):
        m = (lo+hi)/2
        y = f(m)
        if not y:
            return m
        if y < 0:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


def preference(a):
    # Only the shapes proved in the paper. No proposed optimum as input.
    c = decimal_parameters(a)
    p, phi, d, h, b, M = (c[k] for k in ("p", "phi", "d", "h", "b", "M"))
    require(p > 0 and phi > 0 and h >= 0 and b >= 0 and M >= 0, "parameters")
    start = slope(a, Dec(0))
    end = c["z"]-c["tau"]+d-h
    require(start == c["z"]-c["tau"]+phi*p, "initial slope")
    if p == 1 and not h and not b and d == phi:
        require(start == end == 0, "only flat tie tested")
        return Dec(0)  # smallest finite attainer
    decreasing = ((not b and (not d or (p == 1 and d < phi)))
                  or (p == 1 and not M and phi-d > 2*b))
    if decreasing:
        require(start > end, "strict slope order")
        if start <= 0:
            return Dec(0)
        if end >= 0:
            return None
    else:
        # Overshoot. H(v)=v*g(v), c=.95-z. Check g and the endpoints
        # of the concave H' on [.2,1]. Below .2, H<0 even though H' turns.
        require(replace(a, z=.95) == Ray(L=.9, z=.95, d=.2, M=4., h=.15, b=5/32)
                and c["z"] <= Dec(".95"), "unproved shape")
        r = Dec(".2")
        g = lambda v: (phi-d)/(1+M)+h*v+b*(1-v)*(3*v-1)
        hp = lambda v: g(v)+v*(h+b*(4-6*v))
        require(g(0) < 0 == g(r) and g(1) > 0 and min(hp(r), hp(1)) > 0
                and end <= 0 and phi > d, "overshoot shape")
        if start <= 0:
            return Dec(0)
    require(slope(a, Dec(60)) < 0, "finite peak interval")
    for exact in (Dec(4), Dec(24)):
        if slope(a, exact) == 0:
            return exact
    return zero(lambda m: -slope(a, m), 0, 60)


def log_error(a):
    # Equation (4), avoiding subtraction of large, almost equal logarithms.
    c = decimal_parameters(a)
    m = Dec("1e24")
    u = 1/(1+m)
    v = (1+c["M"])*u
    power = c["z"]-c["tau"]+c["d"]-c["h"]
    return (power*(1+1/m).ln() - c["phi"]*u**c["p"] + c["d"]*u
            - c["h"]*v*v/2 + c["b"]*v*(1-v)**2)


def point(a, m):
    c = decimal_parameters(a)
    x = (1+m).ln()
    t = max(Dec(0), x-(1+c["M"]).ln())
    k = c["z"]
    if m:
        k += (c["d"]*(x-m/(1+m))-c["h"]*(t+((-2*t).exp()-1)/2))/x
    B = objective(a)(m)
    D = slope(a, m)
    return dict(m=m, B=B, F=m*B, k=k, D=D, elasticity=1+m*D/(1+m))


def verify(a, peak):
    derived = preference(a)
    require((peak is None) == (derived is None), "wrong infinity label")
    if derived is not None:
        close(peak, float(derived))
    B = objective(a)
    if peak is not None:
        require(0 <= peak < 60, "peak beyond check interval")
        require(abs(independent_peak(B, 60)-peak) < TOL["peak_abs"], "peak mismatch")
        if peak:
            close(a.evaluate(peak)["D"], 0.)
    for m in (0, .125, .8, 1, 3, 4, 7, 12, 24, 50, 300):
        row = a.evaluate(m)
        close(row["B"], float(B(Dec(str(m)))))
        if m and m != a.M:
            step = TOL["derivative_step"]
            slope = log(a.evaluate(m*exp(step))["F"]/a.evaluate(m*exp(-step))["F"])/(2*step)
            close(slope, row["elasticity"], "derivative")
    tail = a.tail()
    residue = log_error(a)
    require(abs(residue) < Dec(str(TOL["tail_log_error"])), ("tail", a, residue))
    return dict(parameters=asdict(a), preferred=peak if peak is not None else "infinity",
                tail=tail, tail_log_error=residue, at_four=a.evaluate(4))


def market_bracket(B, Q):
    lo, hi = Dec(0), Dec(1)
    f = lambda m: m*B(m)-Q
    for _ in range(40):
        if f(hi) >= 0:
            break
        hi *= 2
    else:
        raise ArithmeticError("market bracket")
    for _ in range(140):
        if hi-lo <= Dec("5e-25"):
            break
        mid = (lo+hi)/2
        if f(mid) <= 0:
            lo = mid
        else:
            hi = mid
    # Leave space on both sides even for a root exactly on a bisection point.
    lo -= Dec("1e-25")
    hi += Dec("1e-25")
    left, right = f(lo), f(hi)
    require(0 < lo < hi and hi-lo < Dec("1e-24") and
            -Q*Dec("1e-23") < left < 0 < right < Q*Dec("1e-23"), "market sides")
    return dict(lower=lo, upper=hi, residual_lower=left, residual_upper=right)


def constrained(a, Q, staff=None):
    Q = Dec(Q)
    require(Q > 0 and (staff is None or staff > 0), "positive inputs")
    B = objective(a)
    top = preference(a)
    bound = min((Dec(t) for t in (staff, top) if t is not None), default=None)
    require(bound != 0, "atomistic corner has no complete weight")
    binding = bound is None or bound*B(bound) >= Q
    if binding:
        bracket = market_bracket(B, Q)
        m = bracket["lower"]
        exact = dict(F=Q, weight=1, index=1)
    else:
        m, bracket, exact = bound, None, None
    out = point(a, m)
    q = out["F"]
    require(0 < q <= Q and (bound is None or m <= bound), "complete feasibility")
    weight = Q/q
    index = weight*(q/Q)**2
    require(weight >= 1 and 0 <= index <= 1, "replication")
    out.update(Q=Q, staff=staff, bracket=bracket, exact_binding=exact,
               weight=weight, index=index)
    if staff is None:
        out.update(cost=weight*m)
    else:
        # Conditional controls at the fixed half-human mix.
        out.update(humans_if_repeated=weight*m/2,
                   repetition_feasible=weight*m/2 <= 2)
    return out


def validate(data):
    """Re-read JSON numbers as Decimal. Never relax feasibility with a tolerance."""
    with localcontext() as ctx:
        ctx.prec = 80
        mix = data["fixed_mix"]
        share, supply = mix["human_share"], mix["supply"]
        require(share == Dec(".5") and supply == 2, "fixed mix")
        for controls, rows in ((True, data["variations"]), (False, data["paths"]["worlds"])):
            for name, row in rows.items():
                a = Ray(**row["parameters"])
                B = objective(a)
                for w in row["choices"]:
                    m, Q = w["m"], w["Q"]
                    q = m*B(m)
                    weight = Q/q
                    I = weight*(q/Q)**2
                    require(0 < q <= Q and 0 < w["F"] <= Q and weight >= 1
                            and w["weight"] >= 1 and 0 <= I <= 1 and 0 <= w["index"] <= 1
                            and 0 <= w["weight"]*(w["F"]/Q)**2 <= 1,
                            ("serialized feasibility", name, Q))
                    def check(actual, expected):
                        require(abs(actual-expected) < Dec("1e-43")*max(1, abs(expected)),
                                (name, Q, actual, expected))
                    for key, value in dict(F=q, B=B(m), weight=weight, index=I).items():
                        check(w[key], value)
                    if controls:
                        require(w["staff"] == supply/share and share*m <= supply, "staff")
                        use = share*m*weight
                        check(w["humans_if_repeated"], use)
                        require(w["repetition_feasible"] is (use <= supply)
                                and (use <= supply) == (Q == 3), "aggregate staffing")
                    else:
                        require(w["staff"] is None, "unlimited")
                        check(w["cost"], m*weight)
                    br = w["bracket"]
                    if br is None:
                        require(w["exact_binding"] is None, "false identity")
                        continue
                    hi = br["upper"]
                    right = hi*B(hi)-Q
                    require(m == br["lower"] and 0 < hi-m < Dec("1e-24")
                            and -Q*Dec("1e-23") < q-Q < 0 < right < Q*Dec("1e-23")
                            and w["F"] < Q and w["index"] < 1 < w["weight"]
                            and br["residual_lower"] < 0 < br["residual_upper"]
                            and w["exact_binding"] == dict(F=Q, weight=1, index=1),
                            "serialized bracket")
                    check(br["residual_lower"], q-Q)
                    check(br["residual_upper"], right)


def nesting():
    # Example 1 including the geometric case, asymmetric means, and all D.1 corners.
    cases = []
    for rho in (-1., 0., .5):
        L = sqrt(6) if not rho else ((2**rho+3**rho)/2)**(1/rho)
        for z in (.6, .7, .94, 1., 1.07):
            a = Ray(L=L, z=z)
            peak = 0 if z <= .7 else (a.phi/(1-z)-1 if z < 1 else None)
            row = verify(a, peak)
            for m in (0, .01, 1, 4, 25, 1000):
                direct = L*(1+m)**(z-1)*exp(.3*m/(1+m))
                close(a.evaluate(m)["B"], direct, "match")
                close(a.evaluate(m)["F"], m*direct, "match")
            if peak:
                close(log(a.evaluate(peak)["B"]/L), .3-(1-z)+(1-z)*log((1-z)/.3))
            row.update(rho=rho, means=[2, 3])
            cases.append(row)
    e = Ray(L=5, z=.75, phi=1.75)
    for m in (0, 1, 6, 30):
        close(e.evaluate(m)["B"], 5*(1+m)**(-.25)*exp(1.75*m/(1+m)), "match")
    close(e.evaluate(6)["B"]/5, exp(1.5)*7**(-.25))
    return cases+[dict(verify(e, 6.), rho=-1, means=[5, 5])]


def comparisons():
    a = Ray()
    # Closed forms except the attention perturbation (unique polynomial root).
    cases = dict(reference=(a, 4.), slower=(replace(a, p=.5), 5.25),
                 faster=(replace(a, p=2.), sqrt(10)-1),
                 relief=(replace(a, b=.1), root(lambda m:
                         .06-.2/(1+m)-.4/(1+m)**2+.3/(1+m)**3, 0, 4)),
                 mild=(replace(a, tau=.95), 29.), steep=(replace(a, tau=1.05), .3/.11-1),
                 improve=(replace(a, d=.2), None), decline=(replace(a, d=-.1), 1.5))
    results = {}
    for label, (ray, peak) in cases.items():
        require(sum(x != y for x, y in zip(asdict(a).values(), asdict(ray).values()))
                == int(label != "reference"), "control")
        results[label] = verify(ray, peak)
        results[label]["choices"] = [constrained(ray, Q, 4.) for Q in (3, 10)]
    return results


def paths():
    # Rational checks for the critical overshoot, independent of floating point.
    w, b = Fr(1, 5), Fr(5, 32)
    require(Fr(2, 100)+Fr(15, 100)*w+b*(1-w)*(3*w-1) == 0, "critical root")
    require(-Fr(2, 100)*w-Fr(75, 1000)*w*w+b*w*(1-w)**2 == Fr(13, 1000),
            "critical excess")
    require(Fr(32, 100)-2*b == Fr(75, 10000), "join slope")
    a = Ray(L=.9, z=.95, d=.2, M=4.)
    sub = replace(a, h=.25)
    v = (sqrt(.02**2+.1)-.02)/.5
    cases = dict(rise=(a, None), reverse=(sub, 5/v-1),
                 ceiling=(replace(a, h=.15), None),
                 overshoot=(replace(a, h=.15, b=5/32), 24.))
    results = {}
    cross = root(lambda m: a.evaluate(m)["k"]-1, 0., 4.)
    back = root(lambda m: 1-sub.evaluate(m)["k"], 4., 1000.)
    require(cross < 4 < 5/v-1 < back, "crossing order")
    require(sub.evaluate(5/v-1)["k"] > 1, "coordination at peak")
    samples = sorted([expm1(log(10001)*i/240) for i in range(241)] + [4., 10., 24., 5/v-1])
    for name, (ray, peak) in cases.items():
        row = verify(ray, peak)
        for i in range(101):
            require(ray.evaluate(i/25) == a.evaluate(i/25), "prefix")
        row["choices"] = []
        for Q in (3, 10, 100, 10000):
            out = constrained(ray, Q)
            qstar = ray.evaluate(peak)["F"] if peak is not None else None
            close(float(out["index"]), min(1., qstar/Q) if qstar else 1.)
            close(float(out["cost"]), Q/float(out["B"]))
            row["choices"].append(out)
        row["curve"] = [ray.evaluate(m) for m in samples]
        if peak:
            row["peak"] = ray.evaluate(peak)
        results[name] = row
    require(a.evaluate(cross/2)["elasticity"] > 1 and a.evaluate(4)["elasticity"] > 1,
            "local returns around coordination crossing")
    close(results["overshoot"]["peak"]["B"], a.L*exp(.1+.15*(log(5)+.5)+.013))
    outside = replace(cases["overshoot"][0], z=.951)
    def polynomial(m):
        v = 5/(1+m)
        return Dec(".001")+v*(Dec("-.13625")+v*(Dec(".775")-Dec(".46875")*v))
    low = zero(lambda m: -polynomial(m), 4, 49)
    high = zero(polynomial, 49, 10000)
    require(max(abs(slope(outside, t)) for t in (low, high)) < Dec("1e-40")
            and point(outside, low)["B"] > point(outside, Dec(49))["B"]
            > point(outside, high)["B"] and outside.tail()["gamma"] > 1, "outside shape")
    require(results["overshoot"]["tail"] == results["ceiling"]["tail"]
            and results["ceiling"]["tail"]["gamma"] == 1, "boundary")
    return dict(up=cross, down=back, common_Q=a.evaluate(4)["F"], worlds=results,
                outside=dict(parameters=asdict(outside), local_max=point(outside, low),
                             local_min=point(outside, high)))


def plot(data):
    # First three panels use log(1+m). Zoom into the two critical paths below.
    colors = ["#005f73", "#b43b16", "#43359b", "#b67500"]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="1225">',
           '<rect width="100%" height="100%" fill="white"/>',
           '<g font-family="sans-serif" font-size="15" fill="#172b34">']
    def X(m):
        return 80+800*log1p(m)/log(10001)
    for i, (label, color) in enumerate(zip(data["worlds"], colors)):
        svg.append(f'<text x="{110+195*i}" y="29" fill="{color}">{label}</text>')
    for key, bottom, lower, upper, ticks, title in (
        ("k", 288, .9, 1.2, [.9, .95, 1, 1.05, 1.1, 1.15], "Effective coordination. Ceiling and overshoot coincide."),
        ("B", 575, .55, 4.2, [1, 1.5, 2, 3, 4], "Output per paid input"),
        ("elasticity", 861, .86, 1.22, [.9, 1, 1.1, 1.2], "Local output elasticity"),
        ("B", 1148, 1.30, 1.39, [1.31, 1.33, 1.35, 1.37, 1.39], "Output per input at exponent one. Gray line marks the common limit.")):
        zoom = bottom == 1148
        if zoom:
            def X(m):
                return 80+800*log((1+m)/11)/log(10001/11)
        def Y(y):
            return bottom-214*(y-lower)/(upper-lower)
        svg.append(f'<text x="80" y="{bottom-225}">{title}</text>')
        for tick in ticks:
            svg.append(f'<path d="M80 {Y(tick)}h800" stroke="#b6c8cc"/>')
            svg.append(f'<text x="40" y="{Y(tick)+5}">{tick}</text>')
        if zoom:
            limit = data["worlds"]["ceiling"]["tail"]["A"]
            svg.append(f'<path d="M80 {Y(limit)}h800" stroke="#545454"/>')
        for m in ((10, 24, 100, 1000, 10000) if zoom else (0, 1, 4, 10, 24, 100, 1000, 10000)):
            svg.append(f'<text x="{X(m)}" text-anchor="middle" y="{bottom+18}">{m}</text>')
        for m in (() if zoom else (data["up"], 4)):
            svg.append(f'<path d="M{X(m)} {bottom}v-214" stroke="#555" stroke-dasharray="3 4"/>')
        for i, (row, color) in enumerate(zip(data["worlds"].values(), colors)):
            if zoom and i < 2:
                continue
            pts = " ".join(f'{X(r["m"]):.3f},{Y(r[key]):.3f}' for r in row["curve"] if not zoom or r["m"] >= 10)
            dash = ' stroke-dasharray="6 4"' if i == 3 else ''
            svg.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.5"{dash}/>')
            if "peak" in row and key != "k":
                r = row["peak"]
                svg.append(f'<circle cx="{X(r["m"])}" cy="{Y(r[key])}" r="4" fill="{color}"/>')
    svg.append('<text x="80" y="1204">Team size on log(1 + m) axis. Vertical lines mark the first crossing of k = 1 and the last common size.</text></g></svg>')
    return "\n".join(svg)+"\n"


def logarithmic():
    rows = []
    for sign in (-1, 1):
        def B(m):
            return exp(.3*m/(1+m))*(1+log1p(m))**(sign*.1)
        peak = root(lambda m: .1*(1+m)-.3*(1+log1p(m)), 0, 20) if sign < 0 else None
        # At z=1, (1+x)D = .3(1+x)exp(-x)+t decreases strictly
        # for x>0. Check both endpoint signs and the proposed classification.
        t = Dec(sign)/10
        require(Dec(".3")+t > 0 and (peak is None) == (t >= 0), "log signs")
        if peak:
            close(.3/(1+peak)-.1/(1+log1p(peak)), 0)
            require(B(peak) > max(B(0), B(4), B(10), B(100)), "log correction")
        rows.append(dict(L=1, phi=.3, z=1, tau=1, log_power=sign*.1,
                         preferred=peak if peak else "infinity",
                         samples=[dict(m=m, B=B(m)) for m in (0, 4, 10, 100, 1e24)]))
    return rows


def encode(value, depth=0):
    # JSON number tokens without passing Decimal through binary floats.
    if isinstance(value, Dec):
        require(value.is_finite(), "nonfinite decimal")
        return str(value)
    if isinstance(value, (dict, list)):
        left, right = ("{", "}") if isinstance(value, dict) else ("[", "]")
        items = ([json.dumps(k)+": "+encode(v, depth+1) for k,v in value.items()]
                 if isinstance(value, dict) else [encode(v, depth+1) for v in value])
        pad = chr(10)+" "*depth
        return left+pad+" "+(","+pad+" ").join(items)+pad+right
    return json.dumps(value, allow_nan=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="regenerate instead of checking saved files")
    args = parser.parse_args()
    try:
        root(lambda m: m+1, 0., 1.)
    except ArithmeticError as exc:
        require(exc.args[0][0] == "bracket", "wrong failure")
    else:
        raise ArithmeticError("missed invalid bracket")
    data = dict(tolerances=TOL, decimal_digits=getcontext().prec, tail_check_m=1e24,
                fixed_mix=dict(rho=-1, human_share=.5, supply=2, zH=.95, zM=.93, skills=[1, 1]),
                market=dict(box=[.5, .95], rho=-1, rent=1, reservation=2, human_supply=2, zH=.9, zM=.95,
                            skills=[.9, .9]), nesting=nesting(), variations=comparisons(), paths=paths(),
                logarithmic=logarithmic())
    files = {"results.json": encode(data)+"\n",
             "paths.svg": plot(data["paths"])}
    validate(json.loads(files["results.json"], parse_float=Dec, parse_int=Dec))
    for file, body in files.items():
        path = HERE/file
        if args.write:
            path.write_text(body, encoding="utf-8")
        else:
            require(path.read_text(encoding="utf-8") == body, ("stale", file))
    print("Passed 16 nesting cases, 8 controlled rays, 4 paths, shape and log checks.")
    print("Wrote both outputs." if args.write else "Both saved outputs match.")


if __name__ == "__main__":
    main()
