"""One CPU, standard library, constructed inputs only. Decimal strings in output."""
from decimal import Decimal as N, getcontext
import json, sys
from pathlib import Path
getcontext().prec = 76
def n(v): return N(str(v))
Z=N(0)
inf=N('Infinity')
def spec(**delta):
    a=dict(L=1,z=.94,phi=.3,p=1,tau=1,b=0,d=0,h=0,M=0,logpower=0)
    a.update(delta)
    return {k:n(v) for k,v in a.items()}
def matched(h=0,b=0,z=.95): return spec(L=.9,z=z,M=4,d=.2,h=h,b=b)
paths=dict(Rise=matched(),Reverse=matched(.25),Ceiling=matched(.15),Overshoot=matched(.15,.15625))
controls=[spec(**j) for j in [{},dict(p=.5),dict(p=2),dict(b=.1),dict(tau=.95),dict(tau=1.05),dict(d=.2),dict(d=-.1)]]
def level(a,c,r):
    a,c,r=map(n,(a,c,r))
    return ((a**r+c**r)/2)**(1/r) if r else (a*c).sqrt()
def logs(m,a):
    # Two saturation fractions in input units. Return log B, integrated effective exponent.
    m=n(m)
    x=(1+m).ln()
    y=m/(1+m)
    w=max(Z,m-a['M'])/(1+m)
    reuse=a['z']*x+a['d']*(x-y)
    if w: reuse+=a['h']*((1-w).ln()+w*(1-w/2))
    gains=a['phi']*(1-(1-y)**a['p'])
    if a['logpower']: gains+=a['logpower']*(1+x).ln()
    return a['L'].ln()+gains+reuse-a['tau']*x+a['b']*(1-w)*w*w, reuse/x if m else a['z']
def B(m,a): return logs(m,a)[0].exp()
def q(m,a): return m*B(m,a)
def slope(m,a):
    # Difference of values in m, scaled to d/d log(1+m).
    m=n(m)
    e=N('1e-20')
    r=(1+m)*e
    if m<r or abs(m-a['M'])<r:
        return (-3*logs(m,a)[0]+4*logs(m+r,a)[0]-logs(m+2*r,a)[0])/(2*e)
    return (logs(m+r,a)[0]-logs(m-r,a)[0])/(2*e)
def point(m,a):
    m=n(m)
    l,k=logs(m,a)
    d=slope(m,a)
    return dict(m=m,k=k,B=l.exp(),F=m*l.exp(),D=d,elasticity=1+m*d/(1+m))
def solve(f,l,r):
    # Bracketed secant with alternate endpoint replacement damping.
    l,r=n(l),n(r)
    p,s=f(l),f(r)
    if p*s>0: raise ValueError((l,r,p,s))
    prev=0
    for _ in range(150):
        if not p: return l
        if not s: return r
        t=l-(r-l)*p/(s-p)
        assert l<=t<=r
        y=f(t)
        if abs(y)<N('1e-33'): return t
        if y*p>0:
            l,p=t,y
            if prev==1: s/=2
            prev=1
        else:
            r,s=t,y
            if prev==-1: p/=2
            prev=-1
    raise ArithmeticError('root did not converge')
def power(a): return 1+a['z']+a['d']-a['tau']-a['h']
def coeff(a):
    return a['L']*(a['phi']-a['d']+a['h']*(N('.5')+(1+a['M']).ln())).exp()
def peak(a):
    if a['z']+a['phi']*a['p']<=a['tau']: return Z
    if power(a)>=1 and not a['b'] and a['logpower']>=0: return inf
    return solve(lambda m:slope(m,a),0,60)
def ray(a,staff=inf,Qs=()):
    top=peak(a)
    ans=dict(inputs=a,gamma=power(a),A=coeff(a),preferred=top,staff=staff,at4=point(4,a),markets={})
    if top.is_finite(): ans['peak']=point(top,a)
    scale=N('1e24')
    ans['residual']=logs(scale,a)[0]-(power(a)-1)*scale.ln()-coeff(a).ln()
    for Q in Qs:
        Q=n(Q)
        cap=solve(lambda m:q(m,a)-Q,0,Q*4+10)
        if q(cap,a)>Q: cap-=N("1e-32")*(1+cap)
        assert 0<=Q-q(cap,a)<N("1e-29")*Q
        chosen=min(top,cap,staff)
        out=point(chosen,a)
        out['cap']=cap
        if chosen and staff==inf:
            out.update(weight=Q/out['F'],index=out['F']/Q,cost=Q/out['B'],price=1/out['B'])
        ans['markets'][str(Q)]=out
    return ans
def check_nesting(a1,a2,r,z,phi):
    L=level(a1,a2,r)
    a=spec(L=L,z=z,phi=phi)
    for m in map(n,[0,.001,.01,.5,1,2,4,6,20,25,30,100,1000,10**24]):
        baseline=L*(1+m)**(a['z']-1)*(a['phi']*m/(1+m)).exp()
        assert abs(B(m,a)/baseline-1)<N('1e-65')
    b=ray(a)
    gap=1-a['z']
    if gap>0:
        r0=max(Z,a['phi']/gap-1)
        assert abs(r0-b['preferred'])<N('1e-28')
        best=a['phi']-gap+gap*(gap/a['phi']).ln() if r0 else Z
        assert abs(b['peak']['B']/L-best.exp())<N('1e-55')
    else: assert b['preferred']==inf
    return dict(skills=[a1,a2],rho=r,**b)
def make():
    out=dict(controls=[ray(a,N(4),[3,10]) for a in controls],
             paths={k:ray(a,inf,[3,10,100,10000]) for k,a in paths.items()})
    out['nest']=[check_nesting(2,3,r,z,.3) for r in [-1,0,.5] for z in [.6,.7,.94,1,1.07]]
    out['specialists']=check_nesting(5,5,-1,.75,1.75)
    out['crossings']=[point(solve(lambda m:logs(m,a)[1]-1,l,r),a)
                      for a,l,r in [(paths['Rise'],.1,4),(paths['Reverse'],4,100)]]
    fail=matched(.15,.15625,.951)
    out['outside']=[point(solve(lambda m:slope(m,fail),l,r),fail)
                    for l,r in [(4,49),(49,2000)]]
    out['log']=[]
    for t in [-.1,.1]:
        a=spec(z=1,logpower=t)
        m=peak(a)
        out['log'].append(dict(inputs=a,preferred=m,peak=point(m,a) if m.is_finite() else None))
    out['corners']=[point(m,spec(z=1,d=.3,tau=1.3)) for m in (0,1,10,100)]
    assert all(abs(v['B']-1)<N('1e-68') for v in out['corners'])
    assert abs(out['paths']['Overshoot']['preferred']-24)<N('1e-28')
    assert abs(out['paths']['Overshoot']['peak']['B']/out['paths']['Ceiling']['A']-N('.013').exp())<N('1e-60')
    out['residual_max']=max(abs(v['residual']) for v in [*out['paths'].values(),*out['controls'],*out['nest'],out['specialists']])
    return out
def save(name,obj):
    Path(__file__).with_name(name).write_text(json.dumps(obj,default=str,indent=2,allow_nan=False)+'\n')
names='reference slower faster relief mild steep improve decline'.split()
def supplement(o):
    # Extra extrema from the slopes of k and elasticity as functions of m.
    def diff(fn,m):
        step=(1+m)*N('1e-13')
        return (fn(m+step)-fn(m-step))/(2*step)
    for name,r in o['paths'].items():
        a=r['inputs']
        if name!='Rise':
            root=solve(lambda m: diff(lambda s: logs(s,a)[1],m),N('4.01'),50)
            r['k_peak']=point(root,a)
        if name in ('Ceiling','Reverse'): r['elasticity_extrema']=[point(4,a)]
        if name=='Overshoot':
            r['elasticity_extrema']=[point(solve(lambda m:diff(lambda s:point(s,a)['elasticity'],m),l,h),a)
                                    for l,h in [('4.01',9),(9,100)]]
    # Every full-box path has an atomistic corner and a peak right on the join.
    o['boundary']={}
    for name,a in paths.items():
        l=dict(a,z=N('.7'))
        j=dict(a,z=N('.78'))
        assert peak(l)==0 and abs(slope(4,j))<N('1e-35')
        o['boundary'][name]=dict(atom=point(0,l),join=point(4,j))
    # Plot mesh and other parameters specified only in the archived files.
    o['fixed_mix']=dict(rho=-1,human_share=.5,supply=2,zH=.95,zM=.93,skills=[1,1])
    o['market']=dict(box=[.5,.95],rho=-1,rent=1,reservation=2,human_supply=2,zH=.9,zM=.95,skills=[.9,.9])
    for name,r in zip(names,o['controls']):
        r['label']=name
        for Q,f in r['markets'].items():
            f['aggregate_humans_if_repeated']=n(Q)/(2*f['B'])
    for r in o['log']:
        r['samples']=[dict(m=m,B=B(m,r['inputs'])) for m in [0,4,10,100,10**24]]
    mesh=sorted([(N(10001).ln()*i/240).exp()-1 for i in range(241)]+
                [N(4),N(10),N(24),o['paths']['Reverse']['preferred']])
    for row in o['paths'].values():
        row['curve']=[point(m,row['inputs']) for m in mesh]
        for i in range(101):
            m=N(i)/25
            assert logs(m,row['inputs'])==logs(m,paths['Rise'])
    for name in ('Reverse','Overshoot'):
        a=paths[name]
        top=o['paths'][name]['preferred']
        q0=q(top,a)
        # Coincident market and peak constraints.
        assert abs(solve(lambda t:q(t,a)-q0,0,2*top)-top)<N('1e-27')
    assert o['residual_max'] < N('3.1e-13')
    # Check reported decimal rounding, including integer and infinite cases.
    table="""0.94 1.15423 4 2.60843 4
0.94 1.07173 5.25 2.80828 4
0.94 1.21098 2.16228 2.16228 2.16228
0.94 1.16910 3.55577 2.57146 3.55577
0.99 1.25095 29 2.45434 4
0.89 1.06499 1.72727 1.72727 1.72727
1.14 1.35706 Infinity 2.36009 4
0.84 1.06448 1.5 1.5 1.5"""
    for r,line in zip(o['controls'],table.splitlines(),strict=True):
        values=[r['gamma'],r['at4']['B'],r['preferred'],r['markets']['3']['m'],r['markets']['10']['m']]
        for x,y in zip(values,line.split(),strict=True):
            assert x==n(y) or abs(x-n(y))<N('5e-6')
    a,c,s,j=[o['paths'][i] for i in ('Rise','Ceiling','Reverse','Overshoot')]
    cases=[o['crossings'][0]['m'],a['at4']['k'],a['at4']['elasticity'],a['at4']['F'],
           s['preferred'],s['peak']['k'],o['crossings'][1]['m'],s['peak']['F'],j['peak']['F'],
           c['A'],c['markets']['100']['m'],j['markets']['100']['index'],o['log'][0]['preferred'],
           *[r['m'] for r in o['outside']]]
    reported='0.83283 1.05059 1.136 4.96468 7.42149 1.04410 26.24592 9.55785 33.18537 1.36486 73.39076 .33185 8.86784 25.1564 650.6560'
    for value,display in zip(cases,reported.split(),strict=True):
        assert value.quantize(n(display))==n(display)
    o['checks']=dict(table_cells=40,reported_values=len(cases),common_prefix_sizes=101,coincident_caps=2,
                     decimal_precision=getcontext().prec,difference_step='1e-20*(1+m)',root_residual='1e-33')

def expected(o):
    def params(a): return {k:v for k,v in a.items() if k!='logpower'}
    def row(r):
        res=dict(parameters=params(r['inputs']),preferred=r['preferred'],at_four=r['at4'],
                 tail=dict(A=r['A'],gamma=r['gamma']),tail_log_error=r['residual'])
        if r['markets']:
            res['choices']=[dict(Q=n(Q),staff=None if r['staff']==inf else r['staff'],
                           **{k:v for k,v in f.items() if k not in ('cap','price','aggregate_humans_if_repeated')})
                           for Q,f in r['markets'].items()]
        if 'curve' in r:
            res['curve']=r['curve']
            if 'peak' in r: res['peak']=r['peak']
        return res
    return dict(tolerances=dict(root_width=2e-14,root_residual=3e-12,value=3e-11,derivative=2e-8,
                    derivative_step=1e-5,match=2e-14,peak_abs=2e-9,tail_log_error=3.1e-13),
                decimal_digits=50,tail_check_m=10**24,fixed_mix=o['fixed_mix'],market=o['market'],
                nesting=[dict(row(r),rho=r['rho'],means=r['skills']) for r in [*o['nest'],o['specialists']]],
                variations={r['label']:row(r) for r in o['controls']},
                paths=dict(up=o['crossings'][0]['m'],down=o['crossings'][1]['m'],common_Q=o['paths']['Rise']['at4']['F'],
                           worlds={k.lower():row(r) for k,r in o['paths'].items()},
                           outside=dict(parameters=params(matched(.15,.15625,.951)),local_max=o['outside'][0],local_min=o['outside'][1])),
                logarithmic=[dict(L=1,phi=.3,z=1,tau=1,log_power=r['inputs']['logpower'],preferred=r['preferred'],samples=r['samples'])
                             for r in o['log']])
def witnesses(o,got):
    # Validate the new fields before projecting to the original comparison schema.
    counts=dict(markets=0,binding=0,infeasible_repetitions=0,max_width=Z,
                max_abs_residual=Z,max_scaled_error=Z,max_binding_index_gap=Z)
    def check(x,y):
        err=abs(x-y)/max(1,abs(y))
        assert err<N("1e-43"),(x,y,err)
        counts['max_scaled_error']=max(counts['max_scaled_error'],err)
    assert got['fixed_mix']==json.loads(json.dumps(o['fixed_mix']),parse_float=N,parse_int=N)
    assert got['market']==json.loads(json.dumps(o['market']),parse_float=N,parse_int=N)
    for rows,ref in [(got['variations'],dict(zip(names,o['controls'],strict=True))),
                     (got['paths']['worlds'],{k.lower():r for k,r in o['paths'].items()})]:
        assert rows.keys()==ref.keys()
        for name,r in ref.items():
            row=rows[name]
            a=r['inputs']
            assert row['parameters']=={k:v for k,v in a.items() if k!='logpower'}
            for f,(Q0,oracle) in zip(row['choices'],r['markets'].items(),strict=True):
                counts['markets']+=1
                Q=n(Q0)
                assert Q==f['Q']
                m=f['m']
                assert 0<m<=r['staff']
                calc=point(m,a)
                output=calc['F']
                weight=Q/output
                index=weight*(output/Q)**2
                assert 0<output<=Q and 0<f['F']<=Q
                assert f['weight']>=1 and 0<=f['index']<=1 and 0<=index<=1
                for k in ('B','F','k'): check(f[k],calc[k])
                for k in ('D','elasticity'): assert abs(f[k]-calc[k])<N('1e-37')
                check(f['weight'],weight)
                check(f['index'],index)
                check(f['weight']*f['F'],Q)
                assert 0<=f['weight']*(f['F']/Q)**2<=1
                check(f['weight']*(f['F']/Q)**2,index)
                if f['bracket'] is not None:
                    assert f['F']<Q and f['index']<1<f['weight']
                if r['staff']==inf:
                    check(f['cost'],weight*m)
                else:
                    assert f['staff']==r['staff'] and m/2<=2
                    use=weight*m/2
                    check(f.pop('humans_if_repeated'),use)
                    assert f.pop('repetition_feasible') is (use<=2)
                    assert (use<=2)==(oracle['aggregate_humans_if_repeated']<=2)
                    counts['infeasible_repetitions']+=int(use>2)
                    del f['weight'],f['index']
                br,identity=f.pop('bracket'),f.pop('exact_binding')
                if oracle['cap']<=min(r['preferred'],r['staff']):
                    counts['binding']+=1
                    assert identity==dict(F=Q,weight=1,index=1)
                    assert set(br)=={'lower','upper','residual_lower','residual_upper'}
                    lo,hi=br['lower'],br['upper']
                    assert lo==m and lo<oracle['cap']<hi and hi-lo<N('1e-24')
                    l,u=output-Q,q(hi,a)-Q
                    assert -Q*N('1e-23')<l<0<u<Q*N('1e-23')
                    assert br['residual_lower']<0<br['residual_upper']
                    check(br['residual_lower'],l)
                    check(br['residual_upper'],u)
                    counts['max_width']=max(counts['max_width'],hi-lo)
                    counts['max_abs_residual']=max(counts['max_abs_residual'],-l,u)
                    counts['max_binding_index_gap']=max(counts['max_binding_index_gap'],1-index)
                else:
                    assert br is identity is None
                    assert abs(oracle['m']-m)<N('1e-28')
    assert counts['markets']==32 and counts['binding']==16 and counts['infeasible_repetitions']==8
    return counts

def compare(o,folder):
    got=json.loads((folder/'results.json').read_text(),parse_float=N,parse_int=N)
    stats=dict(count=0,absolute=N(0),scaled=N(0),tail_abs=N(0),excess=[],scaled_limit='5e-14',witnesses=witnesses(o,got))
    def walk(x,y,key):
        if isinstance(x,dict):
            assert set(x)==set(y),key
            for j in x: walk(x[j],y[j],key+'/'+j)
        elif isinstance(x,list):
            assert len(x)==len(y),key
            for i,u in enumerate(x): walk(u,y[i],key+'/'+str(i))
        elif x is None: assert y is None,key
        elif x==inf: assert y=='infinity',key
        else:
            assert y.is_finite()
            err=abs(n(x)-y)
            rel=err/max(1,abs(n(x)))
            if key.startswith('/tolerances/'): assert not err
            if key.endswith('/tail_log_error') and not key.startswith('/tolerances/'):
                assert err<N('1e-48') and abs(y)<N('3.1e-13')
                stats['tail_abs']=max(stats['tail_abs'],err)
            if key.startswith('/paths/outside/local_') and key.endswith('/m'):
                assert err<N('1e-25')
            if err>stats['absolute']: stats.update(absolute=err,abs_where=key)
            if rel>stats['scaled']: stats.update(scaled=rel,scaled_where=key)
            stats['count']+=1
            assert rel<N(stats['scaled_limit']),(key,x,y,rel)
    walk(expected(o),got,'')
    stats['svg']=svg_check(o,folder/'paths.svg')
    return stats

def svg_check(o,file):
    from xml.etree import ElementTree as ET
    root=ET.parse(file).getroot()
    lines=iter(root.findall('.//{*}polyline'))
    dots=iter(root.findall('.//{*}circle'))
    marks=iter(root.findall('.//{*}path'))
    words=iter(root.findall('.//{*}text'))
    colors=['#005f73','#b43b16','#43359b','#b67500']
    count=peaks=0
    maxerr=Z
    for name,color in zip(o['paths'],colors,strict=True):
        w=next(words)
        assert w.text==name.lower() and w.attrib['fill']==color
    panels=[('k',288,.9,1.2,[.9,.95,1,1.05,1.1,1.15]),('B',575,.55,4.2,[1,1.5,2,3,4]),
            ('elasticity',861,.86,1.22,[.9,1,1.1,1.2]),('B',1148,1.30,1.39,[1.31,1.33,1.35,1.37,1.39])]
    for i,(key,bottom,lo,hi,ticks) in enumerate(panels):
        start=10 if i==3 else 0
        def X(m): return 80+800*((1+m).ln()-N(1+start).ln())/(N(10001).ln()-N(1+start).ln())
        def Y(y): return bottom-214*(n(y)-n(lo))/(n(hi)-n(lo))
        next(words)
        for y in ticks+([o['paths']['Ceiling']['A']] if i==3 else []):
            mark=next(marks).attrib['d']
            assert mark.startswith('M80 ') and mark.endswith('h800') and abs(n(mark[4:-4])-Y(y))<N('1e-10')
            if y in ticks:
                word=next(words)
                assert n(word.text)==n(y) and abs(n(word.attrib['y'])-5-Y(y))<N('1e-10')
        for m in [0,1,4,10,24,100,1000,10000]:
            if m<start: continue
            w=next(words)
            assert int(w.text)==m and abs(n(w.attrib['x'])-X(N(m)))<N('1e-10')
        if i!=3:
            for m in (o['crossings'][0]['m'],N(4)):
                x,y=next(marks).attrib['d'][1:].split()
                assert abs(n(x)-X(m))<N('1e-10') and y==str(bottom)+'v-214'
        for j,r in enumerate(o['paths'].values()):
            if i==3 and j<2: continue
            line=next(lines).attrib
            assert line['stroke']==colors[j] and ('stroke-dasharray' in line)==(j==3)
            for pair,f in zip(line['points'].split(),[p for p in r['curve'] if p['m']>=start],strict=True):
                x,y=map(n,pair.split(','))
                maxerr=max(maxerr,abs(x-X(f['m'])),abs(y-Y(f[key])))
                count+=1
                assert n(lo)<=f[key]<=n(hi)
            if i and 'peak' in r:
                dot=next(dots).attrib
                p=r['peak']
                assert dot['fill']==colors[j] and abs(n(dot['cx'])-X(p['m']))<N('1e-10')
                assert abs(n(dot['cy'])-Y(p[key]))<N('1e-10')
                peaks+=1
    next(words)
    assert not any(list(t) for t in [marks,dots,lines,words])
    assert maxerr<N('0.000500001')
    return dict(vertices=count,peak_markers=peaks,max_pixel_error=maxerr)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    if len(sys.argv)>2: raise SystemExit('usage: verify.py [read-only-study-directory]')
    out=make()
    supplement(out)
    if len(sys.argv)==2: out['checks']['archive']=compare(out,Path(sys.argv[1]))
    save('results.json',out)
    print(json.dumps(out['checks'],default=str,indent=2))
