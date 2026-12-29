"""Exact audit. No external files needed. Optional reference JSON is read only."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
import json

sys.path.append(str(Path(__file__).resolve().parent))
import verify

if not __debug__:
    raise RuntimeError('Run with assertions enabled')

# Outward-rounded integer intervals at 55 decimal places.
S = 10**55


class I:
    def __init__(self, lo, hi=None):
        self.l, self.r = lo, lo if hi is None else hi
        assert isinstance(lo,int) and isinstance(self.r,int) and lo <= self.r

    def __neg__(self):
        return I(-self.r,-self.l)

    def __add__(self,v):
        v = box(v)
        return I(self.l+v.l,self.r+v.r)

    __radd__ = __add__

    def __sub__(self,v):
        return self + (-box(v))

    def __rsub__(self,v):
        return box(v) + (-self)

    def __mul__(self,v):
        v = box(v)
        p = [x*y for x in (self.l,self.r) for y in (v.l,v.r)]
        return I(min(p)//S,-(-max(p)//S))

    __rmul__ = __mul__

    def __truediv__(self,v):
        v = box(v)
        assert v.l>0
        return self*I(S*S//v.r,-(-S*S//v.l))

    def __rtruediv__(self,v):
        return box(v)/self

    def sqrt(self):
        return I(isqrt(S*self.l),isqrt(S*self.r)+1)

    def bounds(self):
        return F(self.l,S), F(self.r,S)

    def rounded(self,digits):
        lo,hi = self.bounds()
        n = round(lo*10**digits)
        assert abs(lo*10**digits-n)*2<1 and abs(hi*10**digits-n)*2<1
        return ('-' if n<0 else '')+str(abs(n)//10**digits)+'.'+str(abs(n)%10**digits).zfill(digits)


def box(v):
    if isinstance(v,I):
        return v
    t = F(v)*S
    return I(t//1,-(-t//1))


root = int(verify.a*S)
assert root**3 < 4*S**3 < (root+1)**3
alpha = I(root,root+1)
U,E,H = 'U','equalH','freeH'
names = {U:'uniform',E:'equal',H:'free'}


def bound(w,e,m,forced=None):
    h = (w+alpha*w*w/4)/2
    k,g = h+box('0.05'), h*(1-e)
    zs,zw = (alpha/w-1)/2,(1/(w*w)-1)/2
    z,t = zs+zw,80*h
    x = box(10)
    if forced is not None:
        x = box(forced)
    elif m==H:
        if e==F(1,4):
            x = box(0)
        else:
            a = (g+k*(1-e*t)).sqrt()
            b = (g+k*(1-e*t/7)).sqrt()
            d0 = (8-(1+e)*t)*a/(a+7*b)
            x = (1-e*t-d0)/g
            assert 0<x.l<=x.r<10*S
    y = (80-x)/7
    assert 0<=x.l<=x.r<=10*S
    if m==U:
        assert x.r==x.l==10*S
        other = [7*y/7, (x+6*y)/7]
    else:
        other = [7*y, x/7]
    rows = []
    grad = -2/(w*w*w)
    for count,q,v in zip([1,7],[x,y],other):
        exposure = q+e*v
        slack = 1-h*exposure
        assert slack.r<0 or slack.l>0
        staff = None
        if slack.l>0:
            staff = (1+k*q)/slack
            grad += count*(q+exposure*(1+q/20))/(slack*slack)
        rows.append(dict(count=count,jobs_each=q,incoming_each=2*e*h*v,
                         slack_each=slack,staff_each=staff))
    ok = all(r['staff_each'] is not None for r in rows)
    result = dict(z=z,z_strong=zs,z_weak=zw,h=h,processing=t,exceptions=2*t,
                  flags=2*e*t,outside_deliveries=2*e*t,flag_receipts_including_source=4*e*t,
                  all_receipts=2*(1+e)*t,setup=8,delivery=4,sites=rows,
                  positive_slack=ok,positive_loads=x.l>0,largest_site=y/80,largest_owner=1)
    if ok:
        n0,np = [r['staff_each'] for r in rows]
        n = n0+7*np
        loc = h*(n0*x+7*np*y)
        ext = h*e*(other[0]*n0+7*other[1]*np)
        result.update(staff=n,paid=z+n,overhead=z+n-4,local_review=loc,
                      outside_review=ext,review=loc+ext)
        identity = n-12-t-loc-ext
        assert identity.l<=0<=identity.r
    return result,grad


def enclose(guess,e,m,forced=None):
    center = round(F(guess)*10**32)*10**23
    w = I(center-10**23,center+10**23)
    for i in (w.l,w.r):
        trial,gradient = bound(I(i),e,m,forced)
        assert trial['positive_slack']
        assert gradient.r<0 if i==w.l else gradient.l>0
    row = bound(w,e,m,forced)[0]
    assert row['paid'].r-row['paid'].l < S//10**24
    return w,row


# Independently recover coefficient signs by interpolation. For each polynomial P
# test coefficients of (1+v)^n P((left+right*v)/(1+v)) at v=0,...,n.
def weights(n):
    basis = []
    for i in range(n+1):
        c = [F(1)]
        for j in range(n+1):
            if j!=i:
                c = [(x-j*y)/(i-j) for x,y in zip([F(0)]+c,c+[F(0)])]
        basis.append(c)
    return list(zip(*basis))


matrix = {n:weights(n) for n in (3,6)}


def pieces(polys,left,right,depth=0):
    assert depth<70
    for n,fn in polys:
        vals = [(1+i)**n*fn((left+i*right)/(1+i)) for i in range(n+1)]
        if all(sum(a*b for a,b in zip(row,vals))>=0 for row in matrix[n]):
            return 1
    mid = (left+right)/2
    return pieces(polys,left,mid,depth+1)+pieces(polys,mid,right,depth+1)


def dual_check(e,m,guess,exact):
    # New rational trials using 28 decimal places of our own proposals.
    u = F(round(10**28/F(guess['w'])),10**28)
    s = F(round(10**28*F(guess['x'])/80),10**28)
    assert u>1 and 0<=s<1
    hub = s or F(1,10**16)
    lower = F(root//10**25,10**30)
    upper = lower+F(1,10**30)
    assert lower**3<4<upper**3
    p = u**3/40
    z = (u**2+lower*u-2)/2
    t0 = 40*(1/u+1/(lower*u)**2)
    dual = z+p*40*(1/u+1/(upper*u)**2)

    def exposure(j):
        return ((j*(1+e),(1-j)*(1+e)/7) if m==U else
                (j+e*(1-j),(1-j+e*j)/7))
    if m==U or m==E:
        assert hub==F(1,8)
    a,b = exposure(hub)
    assert t0*max(a,b)<1
    trial = z+(1+(4+t0)*hub)/(1-a*t0)+(7+(4+t0)*(1-hub))/(1-b*t0)
    floor = trial-F(1,10**10)

    def need(t):
        return floor-dual+p*t

    if m==H and e==F(1,10):
        def a0(t):
            return (1-e)*t+(4+t)*(1-e*t)
        def ap(t):
            return (1-e)*t+(4+t)*(1-e*t/7)
        def v(t):
            return (8-(1+e)*t)*((1-e)*t*need(t)+8*(4+t))-a0(t)-49*ap(t)
        tests = [(3,lambda t:-v(t)),(6,lambda t:196*a0(t)*ap(t)-v(t)**2)]
        end = 8/(1+e)
    else:
        if m==H:
            assert s==0 and e==F(1,4)
        a,b = exposure(s)
        end = 1/max(a,b)
        def fixed(t):
            return ((1+(4+t)*s)*(1-b*t)+(7+(4+t)*(1-s))*(1-a*t)
                    -need(t)*(1-a*t)*(1-b*t))
        tests = [(3,fixed)]
    count = pieces(tests,F(0),end)
    lo,hi = exact['paid'].bounds()
    assert floor<lo<=hi and lo<=trial and hi*10**12 < -(-trial*10**12//1)
    return dict(lower_1e12=floor*10**12//1,upper_1e12=-(-trial*10**12//1),
                pieces=count,trial_hub_share=box(hub))


def experiment(rate,est):
    e = F(rate)
    (wu,u),(we,eq),(wh,f) = [enclose(est[m]['w'],e,m) for m in names]
    at_u = bound(wu,e,E)[0]
    at_e = bound(we,e,U)[0]
    rows = dict(epsilon=box(e),uniform=u,designated_equal=eq,designated_relaxed=f,
                designated_equal_at_uniform_depth=at_u,uniform_at_designated_equal_depth=at_e,
                equal_premium=eq['paid']-u['paid'],relaxed_gap=f['paid']-u['paid'],
                certificates={names[m]:dual_check(e,m,est[m],v) for m,v in zip(names,[u,eq,f])})
    extra = dict(weak_miss_brackets_scaled_1e32={m:[w.l//10**23,w.r//10**23]
                                                for m,w in zip(names,[wu,we,wh])})
    if e==F(1,10):
        free_u = bound(wu,e,H)[0]
        rows.update(designated_relaxed_at_uniform_depth=free_u,
                    incidence=at_u['paid']-u['paid'],adjustment=eq['paid']-at_u['paid'])
        extra.update(local_delta=at_u['local_review']-u['local_review'],
                     outside_delta=at_u['outside_review']-u['outside_review'],
                     development_delta=eq['z']-u['z'],processing_delta=eq['processing']-u['processing'],
                     review_delta=eq['review']-u['review'])
        assert free_u['paid'].r < u['paid'].l
    else:
        share = F(1,10**6)
        q = 80*share
        positive = bound(wh,e,H,q)[0]
        rows.update(positive_approach=positive,incidence=eq['paid']-at_e['paid'],
                    adjustment=at_e['paid']-u['paid'])
        redesign = verify.solve(verify.D(rate),H,verify.D('0.00008'))
        improved = enclose(redesign['w'],e,H,q)[1]
        extra.update(best_possible_slack_at_U=1-e*u['processing'],
                     positive_gap=positive['paid']-f['paid'],positive_redesigned=improved,
                     redesigned_gap=improved['paid']-f['paid'],
                     certificate_trial_at_limit_depth=bound(wh,e,H,F(80,10**16))[0]['paid'])
        assert extra['best_possible_slack_at_U'].r < 0
        at_e_free = bound(we,e,H)[0]
        threshold = (box(73).sqrt()-3)/160
        assert eq["h"].r < threshold.l < threshold.r < f["h"].l
        assert at_e_free["paid"].r < at_e["paid"].l
        extra.update(free_H_at_equal_H_depth=at_e_free,matched_cutoff=threshold,
                     gap_at_equal_H_depth=at_e_free["paid"]-at_e["paid"])
        h0 = (F(1,24**2)+F(1,16))/2
        trial = 139+(1+10*(F(1,20)+h0))*(1/(1-F(55,2)*h0)+7/(1-F(145,14)*h0))
        assert trial==F(502908357,2895247)<174
        extra["native_feasible_trial"] = box(trial)
        assert f['paid'].r < improved['paid'].l < improved['paid'].r < positive['paid'].l
    return rows,extra


# The new study table and prose in display order, transcribed as check targets.
target = [
 '48.0594 44.4834 92.5429 88.5429 .91291 25.3808 2.5381 .37238 .12500',
 '48.0594 103.3433 151.4028 147.4028 .91291 58.9644 27.8144 .03003 .12500',
 '61.4274 41.4433 102.8707 98.8707 .79792 20.6679 4.7858 .15221 .12500',
 '47.9785 44.4093 92.3878 88.3878 .91376 25.7411 2.0994 .32219 .13518',
 '55.9411 47.1062 103.0474 99.0474 2.09957 24.7257 6.1814 .34389 .12500',
 '130.2955 40.8707 171.1662 167.1662 1.32948 13.5842 12.6276 .08598 .12500',
 '73.7218 40.5117 114.2335 110.2335 1.80616 15.5814 9.3180 .09692 .14286',
 '58.85990 33.58356 25.27634 68.939 48.53207 10.32782 13.36796 -.57492 -2.46522 92.38806 .91291 .15505 4.2983 10.8145',
 '-.44345 -.04978 155.37333 68.11884 15.79287 52.32596 10.3180 114.23387'
]


def check_rounding(matched,extras):
    first,last = matched
    a,b = extras
    values = []
    for exp in matched:
        plans = ['uniform','designated_equal','designated_relaxed']
        if exp is first:
            plans.insert(1,'designated_equal_at_uniform_depth')
        for plan in plans:
            v = exp[plan]
            assert plan=='uniform' or v['sites'][0]['slack_each'].r < v['sites'][1]['slack_each'].l
            values.append([v[k] for k in ('z','staff','paid','overhead','flags','local_review','outside_review')]
                          +[v['sites'][0]['slack_each'],v['largest_site']])
    fixed = first['designated_relaxed_at_uniform_depth']
    values.append([first['incidence'],a['local_delta'],a['outside_delta'],
                   first['designated_equal_at_uniform_depth']['sites'][0]['staff_each'],
                   -first['adjustment'],first['equal_premium'],a['development_delta'],
                   a['processing_delta'],a['review_delta'],fixed['paid'],fixed['flags'],
                   -first['relaxed_gap'],*[site['jobs_each'] for site in first['designated_relaxed']['sites']]])
    values.append([last['designated_equal_at_uniform_depth']['sites'][0]['slack_each'],
                   b['best_possible_slack_at_U'],last['uniform_at_designated_equal_depth']['paid'],
                   last['equal_premium'],last['incidence'],last['adjustment'],
                   last['designated_relaxed']['sites'][0]['staff_each'],last['positive_approach']['paid']])
    assert len(values)==len(target)
    for row,expected in zip(values,target):
        assert len(row)==len(expected.split())
        for x,s in zip(row,expected.split()):
            assert F(x.rounded(len(s.split('.')[1])))==F(s), (s,x.rounded(12))
    return sum(map(len,values))


def compare(calc,given):
    if isinstance(calc,dict):
        assert calc.keys()==given.keys(), (calc.keys()^given.keys())
        return sum(compare(v,given[k]) for k,v in calc.items())
    if isinstance(calc,list):
        assert len(calc)==len(given)
        return sum(compare(x,y) for x,y in zip(calc,given))
    if isinstance(calc,I):
        lo,hi = calc.bounds()
        assert float(lo)==float(hi)==given, (float(lo),given)
    else:
        assert type(calc)==type(given) and calc==given
    return 1


if __name__=='__main__':
    matches,extras = zip(*(experiment(rate,item['opt']) for rate,item in verify.run().items()))
    checks = check_rounding(matches,extras)
    if len(sys.argv)>1:
        ref = json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))
        assert ref['inputs']==dict(jobs=80,sites=8,owners=1,beta='1/3',delivery_tau=0.05,
                                   access='internal',technology='pure native')
        print('Matched fields checked',compare(list(matches),ref['matched']),file=sys.stderr)
    print(json.dumps(dict(matched=matches,additional=extras,rounding_checks=checks),
                     sort_keys=True,indent=2,default=lambda x:x.rounded(19)))
