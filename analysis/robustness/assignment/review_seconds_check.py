"""Independent audit of the seven fixed-charge comparisons. Python 3.10+."""
from fractions import Fraction as F
from pathlib import Path
import json

def check(ok):
    if not ok:
        raise ValueError("inconsistent allocation or optimality bound")

# Pool the two desks' 7200 seconds for an upper bound. Per task, half
# of files have each origin. Minimize the seconds of each file separately.
# Both task costs coincide. The arithmetic mean bounds harmonic output,
# so H <= 3600 / unit_seconds. Tightness requires equal task outputs.
def audit(plan, speed, review):
    p=plan["params"]
    check(p["rates"]==speed and F(p["w"])==F(1,2))
    check([3600*F(p[k]) for k in ('d','s','r')]==[36,60,review])
    expected=[]
    used=[F(0),F(0)]
    for task in (0,1):
        total=0
        for origin in (0,1):
            remote=1-origin
            local_cost=F(3600,speed[origin][task])
            remote_cost=F(3600,speed[remote][task])+36+review+60
            total+=min(local_cost,remote_cost)
        expected.append(F(7200)/total)
    check(expected[0]==expected[1]==F(plan['H'])==F(plan['upper']))
    check(list(map(F,plan['z']))==expected)
    for task in (0,1):
        for origin in (0,1):
            moved=F(plan['sent'][task][origin])
            local=expected[task]/2-moved
            check(min(moved,local)>=0)
            used[origin]+=local*F(3600,speed[origin][task])+moved*(36+review)
            used[1-origin]+=moved*(60+F(3600,speed[1-origin][task]))
    check(used==[3600,3600])
    return expected[0]

if __name__=='__main__':
    pairs=json.loads(Path(__file__).with_name('package').joinpath('review_only.json').read_text())
    step=F(36,10**6)
    check([F(row['review_seconds']) for row in pairs]==
          [544-step,544,544+step,624,3104-step,3104,3104+step])
    specialist=[[9,1],[1,9]]
    for row in pairs:
        rev=F(row['review_seconds'])
        g=audit(row['general'],[[5,5],[5,5]],rev)
        h=audit(row['mirror'],specialist,rev)
        print(rev, g, h, row['mirror']['sent'][0][1])
        if rev==3104:
            check(len(row['tie_witnesses'])==3)
            for w in row['tie_witnesses']:
                check(audit(w['plan'],specialist,rev)==h)
    print('PASS 14 optima and 3 further tie allocations')
