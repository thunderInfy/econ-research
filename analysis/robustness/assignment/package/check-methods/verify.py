"""Build independent cases first. Optional comparison reads data only."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import Counter
import json
import sys

one=F(1)
eps=F(1,10**8)
small=F(1,10**40)
leader=((F(25,4),9),(F(15,4),1))
trio=((4,1),(2,1),(1,6))
table=[
('6','.6','1','1.8','6.153268','6.145296'),
('6','.6','1','2.4','5.950413','5.950413'),
('6','.6','1','3','5.950413','5.738906'),
('6','.6','.5','2.9','5.950413','5.853659'),
('6','.6','1.5','1.9','6.015092','5.994450'),
('6','.1','5','.2','6.024793','5.503900'),
('3.75','.6','1','2.4','5.950413','4.781784'),
('6.25','.6','1','2.4','6.030929','6.030682')]
spread=[('5','5','5'),('6','4.8','4.8'),('7','140/27','4.2'),
        ('8','40/7','40/9'),('9','180/29','90/19')]

def check(ok,*info):
    if not ok:
        raise ValueError(info)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def H(x,y):
    return 2*F(x)*y/(x+y) if x+y else F(0)

def grad(x,y):
    return (2*(F(y)/(x+y))**2,2*(F(x)/(x+y))**2)

def mirror(h):
    return ((5+h,5-h),(5-h,5+h))

def cost(g,d,s,r):
    return (d+r,one/g+s)

def radical_check(cert,L,U):
    # H* = 2K/(1+sqrt(R))^2, verified by squaring rational inequalities.
    K,R=cert['K'],cert['R']
    a,b=2*K/L-1-R,2*K/U-1-R
    check(a>=0 and a*a>=4*R and (b<=0 or b*b<=4*R))

def assist(rates,c=(),required=False):
    # Minimize the weighted-output upper bound on the scalar price curve.
    # For fixed prices, residual solo work has constant value per hour.
    m=len(rates)
    cap=min((one/a for a in c if a),default=F(0))
    c=c or (F(0),)*m
    def oracle(t):
        p,v=2*(1-t)**2,2*t*t
        a=[0 if required else p*x for x,y in rates]
        b=[v*y for x,y in rates]
        lam=list(map(max,a,b))
        extra=p-dot(lam,c) if cap else 0
        q=cap if extra>0 else F(0)
        if extra>0:
            i=next(i for i,z in enumerate(c) if z*cap==1)
            lam[i]+=extra/c[i]
        h=[1-q*z if l>w else F(0) for z,l,w in zip(c,a,b)]
        X=q+sum(k*x for k,(x,y) in zip(h,rates))
        Y=sum((1-q*z-k)*y for z,k,(x,y) in zip(c,h,rates))
        check(sum(lam)==p*X+v*Y)
        return (X,Y,q,*h),lam
    l,r=F(0),F(1)
    for _ in range(154):
        t=(l+r)/2
        (x,y,*_),_=oracle(t)
        # derivative of active quadratic divided by 4
        if t*(x+y)<x:
            l=t
        else:
            r=t
    mid=(l+r)/2
    rounded=mid.limit_denominator(10**14)
    t=rounded if l<=rounded<=r else mid
    A=oracle(l)[0]
    B=oracle(r)[0]
    da,db=[t*(x+y)-x for x,y,*rest in (A,B)]
    f=max(0,min(one,F(db)/(db-da))) if da!=db else one
    x,y,q,*h=[f*z+(1-f)*w for z,w in zip(A,B)]
    w=[1-z*q-k for z,k in zip(c,h)]
    check(min(x,y)>0 and min(q,*h,*w)>=0 and (not required or not any(h)))
    check(x==q+sum(k*a for k,(a,b) in zip(h,rates)))
    check(y==sum(k*b for k,(a,b) in zip(w,rates)))
    lam=oracle(t)[1]
    check(0<=sum(lam)-H(x,y)<=small)
    px,py=2*(1-t)**2,2*t*t
    check(min(lam)>=0 and all(z>=py*b and (required or z>=px*a)
                               for z,(a,b) in zip(lam,rates)))
    check(not cap or dot(c,lam)>=px)
    # Recover an exact support for nonzero gaps. The two active plans
    # bracket the desired ratio and both maximize X+R Y.
    cert=None
    if H(x,y)<sum(lam):
        R=(A[0]-B[0])/(B[1]-A[1])
        old=[max(F(0) if required else a,R*b) for a,b in rates]
        K=sum(old)+cap*max(0,1-dot(old,c))
        check(R>0 and A[0]+R*A[1]==K==B[0]+R*B[1])
        check(A[0]**2>=R*A[1]**2 and B[0]**2<=R*B[1]**2)
        cert=dict(K=K,R=R,plans=[A,B])
        radical_check(cert,H(x,y),sum(lam))
    return dict(exact_radical=cert,X=x,Y=y,help=q,code_hours=h,writing_hours=w,lo=H(x,y),hi=sum(lam),
                prices=lam,t=t)

def file_check(h,w,tau,flows=None,prices=None,p=None,split=None):
    # Keys are task, origin, executor. Local and remote are distinct flows.
    v=mirror(h)
    d,s,r=split if split is not None else (tau/4,tau/4,tau/2)
    check(min(d,s,r)>=0 and d+s+r==tau)
    charge={}
    share={(j,i):w if i==j else 1-w for j,i in product(range(2),repeat=2)}
    for j,i,e in product(range(2),repeat=3):
        u=[F(0),F(0)]
        u[e]+=one/v[e][j]
        if e!=i:
            u[i]+=d+r
            u[e]+=s
        charge[j,i,e]=u
    # Origin prices are free multipliers for share equalities. At equal
    # hourly prices choose the cheapest executor, then scale to capacity.
    if flows is None:
        unit={}
        for (j,i),mass in share.items():
            e=min((i,1-i),key=lambda k:sum(charge[j,i,k]))
            unit[j,i,e]=mass
        scale=one/max(sum(val*charge[key][i] for key,val in unit.items()) for i in range(2))
        flows={key:scale*unit.get(key,0) for key in charge}
        prices=(scale/2,scale/2)
        p=(F(1,2),F(1,2))
    check(set(flows)==set(charge) and min(flows.values())>=0 and min(prices)>=0)
    z=[sum(flows[j,i,e] for i,e in product(range(2),repeat=2)) for j in range(2)]
    loads=[sum(val*charge[key][i] for key,val in flows.items()) for i in range(2)]
    check(max(loads)<=1 and tuple(p)==grad(*z))
    for j,i in share:
        check(sum(flows[j,i,e] for e in range(2))==z[j]*share[j,i])
    mu={(j,i):min(dot(prices,charge[j,i,e]) for e in range(2)) for j,i in share}
    for j in range(2):
        check(sum(share[j,i]*mu[j,i] for i in range(2))>=p[j])
    check(H(*z)==sum(prices))
    trans=[flows[j,1-j,j] for j in range(2)]
    stop=one/(5-h)-one/(5+h)
    if h:
        check(all(flows[j,j,1-j]==0 for j in range(2)) and trans[0]==trans[1])
        if tau!=stop:
            check(trans[0]==((1-w)*z[0] if tau<stop else 0))
    elif tau>0:
        check(not any(val for (j,i,e),val in flows.items() if i!=e))
    check(z[0]==z[1]==one/(one/(5+h)+(1-w)*min(stop,tau)))
    return dict(lo=H(*z),hi=sum(prices),used=loads,flows=list(flows[k] for k in sorted(flows)),
                origin_prices=list(mu.values()))

def independent():
    rows=[]
    solo=assist(leader)
    check((solo['X'],solo['Y'],solo['lo'])==(F(60,11),F(72,11),F(720,121)))
    check(solo['code_hours']==[F(3,11),1])
    check(assist(((9,9),(1,1)))['lo']==5)
    for n,line in enumerate(table,1):
        g,d,s,r,a,b=map(F,line)
        c=cost(g,d/60,s/60,r/60)
        o=assist(leader,c)
        m=assist(leader,c,True)
        for val,ref in [(o,a),(m,b)]:
            check(max(abs(val[k]-ref) for k in ['lo','hi'])<F(1,2000000),n)
        rows.append(dict(input=line[:4],hours=c,minutes=sum(c)*60,bill=dot(c,(F(25,4),F(15,4))),
                         optional=o,required=m))
    check([row['bill'] for row in rows[3:6]]==[F(49,48),F(47,48),F(31,32)])
    check(rows[2]['minutes']==F('14.6') and rows[3]['minutes']==rows[4]['minutes']==14)
    check(rows[5]['required']['Y']==F('8.82') and rows[5]['required']['X']==4)
    check(abs(rows[5]['optional']['X']-rows[5]['optional']['help']-F('1.523'))<F('.0005'))
    dupe=[assist(leader,(0,one/g)) for g in (F('3.75'),6)]
    check(dupe[0]['lo']==solo['lo'] and abs(dupe[1]['lo']-F('7.289256'))<F('.0000005'))
    tri=[assist(trio,(F(i,100),F(1,4),F(10-i,100))) for i in [4,5,6]]
    check(assist(trio)['lo']==6 and all(z['lo']==6 and z['help']==0 for z in tri[:2]))
    check(abs(tri[2]['lo']-F('6.002402'))<F('.0000005') and abs(tri[2]['help']-F('.481'))<F('.0005'))
    grid=[]
    for h,row in enumerate(spread):
        vals=[file_check(h,F(1,2),F(i,10)) for i in range(3)]
        check([v['lo'] for v in vals]==list(map(F,row)))
        check(assist(mirror(h))['lo']==5+h)
        grid.append(vals)
    cuts=[one/25,F(8,45),F(8,9)]
    check([3600*r for r in cuts]==[144,640,3200])
    tests=[]
    for i in (-1,0,1):
        c=cost(6,F(1,100),F(1,60),cuts[0]+i*eps)
        o=assist(leader,c)
        m=assist(leader,c,True)
        check((o['lo']>solo['lo'])==(i<0) and (o['hi']==solo['lo'])==(i>=0))
        check((m['lo']>solo['lo'])==(i<0) and (m['hi']<solo['lo'])==(i>0))
        a,b=[file_check(4,F(1,2),k+i*eps) for k in cuts[1:]]
        check((a['lo']-5)*i<0 if i else a['lo']==5)
        check((b['lo']>F(9,5))==(i<0))
        tests.append(dict(step=i,optional=o,required=m,rank=a,stop=b))
    slack=[[q/F(10),5*q/4,2*q] for q in [F(1,2),F(1,2)+eps]]
    check(slack[0]==[F('.05'),F('.625'),1] and slack[1][2]>1>max(slack[1][:2]))
    return dict(leader=solo,table1=rows,table2=grid,zero_charges=dupe,three=tri,
                thresholds_hours=cuts,perturbation=eps,tests=tests,restricted_loads=slack)

# Full grid in minutes, except for the three-person cases in hours.
def design():
    for h in range(5):
        rates=mirror(h)
        yield 'free',dict(rates=rates,equal_time=5)
        for w in [F(1,2),F(9,10),F(19,20)]:
            if w!=F(1,2) and h not in [0,4]:
                continue
            cross=(one/5-one/9)*2
            stop=1-one/9
            for tau in sorted([F(0),F('.1'),F('.2'),one]+
                              [c+k*eps for c in (cross,stop) for k in (-1,0,1)]):
                yield 'home',dict(rates=rates,w=w,tau=tau,d=tau/4,s=tau/4,r=tau/2)
    yield 'one_best',dict(rates=leader,equal_time=5)
    yield 'duplicate',dict(rates=leader,gamma=F('3.75'),d=F(0),s=F(0),r=F(0))
    trials=[tuple(map(F,row[:4])) for row in table]
    for raw in [('0','1','2.4'),('1.2','1','2.4'),('.6','.5','2.4'),('.6','1.5','2.4'),
                ('.6','1','0'),('.6','1','3.6'),('.6','1','15'),('0','0','0')]:
        trials.append((F(6),*map(F,raw)))
    trials.append((F(5),F('.6'),one,F('2.4')))
    trials.extend((F(6),F('.6'),one,F('2.4')+k*eps*60) for k in (-1,1))
    for g,d,s,r in trials:
        c=cost(g,d/60,s/60,r/60)
        for kind in ['optional','required']:
            yield kind,dict(gamma=g,d=d/60,s=s/60,r=r/60,rates=leader,
                            bill=dot(c,(F('6.25'),F('3.75'))))
    yield 'three_solo',dict(rates=trio)
    for d,r in product(map(F,['.04','.05','.06']),repeat=2):
        if d==r!=F('.05'):
            continue
        yield 'three_help',dict(rates=trio,d=d,s=F(0),r=r,gamma=4,bill=4*d+F('.5')+6*r)
    yield 'only_reviewed',dict(gamma=(4,1),d=F('.05'),r=one)

def columns(kind,P):
    if kind=='only_reviewed':
        return {'helpX':(0,(F('.05'),F('.25'),one)),'helpY':(1,(F('.05'),one,one))}
    v=P['rates']
    out={}
    if kind=='home':
        # In a named whole-file policy let U,V be actual transfers per
        # task unit originating at desks 0 and 1. Use net execution totals.
        for j,k in enumerate('XY'):
            m=P['w'] if j==0 else 1-P['w']
            for flags,(U,V) in zip(('00','01','10','11'),[(0,0),(0,1-m),(m,0),(m,1-m)]):
                a=P['d']+P['r']
                b=P['s']
                out[k+flags]=(j,((m-U+V)/v[0][j]+a*U+b*V,(1-m-V+U)/v[1][j]+a*V+b*U))
        return out
    for i,pair in enumerate(v):
        for j,speed in enumerate(pair):
            if j or kind!='required':
                out[f"solo{i}{'XY'[j]}"]=(j,tuple(F(int(a==i),speed) for a in range(len(v))))
    if 'gamma' in P:
        c=cost(P['gamma'],P['d'],P['s'],P['r']) if len(v)==2 else (P['d'],F('.25'),P['r'])
        out['helpX']=(0,c)
    return out

def solve_case(kind,P,cols):
    if kind=='only_reviewed':
        return dict(lo=F('.5'),hi=F('.5'),X=F('.5'),Y=F('.5'),prices=[0,0,F('.5')])
    if kind=='home':
        return file_check(P['rates'][0][0]-5,P['w'],P['tau'])
    c=cols['helpX'][1] if 'helpX' in cols else ()
    ans=assist(P['rates'],c,kind=='required')
    if kind=='required':
        # Check the analytical value without evaluating square roots.
        v=9*c[0]+c[1]
        C=one/max(c)
        Y=10-C*v
        if v*C*C<=Y*Y:
            check(ans['lo']==ans['hi']==H(C,Y))
        else:
            L,U=(20/ans[k]-1-v for k in ('lo','hi'))
            check(L>=0 and L*L>=4*v and (U<=0 or U*U<=4*v))
    if 'bill' in P and kind!='required':
        base=F(6) if kind=='three_help' else F(720,121)
        if P['bill']<1:
            check(ans['lo']>base and ans['help']>0)
        else:
            check(ans['lo']==base==ans['hi'])
    return ans

def materialize():
    cases=[]
    for kind,P in design():
        cols=columns(kind,P)
        ans=solve_case(kind,P,cols)
        cases.append(dict(label=kind,params=P,independent=ans))
    check(len(cases)==144)
    return cases

def canon(a):
    if isinstance(a,dict):
        return tuple(sorted((k,canon(v)) for k,v in a.items()))
    if isinstance(a,(tuple,list)):
        return tuple(map(canon,a))
    check(type(a) in [int,F,str])
    return F(a)

def compare_case(item,row):
    kind,P,out=item['label'],item['params'],item['independent']
    cols=columns(kind,P)
    lam=list(map(F,row['prices']))
    n=len(lam)
    check(n==len(next(iter(cols.values()))[1]) and min(lam)>=0 and canon(row['T'])==(1,)*n)
    loads=[F(0)]*n
    z=[F(0)]*2
    flows={key:F(0) for key in product(range(2),repeat=3)}
    qty={}
    for (name,j,hours),q in zip(row['methods'],map(F,row['q']),strict=True):
        check(name not in qty and q>=0 and cols[name]==(j,canon(hours)),kind,name)
        qty[name]=q
        z[j]+=q
        for i,time in enumerate(cols[name][1]):
            loads[i]+=q*time
        if kind=='home':
            for i in (0,1):
                e=i^int(name[i+1])
                flows[j,i,e]+=q*(P['w'] if i==j else 1-P['w'])
    check(set(qty)==set(cols) and min(z)>0 and max(loads)<=1)
    check(tuple(z)==canon(row['z']) and tuple(loads)==canon(row['used']))
    p=grad(*z)
    check(p==canon(row['p']) and all(dot(lam,hours)>=p[j] for j,hours in cols.values()))
    L,U=H(*z),sum(lam)
    check((L,U,U-L)==canon([row[k] for k in ('H','upper','gap')]) and row['display']==float(L))
    check(0<=U-L<=F(1,10**22) and max(out['lo'],L)<=min(out['hi'],U))
    if out.get('exact_radical'):
        radical_check(out['exact_radical'],L,U)
    pred=out['lo'] if kind in ('free','one_best','home','duplicate','three_solo','only_reviewed') else None
    check(row['prediction'] is None if pred is None else F(row['prediction'])==pred==out['hi'])
    summary=dict(lo=L,hi=U,gap=U-L,z=z,used=loads)
    if kind=='home':
        direct=file_check(P['rates'][0][0]-5,P['w'],P['tau'],flows,lam,p)
        check(direct['used']==loads)
        summary['flows']=direct['flows']
    elif 'helpX' in qty:
        summary['help']=qty['helpX']
        if kind=='only_reviewed':
            check(lam==out['prices'] and loads==[F('.05'),F('.625'),1])
        elif kind!='required':
            if P.get('bill',1)<1:
                check(qty['helpX']>0)
            if P.get('bill',1)>1 or kind=='three_help' and P['bill']==1:
                check(qty['helpX']==0)
    return summary

def compare(path,result):
    raw=json.loads((path/'results.json').read_text())
    actual={(c['label'],canon(c['params'])):(idx,c) for idx,c in enumerate(raw['cases'])}
    check(len(actual)==len(raw['cases'])==144)
    for item in result['cases']:
        idx,row=actual.pop((item['label'],canon(item['params'])))
        item['source_index']=idx
        item['saved']=compare_case(item,row)
    check(not actual)
    check(raw['bits']==100 and F(raw['gap_limit'])==F(1,10**22) and F(raw['perturbation'])==eps)
    for j,(test,load) in enumerate(zip(raw['required_loads'],result['restricted_loads'],strict=True)):
        check(test['feasible'] is (j==0) and canon(test['used'])==tuple(load)
              and canon(test['z'])==(F(1,2)+j*eps,)*2)
    gaps={item['source_index']:item['saved']['gap'] for item in result['cases']}
    high=max(gaps.values())
    check(high==F(raw['max_gap'])<F(8,10**31))
    rows=[line.strip('|').split('|') for line in (path/'tables.md').read_text().splitlines()
          if line.startswith('| ') and line[2].isdigit()]
    check(canon(rows)==canon(table+[(i,*line) for i,line in enumerate(spread)]))
    return dict(saved_positive_gaps=[i for i,g in gaps.items() if g],max_gap=high,
                max_index=max(gaps,key=gaps.get),max_gap_approx=float(high),
                rows_matched=len(rows),saved_cases_matched=len(gaps))

def extras():
    # Degenerate origins, nontrivial ties, and asymmetric incidence.
    for w in (F(0),F('.5'),F('.9'),F('.95'),one):
        for tau in (F(0),F('.2'),F(8,9),one):
            file_check(4,w,tau)
    for h in range(1,5):
        t=one/(5-h)-one/(5+h)
        for w in (F(0),F('.5'),F(5+h,10),one):
            M=one/(w/(5+h)+(1-w)/(5-h))
            for alpha in (F(0),F(1,3),one):
                flows={(j,i,e): M*(w*(i==e) if i==j else
                         (1-w)*(alpha if e!=i else 1-alpha)) for j,i,e in product(range(2),repeat=3)}
                file_check(h,w,t,flows,[M/2]*2,[F('.5')]*2)
    # At B=1, interpolate from solo to full help, holding totals fixed.
    for a in (F(0),F(1,3),one):
        q=F(60,11)*a
        h=F(3,11)*(1-a)
        check(q/20+h+F(8,11)==1 and q*F(11,60)+1-a==1)
        check(q+F(25,4)*h+F(15,4)*(1-a)==F(60,11))
    # A partial tie: strict coder alone is duplicated, k=1, D=0.
    check(assist(trio,(F(1,4),0,0))['lo']==6)
    fixed=[]
    for t in (F(8,45),F(8,9)):
        d,s=F('.01'),F(1,60)
        for k in (-1,0,1):
            r=t-d-s+k*eps
            values=[file_check(h,F('.5'),d+s+r,split=(d,s,r))['lo'] for h in (0,4)]
            check(values[0]==5 and values[1]==file_check(4,F('.5'),t+k*eps)['lo'])
            fixed.append(dict(hours=[d,s,r],outputs=values))
    return dict(review_only=fixed,tied_flows=48,endpoint_checks=20,full_tie_weights=['0','1/3','1'],
                partial_tie_range=[0,4])

if __name__=='__main__':
    check(len(sys.argv)<=2,'pass at most one study directory')
    result=independent()
    result['extras']=extras()
    result['cases']=materialize()
    result['counts']=dict(Counter(i['label'] for i in result['cases']))
    result['max_independent_gap']=max(i['independent']['hi']-i['independent']['lo'] for i in result['cases'])
    if len(sys.argv)==2:
        result['comparison']=compare(Path(sys.argv[1]),result)
    print(json.dumps(result,default=str,indent=2))
