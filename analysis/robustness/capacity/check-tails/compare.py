"""Read only the saved JSON, after verify.py. No imported study code."""
import json
import os
import runpy
import math
from decimal import Decimal as D, getcontext, ROUND_CEILING
from pathlib import Path
from hashlib import sha256

os.umask(0o077)
getcontext().prec=100
root=Path(__file__).resolve().parent
audit = runpy.run_path(str(root/"audit.py"))
read = audit["read"]
require = audit["require"]
file = root.parent/"tails"/"optimum24.json"
plan_file = file.with_name("results.json")
old = root.parent/"provenance"
saved = read(file)
original = read(old/"tails"/"results.json")
ours = read(root/"independent.json")
require(sha256((root/"independent.json").read_bytes()).hexdigest() ==
        "309d4c775750ba23cbad3dc2550a118a81e41f2c950c71ccbd674bd5f9371b78",
        "independent results differ from original")
require(sha256((old/"tails"/"results.json").read_bytes()).hexdigest() ==
        "8da910ccb960c489fe19a678e996d5adb3e56af8ddaacf3669c6af1de66e1cf7",
        "invalid provenance")
failures=[]
columns={}
records=[]
checks=[]
floats=[]
ceil_residual=[]
oversized=[]
count=0

def check(ok, key):
    if not ok:
        failures.append(key)

def dec(x):
    if isinstance(x,dict):
        return {k:dec(v) for k,v in x.items()}
    if isinstance(x,str) and x and x[0] in "0123456789-":
        return D(x)
    return x

def compare(key, ref, actual, diffs):
    global count
    if type(ref) is dict:
        check(set(ref)==set(actual),key+" keys")
        for k,v in ref.items():
            compare(key+"."+k,v,actual[k],diffs)
    elif isinstance(ref,D):
        count+=1
        got=audit["number"](actual)
        expected=D(format(ref,".24g"))
        check(expected==got, (key,expected,got))
        diff=got-ref
        err=abs(diff/ref) if ref else abs(diff)
        diffs[key]=diff
        columns[key]=max(columns.get(key,0),err)
    else:
        check(type(ref) is type(actual) and ref==actual,(key,ref,actual))

params=ours["params"]
number_phi = D(params["phi"])
settings=dict(alternate_human="A", alternate_wage="0.5", base_human=[1,1],
              base_wage=2, coordination="0.9", float_steps=100,
              float_tolerance=D("2e-13"), human_supply="0.25", max_steps=240,
              phi="0.2", precision=60,profiles=params["profiles"], rents=[1]*3,
              tolerance="1E-38",volumes=params["volumes"])
check(dict(settings,tolerance="1e-38")==saved["settings"],"settings")
check(set(saved)=={"settings","rows","forbidden_controls"},"top level")
index = audit["indexed"](saved["rows"], audit["key"])
rows={}
for raw in ours["rows"]:
    r=dec(raw)
    key=(r["Q"],r["menu"],r["rule"],r["case"])
    require(key not in rows, "duplicate reference key")
    rows[key]=r
    actual=index.pop(key).copy()
    Q,menu,scale,case=key
    weight=r["copies"]
    m,q,C,g,L,k=[r[i] for i in ["m","q","cost","gamma","L","slow"]]
    # The decimal bisection in tails/experiment.py halves the initial width each time.
    # Derive the stopping iteration from the independent root.
    steps=0
    if q==Q:
        start=number_phi/(1-g)-1 if g<1 else D(Q)
        steps=int((8*start/(m*D("1e-38"))).ln()/D(2).ln())+1
        width=start/2**steps
        upper=width*(m/width).to_integral_value(rounding=ROUND_CEILING)
        check(width<=D("1e-38")*(upper-width)/8 and
              width*2>D("1e-38")*(upper+width)/8,("stopping",key))
        value=L*upper*(1+upper)**(g-1)*(number_phi*upper/(1+upper)).exp()*(1+(1+upper).ln())**k
        ceil_residual.append(value/q-1)
        check(0<=value/q-1<=D("1e-38"),("upper",key))
        serialized=D(actual["m"])
        rounded_q=L*serialized*(1+serialized)**(g-1)*(number_phi*serialized/(1+serialized)).exp()*(1+(1+serialized).ln())**k
        if rounded_q>Q:
            oversized.append((key,rounded_q/Q-1))
    expected=dict(Q=Q,menu=menu,scale=scale,cheap_A=case=="clone",
        log_power=k,level=L,gamma=g,m=m,q=q,copies=weight,I=r["I"],
        capacity_share=q/Q,input=r["total"],human=r["counts"]["H"],C=C,
        unit_cost=C/Q,human_bill_share=r["shares"]["H"],
        AI_bill_share=sum(r["shares"][j] for j in menu),
        model_bill_shares={j:r["shares"][j] for j in menu},
        first_copy_cost_share=r["first_bill_share"],first_copy_weight=D(1),
        remaining_AI_only_weight=weight-1,steps=steps)
    if g>1:
        expected["C_over_leading"]=r["ratio"]
    # Replicate only the two specified binary64 diagnostics at our own mass.
    t=float(m)
    f=float(L)*t*(1+t)**(float(g)-1)*math.exp(float(number_phi)*t/(1+t))*(1+math.log1p(t))**float(k)
    offset=math.log(Q/float(L))
    y=offset
    for j in range(100):
        a=math.exp(y)
        b=math.log1p(a)
        y=offset-(float(g)-1)*b-float(number_phi)*a/(1+a)-float(k)*math.log1p(b)
        if g<1:
            y=min(math.log(float(number_phi/(1-g)-1)),y)
    errors=[abs(f/float(q)-1),abs(math.exp(y)/t-1)]
    recorded=[float(actual.pop(s)) for s in ("float_relative_residual","float_mass_error")]
    check(max(errors+recorded)<=2e-13 and errors==recorded, ("diagnostics",key,errors,recorded))
    floats.append(errors)
    diffs={}
    compare("row",expected,actual,diffs)
    records.append(dict(key=key,steps=steps,errors=errors,saved_minus_independent=diffs))
check(not index,"coverage")
x=dec(ours["controls"])
control=dict(Q=10,menu="AB",scale="coupled",m=x["m"],q=x["q"],
             weight=x["copies"],weighted_cost=x["cost"],feasible_min=x["clone_mass"],
             staffing_example=dict(m=x["clone_mass"],q=D(10),weight=x["weight"],
             human_per_copy=x["bad_human"],aggregate_human=x["total_human"],AI_only_weight=1-x["weight"]))
cdiff={}
compare("control",control,saved["forbidden_controls"],cdiff)

def printed(label, val, printed_value):
    n=len(printed_value.split(".")[1]) if "." in printed_value else 0
    result=format(val,"."+str(n)+"f")
    check(result==printed_value, (label, result, printed_value))
    checks.append([label,val,result,printed_value])

def print_checks(rows, x):
    table=[
        (10,"A","separated","1.54674 6.46520 6.46520 0.154674"),
        (10,"AB","separated","2.06232 4.84890 4.84890 0.206232"),
        (10,"AB","coupled","10 1 3.21860 1"),
        (1000,"A","separated","1.54674 646.52049 646.52049 0.001547"),
        (1000,"AB","separated","2.06232 484.89037 484.89037 0.002062"),
        (1000,"AB","coupled","1000 1 150.23035 1")]
    for Q,menu,rule,entries in table:
        for (n,name,scale,case),r in rows.items():
            if n==Q and case=="base" and ((menu=="A" and name in ("A","B")) or
                                       (menu=="AB" and name in ("AB","G") and scale==rule)):
                for k,s in zip(["q","copies","cost","I"],entries.split()):
                    printed([Q,name,scale,k],r[k],s)
    for name,s in zip(["q","copies","cost"],["22.86592","0.437332","2.81519"]):
        printed("oversize "+name,x[name],s)
    r=rows[10,"AB","separated","clone"]
    printed("first output %",100*r["q"]/10,"20.62")
    printed("first cost %",100*r["first_bill_share"],"18.52")
    printed("human % sep",100*r["shares"]["H"],"2.65")
    printed("human % cpl",100*rows[10,"AB","coupled","clone"]["shares"]["H"],"4.04")
    printed("slow cost",rows[1000,"AB","coupled","slow"]["cost"],"74.81805")
    for Q,s in [(1000,"1.03271"),(10**12,"1.01929")]:
        printed("slow ratio "+str(Q),rows[Q,"AB","coupled","slow"]["ratio"],s)

print_checks(rows,x)
require(count == 1006 and len(checks) == 74 and len(floats) == 53, "comparison counts")
maxes=list(map(max,zip(*floats)))
check(maxes[0]<=9.9921e-16 and maxes[1]<=3.5528e-15,"README maxima")
summary=dict(rows=len(records), decimal_checks=count,printed_checks=len(checks),
             max_relative=max(columns.values()), max_float_output_mass=maxes,
             max_steps=max(r["steps"] for r in records),
             binding_cases=len(ceil_residual),max_reconstructed_upper_excess=max(ceil_residual),
             rounded_above=len(oversized),max_rounded_excess=max(y for _,y in oversized),
             failures=failures)
data=dict(summary=summary,sha256=sha256(file.read_bytes()).hexdigest(),
          columns=columns,controls=cdiff,printed=checks,records=records,
          rounded_above=oversized)
require(not failures, failures)
# Compare the original and regenerated table, allowing insignificant trailing zeros.
def normalized(obj):
    if isinstance(obj, list):
        return [normalized(v) for v in obj]
    if isinstance(obj, dict):
        return {k:normalized(v) for k,v in obj.items()}
    return dec(obj)

require(normalized(original) == normalized(saved), "changed table")
plans = read(plan_file)
witness, display, control = audit["audit"](
    plans, ours, settings, {r["key"]:r["steps"] for r in records})
checks = []
print_checks(display,control)
require(len(checks) == 74 and not failures, failures)
witness["printed"] = checks
witness["summary"]["printed_checks"] = len(checks)
witness["sha256"] = sha256(plan_file.read_bytes()).hexdigest()
report = dict(optimum24=data, witness=witness)
(root/"comparison.json").write_text(json.dumps(report,indent=2,default=str)+"\n")
print(json.dumps(dict(optimum24=summary, witness=witness["summary"]),default=str,indent=2))
