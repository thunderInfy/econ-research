"""Independent synthetic fixed-output examples. No study files required."""
from decimal import Decimal as D, getcontext
from pathlib import Path
import json
import os

os.umask(0o077)
getcontext().prec = 100
root = Path(__file__).resolve().parent
volumes = [1, 10, 1000, 10**6, 10**12]
profiles = {"A": [1, 3], "B": [3, 1], "G": [2, 2]}
phi, v, supply = D(".2"), D(".9"), D(".25")
zero, half, one = D(0), D(".5"), D(1)
tol = D("1e-78")


def require(cond, label):
    if not cond:
        raise ArithmeticError(label)


def close(a, b):
    require(abs(a-b) <= D("1e-75") * max(one, abs(a), abs(b)), (a,b))


def production(m, level, gamma, slow):
    return (level*m*(1+m)**(gamma-1)*(phi*m/(1+m)).exp()
            * (1+(1+m).ln())**slow)


def optimum(Q, L, gamma, slow):
    # Solve for x=log(1+m) by tangent steps in log output, from below.
    x = D(".1")
    target = Q.ln() - L.ln()
    for i in range(32):
        e = (-x).exp()
        value = gamma*x + (1-e).ln() + phi*(1-e) + slow*(1+x).ln()
        slope = gamma + e/(1-e) + phi*e + slow/(1+x)
        residual = target - value
        if abs(residual) < tol:
            break
        require(residual > 0, "overshoot")
        x += residual/slope
    else:
        raise ArithmeticError("No root")
    m = x.exp()-1
    close(production(m,L,gamma,slow),Q)
    if gamma < 1:
        require(slow == 0, "peak rule")
        peak = phi/(1-gamma)-1
        if m > peak:
            return peak, production(peak,L,gamma,slow), i, residual
    return m,Q,i,residual


def solve(volume, menu, rule, case):
    Q = D(volume)
    slow = half if case == "slow" else zero
    human = supply if case == "clone" else zero
    wage = half if human else D(2)
    mix = {j: one/len(menu) if j in menu else zero for j in profiles}
    u,w = [sum(mix[j]*ab[i] for j,ab in profiles.items()) for i in range(2)]
    L = 2/(1/u+1/w)
    gamma = v if rule=="separated" else v*u*w/3
    m,q,it,res = optimum(Q,L,gamma,slow)
    copies = Q/q
    first = {j: m*f for j,f in mix.items()}
    first["A"] -= human
    first["H"] = human
    rest = {j: (copies-1)*m*f for j,f in mix.items()}
    rest["H"] = zero
    require(min(first.values())>=0 and min(rest.values())>=0 and
            human<=supply and copies>=1 and 0<q<=Q,"fit")
    close(sum(first.values()),m)
    for i,skill in enumerate([u,w]):
        close(sum(first[j]*p[i] for j,p in profiles.items())+
              human*profiles["A"][i],m*skill)
    counts = {j: first[j]+rest[j] for j in first}
    paid = counts.copy()
    paid["H"] *= wage
    cost = sum(paid.values())
    first_cost = m-(1-wage)*human
    close(cost, Q/(production(m,L,gamma,slow)/m) - (1-wage)*human)
    close(sum(counts.values()),copies*m)
    close(copies*production(m,L,gamma,slow),Q)
    shares = {j: bill/cost for j,bill in paid.items()}
    index = (q/Q)**2 + (copies-1)*(q/Q)**2
    close(index,q/Q)
    lead = ratio = None
    if gamma>1 and (slow==0 or Q>1):
        log_lead = (Q.ln()-L.ln()-phi-slow*(Q.ln()/gamma).ln())/gamma if slow else (Q.ln()-L.ln()-phi)/gamma
        lead = log_lead.exp()
        ratio = cost/lead
    return dict(Q=volume, menu=menu, rule=rule, case=case, gamma=gamma,
                L=L, slow=slow, m=m, q=q, copies=copies, I=index,
                total=sum(counts.values()), cost=cost, first=first, rest=rest,
                first_cost=first_cost, first_bill_share=first_cost/cost,
                counts=counts, paid=paid, shares=shares, lead=lead, ratio=ratio,
                steps=it, log_residual=res, substitution=production(m,L,gamma,slow)/q-1)


def run():
    rows = []
    for Q in volumes:
        for rule in ["separated","coupled"]:
            for menu in ["A","B","AB","G"]:
                rows.append(solve(Q,menu,rule,"base"))
            if Q>=10:
                rows.append(solve(Q,"AB",rule,"clone"))
        rows.append(solve(Q,"AB","coupled","slow"))
    require(len(rows)==53, "case count")
    trial = solve(10,"AB","coupled","base")
    m = 2*trial["m"]
    q = production(m,D(2),D("1.2"),zero)
    require(q>10 and 10*m/q < trial["cost"], "market control")
    require(trial["m"]/2>=half>supply and half**2==supply,"staffing control")
    controls = dict(m=m,q=q,copies=10/q,cost=10*m/q,invalid_I=q/10,
                    clone_mass=trial["m"], bad_human=half, weight=half,
                    total_human=half**2, invalid_bill=trial["cost"]-D(".125"))
    results = dict(params=dict(volumes=volumes, profiles=profiles,
                   wage=[2,half], human=[[1,1],[1,3]], rent=1, supply=supply,
                   v=v, phi=phi, precision=getcontext().prec,tolerance=tol),
                   controls=controls, rows=rows)
    (root/"independent.json").write_text(json.dumps(results,indent=2,default=str)+"\n")
    print(len(rows), "cases, max steps", max(r["steps"] for r in rows),
          "max abs substitution error", max(abs(r["substitution"]) for r in rows))
    print("control", *(format(controls[k],".12g") for k in ("m","q","copies","cost")))


if __name__ == "__main__":
    run()
