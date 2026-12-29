"""Independent harmonic-task certificates. No study code or data needed to solve."""
from decimal import Decimal as D, getcontext
from itertools import combinations, product
from fractions import Fraction as F
from pathlib import Path
import json
import sys

getcontext().prec = 80
ZERO, ONE, TWO = map(D, range(3))
EPS = D("1e-60")
CAP = D(".8")
DELTA = ONE/45

def require(test, detail):
    if not test:
        raise ValueError(detail)

def cases():
    profiles = dict(A=[9,1], B=[1,9], G=[5,5])
    def add(name, menu, pair=False, rent=D("1.2"), a=TWO, t=ZERO):
        return name, dict(h=[[6,1],[1,6]] if pair else [[6,6]],
                   cap=[CAP/2]*2 if pair else [CAP], w=ONE, a=a, b=ONE/4,
                   y=[profiles[j] for j in menu], t=t,
                   r=[ONE if menu=="A" else rent] if len(menu)==1 else [ONE,rent])
    for pair in [False,True]:
        for label in ["A","B","G","AA","AG","GG","AB","AG1","AB1"]:
            yield add(("pair-" if pair else "one-")+label,label[:2],pair,
                      ONE if label.endswith("1") else D("1.2"))
    for r in ["1.4999","1.5","1.5001","1.8","2.4"]:
        yield add("r"+r,"AB",rent=D(r))
    yield add("short","AB",rent=D("1.5"),a=ONE/2)
    yield add("tieG","G",rent=D(5)/6)
    for a in [D(".3"),ONE/3,D(".4")]:
        yield add("low"+str(a)[:5],"G",a=a)
    yield "C2",dict(h=[[1,1,1]],cap=[ONE],w=D(".2"),a=TWO,b=D(3),
                    y=[[D("1.2"),ONE,D(".8")]],r=[D(".5")],t=ZERO)
    for i in [2,4,5,6,10,20]:
        yield add("review"+str(i),"AB",t=D(i)/100)

def cost(v):
    return sum(x.sqrt() for x in v)**2/len(v)

def harmonic(z):
    return len(z)/sum(ONE/x for x in z) if min(z)>0 else ZERO

def root(f, left, right):
    a, b = D(left), D(right)
    sign = f(a)
    require(sign*f(b)<0, (a,b,sign,f(b)))
    for _ in range(240):
        m=(a+b)/2
        if sign*f(m)>0:
            a=m
        else:
            b=m
    return (a+b)/2

def wage_candidates(h,cap,w,a,b,t,c,**kw):
    # Try outside wages, ties to a rental, pure human supply,
    # and market clearing with a single task supplied only by humans.
    yield [w]*len(h)
    if len(h)==1:
        for price, rate in zip(c,h[0]):
            if t*rate<1:
                yield [price/(ONE/rate-t)]
        if len(set(h[0]))==1:
            k=D(h[0][0])/len(c)
            yield [k*(a-b*cap[0]*k)]
    else:
        yield [max(w,max(p*x for p,x in zip(c,row))) for row in h]
    if not t and len(c)==2:
        for d in [0,1]:
            for full in product([0,1], repeat=len(h)):
                supply=sum(x*m*row[d] for x,m,row in zip(full,cap,h))
                if not supply:
                    continue
                # Other price c_o. With q harmonic and z_d fixed,
                # c_o = 2 p (1-q/(2 z_d))^2. Solve for final output.
                def excess(q):
                    return 2*(a-b*q)*(1-q/(2*supply))**2-c[1-d]
                if excess(ZERO)<=0:
                    continue
                q=root(excess,ZERO,min(2*supply,a/b))
                price=(a-b*q)*(q/supply)**2/2
                yield [max(w,row[d]*price,row[1-d]*c[1-d]) for row in h]
    if ONE/30<t<ONE/6 and c==[ONE/9,TWO/15]:
        # First task reviewed, second supplied directly. Solve for the
        # ratio s = sqrt(pi1/pi2) between the two method switches.
        def balance(s):
            u=(TWO/3)/(s*s-6*t)
            return (8-u*(1+s)**2/3)*(1+s)/2*(t/s+ONE/6)-cap[0]
        lo=(t+D(5)/6).sqrt()
        if balance(lo)*balance(ONE)<0:
            s=root(balance,lo,ONE)
            yield [(TWO/3)/(s*s-6*t)]
    if t and len(c)==2 and a>b*cap[0]/(2*t):
        # Both tasks reviewed with the cap binding. e = normalized imbalance.
        total=cap[0]/t
        e=root(lambda x: 2*x*(a-b*total*(1-x*x)/2)-(c[1]-c[0]),ZERO,ONE)
        p=a-b*total*(1-e*e)/2
        yield [(p*(1-e)**2/2-c[0])/t]

def linear(rows,n):
    # Unique solution of a possibly overdetermined system.
    m=[list(row) for row in rows]
    for j in range(n):
        i=max(range(j,len(m)),key=lambda k:abs(m[k][j]))
        if abs(m[i][j])<EPS:
            return
        m[i],m[j]=m[j],m[i]
        m[j]=[v/m[j][j] for v in m[j]]
        for i in range(len(m)):
            if i!=j:
                m[i]=[x-m[i][j]*y for x,y in zip(m[i],m[j])]
    if all(abs(row[-1])<EPS for row in m[n:]):
        return [m[i][-1] for i in range(n)]

def vertices(z,u,active,cap,w):
    # Columns represent task quantities by method, last columns idle hours.
    n=len(active)
    matrix=[[D(task==d) for task,_,_,_ in active]+[zd] for d,zd in enumerate(z)]
    for i,m in enumerate(cap):
        matrix.append([hours[i] for _,_,_,hours in active]+[m])
    for k in range(1,min(n,len(matrix))+1):
        for basis in combinations(range(n),k):
            sub=linear([[row[j] for j in basis]+[row[-1]] for row in matrix],k)
            if sub is None or min(sub)<-EPS:
                continue
            x=[ZERO]*n
            for j,bj in zip(basis,sub):
                x[j]=max(ZERO,bj)
            yield x

def solve(name,h,cap,w,a,b,y,r,t):
    tasks=range(len(y[0]))
    people=range(len(h))
    c=[min(rj/prof[d] for prof,rj in zip(y,r)) for d in tasks]
    methods=[]
    for d in tasks:
        for i in people:
            methods.append((d,"H"+str(i),ZERO,[D(i==k)/h[i][d] for k in people]))
        for j,row in enumerate(y):
            methods.append((d,"M"+str(j),r[j]/row[d],[t]+[ZERO]*(len(h)-1)))
    def pricing(u):
        priced=[(rent+sum(v*x for v,x in zip(u,s)),d) for d,_,rent,s in methods]
        return [min(val for val,i in priced if i==d) for d in tasks],priced
    initial=cost(pricing([w]*len(h))[0])
    bid=max(rate*c[d] for row in h for d,rate in enumerate(row))
    for u in wage_candidates(h,cap,w,a,b,t,c):
        if min(u)<w-EPS:
            continue
        v,prices=pricing(u)
        C=cost(v)
        # Max surplus over any feasible plan at supporting wages.
        spread=max(ZERO,a-C) if a-C>EPS else ZERO
        q=spread/b
        p=a-b*q
        dual=spread**2/(2*b)+sum((ui-w)*m for ui,m in zip(u,cap))
        z=[q*(C/(len(v)*vi)).sqrt() for vi in v]
        active=[m for m,(price,d) in zip(methods,prices) if abs(price-v[d])<EPS]
        free=[sum(zd*op(s[i] for j,_,_,s in active if j==d)
                  for d,zd in enumerate(z)) for i in people for op in (min,max)]
        active += [(-1,"idle"+str(i),ZERO,[D(k==i) for k in people])
                   for i in people if abs(u[i]-w)<EPS]
        plans=[]
        for x in vertices(z,u,active,cap,w):
            work=[[ZERO for d in tasks] for i in people]
            machines=[[ZERO for d in tasks] for row in y]
            for amt,(d,label,_,_) in zip(x,active):
                idx=int(label[-1])
                if label.startswith("M"):
                    machines[idx][d]=amt/y[idx][d]
                if label.startswith("H"):
                    work[idx][d]=amt/h[idx][d]
            rev=t*sum(sum(l*k for l,k in zip(row,times)) for row,times in zip(y,machines))
            direct=sum(map(sum,work))
            z0=[sum(row[d]*vec[d] for row,vec in zip(h+y,work+machines)) for d in tasks]
            Q=harmonic(z0)
            bill=w*(rev+direct)+sum(rj*sum(xj) for rj,xj in zip(r,machines))
            W=Q*(a-b*Q/2)-bill
            require(max(abs(W-dual),abs(Q-q),*(abs(xi-zi) for xi,zi in zip(z0,z)),
                        *(sum(wi)+(rev if not i else 0)-cap[i] for i,wi in enumerate(work)))<EPS,name)
            plan=dict(H=direct+rev,direct=direct,review=rev,M=sum(map(sum,machines)),
                      work=work,machines=machines,bill=bill,surplus=W)
            if plan not in plans:
                plans.append(plan)
        if plans:
            ranges={key:[op(pl[key] for pl in plans) for op in [min,max]]
                    for key in ["H","direct","review","M","bill"]}
            return dict(c=c,machine_cost=cost(c),machine_Q=max(ZERO,(a-cost(c))/b),
                        raw_bid=bid,margin=bid-w,initial=initial,pi=v,u=u,C=C,p=p,Q=q,z=z,
                        dual=dual,free_by_type=free,ranges=ranges,vertices=plans)
    raise ValueError("no price certificate for "+name)

def coordination():
    gm=(ONE/4*(1-TWO.ln())).exp()
    gh=(D(".45")-D(10).ln()/20).exp()
    ratio=CAP*gh/gm
    Q=100*(3-1/gm)
    return dict(gM=gm,gH=gh,bid=CAP+TWO.ln()/5,ratio=ratio,Q=Q,
                displaced=9*ratio,saving=9*(ratio-1),net_output_human=9*CAP*gh,
                machine_surplus=Q*Q/200)

def poly(l,r):
    out=[F(0)]*(len(l)+len(r)-1)
    for i,x in enumerate(l):
        for j,y in enumerate(r):
            out[i+j]+=x*y
    return out

def differences(a,b):
    n=max(len(a),len(b))
    return [x-y for x,y in zip(a+[0]*(n-len(a)),b+[0]*(n-len(b)))]

def signs(coeff,l,r):
    # Transform x=(l+r X)/(1+X), count coefficient sign changes to bound positive roots.
    p=[F(0)]
    for i,c in enumerate(coeff):
        term=[-c]
        for j in range(len(coeff)-1):
            term=poly(term,[l,r] if j<i else [1,1])
        p=differences(p,term)
    sg=[1 if x>0 else -1 for x in p if x]
    return sum(a!=b for a,b in zip(sg,sg[1:]))

def transitions():
    # Second task indifferent. s=sqrt(pi1/pi2), t=s^2-5/6.
    # Multiply H-.8 by 2s(1-s).
    qnum=[F(358,45),F(-362,45)]
    t=[F(-5,6),0,1]
    def test(second):
        z=poly(poly(qnum,[1,1]),differences(t,poly([0,-1],second)))
        return differences(z,[0,F(8,5),F(-8,5)])
    # First task indifferent. Both effective prices equal, k=1-6t.
    # Multiply minimum H-.8 by 9k.
    first=differences(poly([-8,72],[F(1,3),F(-1,6)]),[0,F(36,5)])
    def locate(coeff,bounds):
        output=[]
        for lo,hi in zip(bounds,bounds[1:]):
            l,r=F(lo),F(hi)
            def val(x):
                return sum(D(c.numerator)/c.denominator*x**j for j,c in enumerate(coeff))
            count=signs(coeff,l,r)
            require(count<2 and val(D(lo))*val(D(hi))!=0,coeff)
            if count:
                output.append(root(val,lo,hi))
        return output
    low=locate(test(t),[".93",".96","1"])
    high=locate(test([F(1,6)]),[".93",".96","1"])
    one=locate(first,[".158","1"])
    require([len(low),len(high),len(one)]==[2,1,1],(low,high,one))
    points=[ONE/30]+[s*s-D(5)/6 for s in low+high]+[(1-one[0])/6,ONE/6-D(5)/189]
    require(points==sorted(points),points)
    return points

def verify_tables(s,src):
    # Read only the numerical fields of the two tables. H can be an interval.
    cells=[line.strip('|').split('|') for line in src.read_text().splitlines() if line.startswith('|')]
    counts=[]
    for rows in (cells[2:9],cells[11:]):
        require(len(rows)==7,"table size")
        count=0
        for line in rows:
            name=line[0].strip()
            if name in ("A","B","G","AA","AG","GG","AB"):
                x,y=s['one-'+name],s['pair-'+name]
                expected=[x['machine_cost'],x['raw_bid'],x['Q'],x['ranges']['H'],y['Q'],y['ranges']['H']]
            else:
                x=s['one-AB' if not D(name) else 'review'+str(int(100*D(name)))]
                expected=[x['Q'],x['ranges']['direct'],x['ranges']['review'],x['ranges']['M']]
            require(len(line)==len(expected)+1,name)
            for entry,truth in zip(line[1:],expected):
                field=entry.strip()
                lo,hi=truth if isinstance(truth,list) else (truth,truth)
                if hi-lo>EPS:
                    require(field.startswith('[') and field.endswith(']'),(name,field))
                    left,right=map(D,field[1:-1].split(','))
                else:
                    left=right=D(field)
                require(max(abs(left-lo),abs(right-hi))<=D("5e-7"),(name,field,lo,hi))
                count+=1
        counts.append(count)
    return counts

def extra_checks(s,breaks):
    # Verify the transition points and one interior allocation in each region.
    spec=dict(cases())['one-AB']
    points=[ZERO]+breaks+[D('.20')]
    samples=[]
    for index,t in enumerate(sorted(points+[(x+y)/2 for x,y in zip(points,points[1:])])):
        check=solve('threshold',**dict(spec,t=t))
        plan=check['vertices'][0]
        samples.append(dict(t=t,Q=check['Q'],u=check['u'][0],H=check['ranges']['H'],
                            work=plan['work'],machines=plan['machines'],review=plan['review']))
    # Harmonic restricted counterexample to a uniform zero test. At n=1 the
    # same solver also covers strict exit, strict entry, and equal costs.
    extra={}
    for tag,params in [
        ('asymmetric_zero',dict(h=[[4,1]],cap=[CAP],w=ONE,a=ONE,b=ONE,y=[[4,1]],r=[TWO],t=ZERO)),
        ('scalar',dict(h=[[1]],cap=[CAP],w=ONE,a=TWO,b=ONE,y=[[1]],r=[ONE],t=ZERO)),
        ('double_human_tie',dict(h=[[1],[1]],cap=[CAP,CAP],w=ONE,a=TWO,b=ONE,y=[[1]],r=[ONE],t=ZERO))]:
        extra[tag]=solve(tag,**params)
    require(extra['asymmetric_zero']['Q']==0 and extra['asymmetric_zero']['initial']==D("1.125"),'zero')
    require(extra['scalar']['ranges']['H']==[0,CAP] and extra['double_human_tie']['ranges']['H']==[0,ONE],'scalar')
    # Interior KKT identities for n=1,3 at negative, zero and positive rho.
    ces=[]
    for v in [[D(3)],[ONE/7,D(2),D(5)]]:
        n=len(v)
        for rho in [D(-2),ZERO,ONE/2,D(".9")]:
            sigma=1/(1-rho)
            C=n*((sum(p**(1-sigma) for p in v)/n)**(1/(1-sigma)) if rho else
                 (sum(p.ln() for p in v)/n).exp())
            z=[(C/(n*p))**sigma for p in v]
            q=(sum(x**rho for x in z)/n)**(1/rho) if rho else (sum(x.ln() for x in z)/n).exp()
            err=max(abs(q-1),abs(sum(x*p for x,p in zip(z,v))-C),
                    *(abs(C*(q/x)**(1-rho)/n-p) for p,x in zip(v,z)))
            require(err<EPS,'CES')
            ces.append(dict(v=v,rho=rho,C=C,x=z,error=err))
    return dict(review_samples=samples,edge_cases=extra,ces=ces)


def compare(result,src,path):
    saved=json.loads(src.read_text(),parse_float=D,parse_int=D)
    rows=saved['results']
    require(len(rows)==35 and saved['rho']==-1,'unexpected suite')
    def label(k):
        alias=dict(short='tie_small',tieG='tie_double',C2='C_example2')
        alias.update({'low0.3':'below','low0.333':'equal','low0.4':'human_entry'})
        if k in alias:
            return alias[k]
        if k.startswith('review'):
            return "review_"+str((D(k[6:])/100).normalize())
        if k.startswith('r'):
            return 'rent_'+k[1:]
        return k.replace('one-','').replace('pair-','pair_').replace('1','_equal')
    errors={}
    worst={}
    def check(metric,x,y,tol='3e-6'):
        if isinstance(y,list):
            require(len(x)==len(y),metric)
            for a,b in zip(x,y):
                check(metric,a,b,tol)
            return
        err=abs(x-y)
        require(err<=D(tol),(name,metric,x,y,err))
        errors[name][metric]=max(err,errors[name].get(metric,ZERO))
        if metric not in worst or worst[metric][0]<err:
            worst[metric]=[err,name]

    def inrange(metric,x,pair):
        check(metric,x,max(pair[0],min(pair[1],x)))

    gaps={}
    for key,R in result['solutions'].items():
        name=label(key)
        errors[name]={}
        row=rows[name]
        par=result["parameters"][key]
        h,y,r,cap,w,a,b,t=[par[i] for i in ('h','y','r','cap','w','a','b','t')]
        n=len(y[0])
        for field,value in dict(humans=[[l,m] for l,m in zip(h,cap)],menu=[[l,m] for l,m in zip(y,r)],
                                intercept=a,slope=b,outside=w,review=t).items():
            check("params",row['parameters'][field],value,'1e-16')
        if not t:
            for field,val in dict(machine_cost=R['machine_cost'],machine_prices=R['c'],
                                  best_at_machine_prices=[max(x*p for x,p in zip(v,R['c'])) for v in h]).items():
                check(field,row[field],val,'1e-14')
        if key in ('r1.4999','r1.5','r1.5001'):
            require(F(row['exact_entry_margin'])==F(key[1:])*6/9-1,key)
        if len(h)==1:
            for field,val in dict(initial_cost=R['initial'],unit_cost=R['C'],wage=R['u'][0],Q=R['Q'],
                    z=R['z'],hours=R['ranges']['H'],surplus=R['dual'],
                    low=R['free_by_type'][0],high=R['free_by_type'][1]).items():
                check("clearing_"+field,row['clearing'][field],val,'1e-12')
        check('hours',row['hours'],R['ranges']['H'],'1e-12')
        if R['ranges']['H'][1]-R['ranges']['H'][0]>EPS:
            ends=row['endpoint_checks']
            check('endhours',[e['H'] for e in ends],R['ranges']['H'],'1e-13')
            check('endW',[e['surplus'] for e in ends],[R['dual']]*2,'1e-13')
            check('endbill',[e['bill'] for e in ends],R['ranges']['bill'],'1e-13')
        sol=row['planner']
        k=sol['AI_by_model_task']
        work=sol['work']
        require(len(k)==n*len(y) and len(work)==len(h) and all(len(v)==n for v in work),key)
        require(min(k+sum(work,[]))>=0 and 0<=sol['iterations']<12000,key)
        machine=[sum(k[j*n+d]*vec[d] for j,vec in enumerate(y)) for d in range(n)]
        z=[val+sum(l[d]*vec[d] for l,vec in zip(work,h)) for d,val in enumerate(machine)]
        review=t*sum(machine)
        H=review+sum(map(sum,work))
        q=harmonic(z)
        bill=w*H+sum(x*r[i//n] for i,x in enumerate(k))
        W=q*(a-b*q/2)-bill
        for field,val in dict(z=z,H=H,Q=q,review=review,bill=bill,surplus=W).items():
            check('accounting',sol[field],val,'1e-12')
        check('direct_hours',sol['direct'],H-review,'1e-12')
        check('wages',sol['wages'],R['u'])
        check('Q',q,R['Q'])
        check('z',z,R['z'])
        check('surplus',W,R['dual'],'1e-12')
        if q:
            pi=[(a-b*q)*(q/x)**2/n for x in z]
            check('pi',sol['pi'],R['pi'])
            check('pi_formula',sol['pi'],pi,'1e-12')
        else:
            pi=sol['pi']
            require(q==H==sum(k)==bill==W==0 and cost(pi)>=a-D('1e-16') and
                    all(v<=p+D('1e-16') for v,p in zip(pi,R['pi'])),name)
        for field,val in dict(H=H,direct=H-review,review=review,M=sum(k),bill=bill).items():
            inrange(field,val,R['ranges'][field])
        # Reconstruct the linearized upper bound from exported hours.
        # Human simplex support is cap times maximal nonnegative net gain,
        # with reviewed units entering as gain per review hour.
        gap=ZERO
        for i,(vec,m) in enumerate(zip(h,cap)):
            require(sum(work[i])+(review if i==0 else 0)<=m+D('1e-12'),name)
            gains=[p*v-w for p,v in zip(pi,vec)]
            best=max(ZERO,*gains)
            used=sum(l*g for l,g in zip(work[i],gains))
            if t:
                for j,prof in enumerate(y):
                    for d,v in enumerate(prof):
                        gain=(pi[d]-r[j]/v)/t-w
                        best=max(best,gain)
                        used+=gain*t*v*k[j*n+d]
            gap+=m*best-used
        if not t:
            for i,hours in enumerate(k):
                j,d=divmod(i,n)
                gain=pi[d]*y[j][d]-r[j]
                box=a*a/(2*b*r[j])
                require(hours<=box+D('1e-12'),name)
                gap+=max(ZERO,gain)*box-gain*hours
        require(0<=sol['gap']<=D('2e-9') and R['dual']-W<=gap+D('1e-12'),name)
        check('gap_reconstruction',gap,sol['gap'],'1e-12')
        gaps[name]=[gap,sol['gap'],sol['iterations']]
        # Check the entire saved allocation against the optimal face.
        # For nonunique cases interpolate by a free human coordinate.
        plans=R['vertices']
        def flatten(p):
            return sum(p['work'],[])+sum(p['machines'],[])
        actual=sum(work,[])+k
        if len(plans)==1:
            check('allocation',actual,flatten(plans[0]))
        elif len(plans)==2:
            l,r2=map(flatten,plans)
            j=max(range(len(l)),key=lambda i: abs(l[i]-r2[i]))
            f=max(ZERO,min(ONE,(actual[j]-l[j])/(r2[j]-l[j])))
            check('allocation',actual,[x+f*(y2-x) for x,y2 in zip(l,r2)])
        else:
            require(key=='tieG',key)
            f=min(ONE,cap[0]/H) if H else ONE
            check('allocation',actual,[x*f for x in work[0]]+
                  [(R['z'][d]-6*l*f)/5 for d,l in enumerate(work[0])])
    require(set(errors)==set(rows),'labels')
    name='coordination'
    errors[name]={}
    co=result['coordination']
    for tag,value in dict(phi=ONE/2,z_M=D('.75'),z_H=D('.95'),relative=CAP,n=2,rho=-1,
                          y_M=[2,2],y_H=[D('1.6')]*2,rent=1,outside=1,supply=20,
                          intercept=3,slope=ONE/100,m_M=1,m_H=9,g_M=co['gM'],g_H=co['gH'],
                          local_bid=co['bid'],pure_ratio=co['ratio'],Q_machine=co['Q'],
                          savings=co['saving']).items():
        check('coordination',saved[name][tag],value,'1e-13')
    counts=verify_tables(result["solutions"],src.with_name("tables.md"))
    print("Table cells checked",counts)
    peak=max(gaps,key=lambda k:gaps[k][1])
    print('PASS 35 rows and coordination',peak,gaps[peak])
    for field in ['Q','z','pi','allocation','surplus','gap_reconstruction','clearing_wage']:
        print(field,*worst[field])
    (path/'comparison.json').write_text(json.dumps(dict(table_cells=counts,max_abs=worst,absolute_errors=errors,
           gaps_recomputed_saved_iterations=gaps),indent=2,default=str)+'\n')


def main():
    if len(sys.argv)==4 and sys.argv[2]=='--reference':
        # The independent archive serializes Decimal values as strings.
        def decode(x):
            if isinstance(x,dict):
                return {k:decode(v) for k,v in x.items()}
            if isinstance(x,list):
                return [decode(v) for v in x]
            return D(x)
        reference=decode(json.loads(Path(sys.argv[3]).read_text()))
        compare(reference,Path(sys.argv[1]),Path(__file__).resolve().parent)
        return
    require(len(sys.argv)<=2,'usage: verify.py [study.json [--reference original.json]]')
    params=dict(cases())
    require(len(params)==35,len(params))
    out={k:solve(k,**spec) for k,spec in params.items()}
    result=dict(parameters=params,solutions=out,coordination=coordination(),review_breaks=transitions())
    result.update(extra_checks(out,result["review_breaks"]))
    for key,x in out.items():
        print(key,*[format(v,'.9f') for v in [x['Q'],*x['ranges']['H'],*x['u']]],len(x["vertices"]))
    print("review",*[format(x,'.14f') for x in result['review_breaks']])
    path=Path(__file__).resolve().parent
    (path/'results.json').write_text(json.dumps(result,default=str,indent=2)+'\n')
    if len(sys.argv)>1:
        compare(result,Path(sys.argv[1]),path)

if __name__=="__main__":
    main()
