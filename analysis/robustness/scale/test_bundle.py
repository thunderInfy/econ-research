"""Offline regression tests. Run after generating both sets of results."""
import json
from decimal import Decimal as D, localcontext
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

if not __debug__:
    raise RuntimeError("Assertions required")
base = Path(__file__).resolve().parent


def read(file, numeric=False):
    opts = dict(parse_float=D, parse_int=D) if numeric else {}
    return json.loads((base/file).read_text(encoding="utf-8"), **opts)


def rejects(fn, *args):
    try:
        fn(*args)
    except (ArithmeticError, AssertionError):
        return
    raise AssertionError("bad input accepted")


def history():
    ref = read("provenance/independent.json")
    new = read("verifier/results.json")
    old_check = ref["checks"].pop("archive")
    new_check = new["checks"].pop("archive")
    assert new == ref  # all independent records, except comparison to changed file
    assert new_check["svg"] == old_check["svg"]
    assert not new_check["excess"]
    assert old_check["count"] == new_check["count"] == 6833
    bad = {(e["name"], D(e["Q"])) for e in old_check["excess"]}
    assert len(bad) == 7
    old = read("provenance/study.json", True)
    new = read("curves/results.json", True)
    assert old["market"] == new["market"] and old["fixed_mix"] == new["fixed_mix"]
    for r,s in zip(old["nesting"],new["nesting"],strict=True):
        assert {k:v for k,v in r.items() if k!="tail_log_error"} == {
            k:v for k,v in s.items() if k!="tail_log_error"}
    assert old["logarithmic"] == new["logarithmic"]
    violations,indices,recomputed = set(),set(),set()
    for group in ("variations","paths"):
        a,b = old[group],new[group]
        if group == "paths":
            for k in ("up","down","common_Q"):
                assert a[k] == b[k]
            a,b = a["worlds"],b["worlds"]
        assert a.keys()==b.keys()
        for name,r in a.items():
            t=b[name]
            for k in r.keys()-{"choices","tail_log_error"}:
                assert r[k]==t[k]
            for f,g in zip(r["choices"],t["choices"],strict=True):
                Q=f["Q"]
                assert Q==g["Q"] and f["staff"]==g["staff"]
                if f["F"]>Q:
                    violations.add((name,Q))
                if f.get("index",0)>1:
                    indices.add((name,Q))
                spec=v.spec(**r["parameters"])
                if v.q(f["m"],spec)>Q:
                    recomputed.add((name,Q))
                assert v.q(g["m"],spec)<=Q and g["F"]<=Q and 0<=g["index"]<=1
    assert violations == recomputed == bad
    assert indices == {("ceiling",100),("ceiling",10000)}
    print("Original independent records and plot diagnostics match. Reproduced 7 old excesses and 2 invalid indices.")


def corners(c):
    ray=c.Ray
    for z in (.6,.7):
        assert c.preference(ray(z=z))==0
    for z in (1.,1.07):
        assert c.preference(ray(z=z)) is None
        rejects(c.verify,ray(z=z),4.)
    rejects(c.verify,ray(),None)
    rejects(c.verify,ray(z=.7),None)
    rejects(c.constrained,ray(),3,0)
    rejects(c.constrained,ray(),0)
    flat=ray(z=1, d=.3, tau=1.3)
    assert c.preference(flat)==0
    for m in map(D,(0,1,10,100)):
        assert abs(c.objective(flat)(m)-1)<D("1e-46") and c.slope(flat,m)==0
    for h,b in ((0,0),(.25,0),(.15,0),(.15,5/32)):
        a=ray(L=.9,z=.95,d=.2,M=4.,h=h,b=b)
        assert c.preference(c.replace(a,z=.7))==0
        assert c.preference(c.replace(a,z=.78))==4
        assert abs(c.log_error(a))<D("3.1e-13")
        peak=c.preference(a)
        if h==.25 or b:
            assert peak is not None
            rejects(c.verify,a,None)
            Q=peak*c.objective(a)(peak)
            tie=c.constrained(a,Q)
            assert tie["m"]<peak<tie["bracket"]["upper"]
            assert tie["F"]<Q and tie["exact_binding"]["F"]==Q
            assert c.constrained(a,Q+D("1e-12"))["bracket"] is None
            assert c.constrained(a,Q-D("1e-12"))["bracket"] is not None
        else:
            assert peak is None
    # Peak = staff = 4, at demand exactly computed from that same point.
    a=ray()
    Q=4*c.objective(a)(D(4))
    tie=c.constrained(a,Q,4)
    assert tie["m"]<4<tie["bracket"]["upper"]
    assert tie["weight"]>1 and tie["exact_binding"]["index"]==1
    assert c.constrained(a,Q+D(".01"),4)["m"]==4
    assert c.constrained(a,Q-D(".01"),4)["m"]<4
    print("Corners, tie and neighboring constraints, flat and infinite classifications passed.")


def corruptions(c,oracle):
    # Mutate the parsed values in memory only. Both validators must reject.
    for key,value in (("m","upper"),("F",D(100)+D("1e-45")),
                      ("index",1+D("1e-45")),("weight",D(1)),("index",D(-1)),
                      ("residual_lower",D("1e-26")),("staff",D(3)),
                      ("repetition_feasible",True)):
        data=read("curves/results.json",True)
        f=data["paths"]["worlds"]["ceiling"]["choices"][2]
        if key in ("staff","repetition_feasible"):
            f=data["variations"]["reference"]["choices"][1]
        if key=="residual_lower":
            f=f["bracket"]
        f[key]=f["bracket"]["upper"] if value=="upper" else value
        rejects(c.validate,data)
        rejects(v.witnesses,oracle,data)
    print("Both validators rejected all 8 corruptions.")


with localcontext():
    c=SimpleNamespace(**run_path(str(base/"curves/curves.py")))
    corners(c)
    with localcontext():
        v=SimpleNamespace(**run_path(str(base/"verifier/verify.py")))
        history()
        oracle=v.make()
        v.supplement(oracle)
        v.witnesses(oracle,read("curves/results.json",True))
        corruptions(c,oracle)
