"""Standalone eight-site check. No file inputs. Run without -O."""
from decimal import Decimal as D, getcontext
import json

getcontext().prec = 68
B = D(80)
tau = D('0.05')
a = D(4) ** (D(1)/3)
tiny = D('1e-55')
rates = [D('0.10'), D('0.25')]


def library(w):
    zs = (a/w-1)/2
    zw = (w**-2-1)/2
    h = (w + (w/a)**2)/2
    assert abs(2/(1+2*zs)**3 - w**3/2) < tiny
    return h, zs, zw


def best_load(e, h):
    # Bisection on the feasible interval for the hub's slack.
    k, g = h+tau, h*(1-e)
    d = 1-10*(1+e)*h
    c0 = 1-B*e*h
    if min(d,c0) <= 0:
        return None
    if e == rates[1]:
        return D(0)
    assert e == rates[0]
    left, right = D(0), d
    for _ in range(198):
        d0 = (left+right)/2
        dp = (8*d-d0)/7
        x = (c0-d0)/g
        y = (B-x)/7
        deriv = k/d0 + g*(1+k*x)/d0**2 - k/dp - g*(1+k*y)/dp**2
        if deriv > 0:
            left = d0
        else:
            right = d0
    return (c0-(left+right)/2)/g


def evaluate(w, e, mode, fixed=None):
    h, zs, zw = library(w)
    x = fixed if fixed is not None else (best_load(e,h) if mode == 'freeH' else D(10))
    if x is None:
        return None
    y = (B-x)/7
    q = [x]+[y]*7
    outside = [D(0)]*8
    for src, volume in enumerate(q):
        targets = [i for i in range(8) if i != src] if mode == 'U' or src == 0 else [0]
        for dst in targets:
            outside[dst] += 2*e*h*volume/len(targets)
    flags = 2*B*e*h
    assert abs(sum(outside)-flags) < tiny
    loads = [v+r/(2*h) for v,r in zip(q,outside)]
    slack = [1-h*l for l in loads]
    assert abs(sum(slack)-8+80*(1+e)*h) < tiny
    out = dict(w=w,h=h,zs=zs,zw=zw,z=zs+zw,x=x,y=y,flags=flags,
               exceptions=2*B*h,own_flags0=2*x*e*h,external0=outside[0],
               external_each=outside[1],d0=slack[0],dp=slack[1],
               site_share=max(q)/B,feasible=min(slack)>0)
    if min(slack)<=0:
        return out
    staff = [(1+v*(tau+h))/s for v,s in zip(q,slack)]
    total = zs+zw+sum(staff)
    # Envelope derivative w.r.t. h, with allocation held fixed.
    grad = sum((v+l*(1+tau*v))/s**2 for v,l,s in zip(q,loads,slack))-2/w**3
    out.update(n0=staff[0],np=staff[1],operators=sum(staff),
               staff0_share=staff[0]/sum(staff),hours=total,overhead=total-tau*B,
               processing=h*B,local_review=sum(h*v*n for v,n in zip(q,staff)),
               external_review=sum(r*n/2 for r,n in zip(outside,staff)),grad=grad)
    assert abs(total-zs-zw-8-tau*B-h*B-out['local_review']-out['external_review']) < tiny
    return out


def solve(e, mode, fixed=None):
    low, high = D('.001'), D('.2')
    assert evaluate(low,e,mode,fixed)['grad'] < 0
    for _ in range(170):
        mid = (low+high)/2
        t = evaluate(mid,e,mode,fixed)
        if t is None or not t['feasible'] or t['grad']>0:
            high = mid
        else:
            low = mid
    t = evaluate((low+high)/2,e,mode,fixed)
    assert abs(t['grad']) < D('1e-39')
    return t


def run():
    results = {}
    for e in rates:
        opt = {mode:solve(e,mode) for mode in ['U','equalH','freeH']}
        u,eq,f = opt.values()
        assert eq['hours'] > u['hours']
        assert (f['hours'] < u['hours']) == (e == rates[0])
        matched = {}
        for source,plan in opt.items():
            matched[source] = {m:evaluate(plan['w'],e,m) for m in opt}
        diff = dict(equalH_minus_U=eq['hours']-u['hours'],
                    freeH_minus_U=f['hours']-u['hours'],
                    saving_H=eq['hours']-f['hours'])
        if e==rates[1]:
            opt['fixed_1e-6'] = solve(e,'freeH',D('1e-6'))
            opt['at_limit_depth_1e-6'] = evaluate(f['w'],e,'freeH',D('1e-6'))
            for key in ['fixed_1e-6','at_limit_depth_1e-6']:
                diff[key+'_gap'] = opt[key]['hours']-f['hours']
        results[str(e)] = dict(opt=opt,matched=matched,diff=diff)
    return results


def render(obj):
    return json.dumps(obj,default=lambda x:format(x,'.34g'),sort_keys=True,indent=2)


if __name__ == '__main__':
    print(render(run()))
