"""Deterministic Appendix C experiments. Python standard library only."""
import json
import math
import sys
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

TOL = dict(gap=2e-9, compare=3e-6, iterations=12000,
           line_steps=56, root_steps=80, hours=1e-9,
           feasibility=1e-12)
A, B, G = [9, 1], [1, 9], [5, 5]


def require(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


def close(x, y):
    require(math.isfinite(x) and abs(x-y) <= TOL['compare'], x, y)


def cases():
    # Human entries are (productivities, supply). All AI entries carry a rent.
    for pair in (False, True):
        hh = [([6, 1], .4), ([1, 6], .4)] if pair else [([6, 6], .8)]
        for name, menu in {
            'A': [(A, 1)], 'B': [(B, 1.2)], 'G': [(G, 1.2)],
            'AA': [(A, 1), (A, 1.2)], 'AG': [(A, 1), (G, 1.2)],
            'GG': [(G, 1), (G, 1.2)], 'AB': [(A, 1), (B, 1.2)],
            'AB_equal': [(A, 1), (B, 1)], 'AG_equal': [(A, 1), (G, 1)]
        }.items():
            yield ('pair_' if pair else '') + name, hh, menu, 0, 1, 2, .25
    h = [([6, 6], .8)]
    for r in (1.4999, 1.5, 1.5001, 1.8, 2.4):
        yield f'rent_{r}', h, [(A, 1), (B, r)], 0, 1, 2, .25
    for t in (.02, .04, .05, .06, .10, .2):
        yield f'review_{t}', h, [(A, 1), (B, 1.2)], t, 1, 2, .25
    for tag, a in [('below', .3), ('equal', F(1, 3)), ('human_entry', .4)]:
        yield tag, h, [(G, 1.2)], 0, 1, a, .25
    yield 'tie_small', h, [(A, 1), (B, 1.5)], 0, 1, .5, .25
    yield 'tie_double', h, [(G, F(5, 6))], 0, 1, 2, .25
    yield 'C_example2', [([1]*3, 1)], [([1.2, 1, .8], .5)], 0, .2, 2, 3


def harmonic(z):
    return len(z)/sum(1/x for x in z) if min(z) > 0 else 0.


def bundle(c):  # Unit cost and conditional demands, rho=-1
    s = sum(map(math.sqrt, c))/len(c)
    return len(c)*s*s, [s/math.sqrt(x) for x in c]


def benefit(q, a, b):
    x = min(q, a/b)
    return x*(a-.5*b*x)


def rat(x):
    return F(str(x))  # decimal literals, with recurring inputs supplied as fractions


def prices(hh, menu, t, w):
    c = [min(rat(r)/rat(v[d]) for v, r in menu) for d in range(len(hh[0][0]))]
    v = [min(k+rat(w)*rat(t), *(rat(w)/rat(y[d]) for y, _ in hh))
         for d, k in enumerate(c)]
    return c, v


def viable(c, a):
    """Strictly compare sum sqrt(c) with sqrt(n*a), squaring positive sides."""
    n = len(c)
    target = n*rat(a)
    if n == 1:
        return c[0] < target
    require(n in (2, 3), 'harmonic fixtures only')
    x, y = c[:2]
    z = c[2] if n == 3 else F(0)
    if target <= z:
        return False
    # sqrt(x*y) + sqrt(target*z) < (target+z-x-y)/2
    rhs = (target+z-x-y)/2
    diff = rhs**2-x*y-target*z
    return rhs > 0 and diff > 0 and diff**2 > 4*x*y*target*z


def demand(c, a, b):
    # Exact decision first. Keep extra digits for small positive spreads.
    with localcontext() as ctx:
        ctx.prec = 50
        def dec(x):
            f = rat(x)
            return Decimal(f.numerator)/f.denominator
        roots = [dec(x).sqrt() for x in c]
        s = sum(roots)/len(c)
        p = len(c)*s*s
        q = (dec(a)-p)/dec(b) if viable(c, a) else Decimal(0)
        require((q > 0) == viable(c, a), 'unresolved spread')
        return float(p), float(q), [float(q*s/x) for x in roots]


def predict(hh, menu, t, w, a, b):
    (y, mu), = hh
    w = rat(w)
    methods = [[(F(0), F(1, v))] + [(rat(r)/rat(m[d]), rat(t)) for m, r in menu]
               for d, v in enumerate(y)]

    def at(u):
        c, lo, hi = [], [], []
        for row in methods:
            cost = min(k+u*l for k, l in row)
            labor = [l for k, l in row if k+u*l == cost]
            c.append(cost)
            lo.append(min(labor))
            hi.append(max(labor))
        p, q, z = demand(c, a, b)
        return dict(wage=float(u), unit_cost=p, z=z, Q=q,
                    low=sum(v*l for v, l in zip(z, lo)),
                    high=sum(v*l for v, l in zip(z, hi)))

    base = at(w)
    if base['low'] <= mu:
        ans = base
        interval = [base['low'], min(mu, base['high'])]
    else:
        left, right = w, 2*w
        for _ in range(60):
            if at(right)['low'] <= mu:
                break
            right *= 2
        else:
            raise ArithmeticError('wage not bracketed')
        for _ in range(TOL['root_steps']):
            mid = (left+right)/2
            if at(mid)['low'] > mu:
                left = mid
            else:
                right = mid
        ans = at(right)
        # Only active exact intersections inside the final bracket can clear a jump.
        for row in methods:
            for (k, l), (j, f) in combinations(row, 2):
                if l == f:
                    continue
                u = (j-k)/(l-f)
                if left < u <= right and k+u*l == min(b0+u*h for b0, h in row):
                    candidate = at(u)
                    if candidate['low'] <= mu <= candidate['high']:
                        ans = candidate
        require(ans['low']-TOL['hours'] <= mu <= ans['high']+TOL['hours'], ans)
        interval = [mu, mu]
    ans['hours'] = interval
    ans['initial_cost'] = base['unit_cost']
    ans['surplus'] = (benefit(ans['Q'], float(a), b) - ans['unit_cost']*ans['Q']
                      + (ans['wage']-float(w))*mu)
    return ans


def planner(hh, menu, t, w, a, b):
    """Direct primal ascent. Human groups include an idle choice.
    Unreviewed machine hours have separate nonnegative coordinates.
    A reviewed alternative uses a human hour and rents the needed AI.
    """
    _, initial = prices(hh, menu, t, w)
    zero = not viable(initial, a)
    # Near zero, coordinate ascent can converge very slowly along a ray.
    # Seed with the uncapped outside-price solution for tiny all-direct trades.
    _, q0, z0 = demand(initial, a, b)
    a, t = float(a), float(t)
    n = len(hh[0][0])
    index, cost, rate, amount, groups, machines = [], [], [], [], [], []

    def add(d, c, v, start=0.):
        index.append(d)
        cost.append(c)
        rate.append(v)
        amount.append(start)
        return len(amount)-1

    for y, mu in hh:
        g = [add(0, 0., 0., mu/2)]
        g.extend(add(d, w, v, mu/(2*n)) for d, v in enumerate(y))
        groups.append(g)
    for y, r in menu:
        for d, v in enumerate(y):
            if t:
                require(len(hh) == 1, 'review pool')
                groups[0].append(add(d, w+r/(t*v), 1/t))
            else:
                machines.append(add(d, float(r), v))
    ids = range(len(amount))

    def tasks():
        z = [0.]*n
        for i in ids:
            z[index[i]] += rate[i]*amount[i]
        return z

    # A maximizer costs <= gross surplus at saturation. This finite box
    # never excludes it. In each iteration bound the remaining objective gap
    # using the gradient over the entire box and all human simplices.
    cap = a*a/(2*b)
    if zero:
        for g, (_, mu) in zip(groups, hh):
            for i in g:
                amount[i] = 0.
            amount[g[0]] = mu
    elif q0 < 1e-4 and len(hh) == 1:
        y, mu = hh[0]
        hours = [x/v for x, v in zip(z0, y)]
        if sum(hours) <= mu and all(rat(w)/v == p for v, p in zip(y, initial)):
            amount[0:n+1] = [mu-sum(hours)] + hours
    for iteration in range(TOL['iterations']):
        z = tasks()
        q = harmonic(z)
        if zero:
            pi, gap = list(map(float, initial)), 0.
            break
        require(q > 0, 'empty task before convergence')
        p = max(0, a-b*q)
        pi = [p*(q/v)**2/n for v in z]
        grad = [pi[index[i]]*rate[i]-cost[i] for i in ids]
        gap, moves = 0., []
        for g in groups:
            j = max(g, key=grad.__getitem__)
            for i in g:
                gain = amount[i]*(grad[j]-grad[i])
                gap += gain
                moves.append((gain, amount[i], [(j, 1), (i, -1)]))
        for i in machines:
            sign = 1 if grad[i] > 0 else -1
            step = cap/cost[i]-amount[i] if sign > 0 else amount[i]
            gain = step*sign*grad[i]
            gap += gain
            moves.append((gain, step, [(i, sign)]))
        # A pure substitution on one task can move a long way even
        # when a coordinate improvement is tiny near a price tie.
        swaps = []
        for g in groups:
            for i in g[1:]:
                for j in machines:
                    if index[i] != index[j]:
                        continue
                    ratio = rate[i]/rate[j]
                    rent = menu[(j-machines[0])//n][1]
                    delta = float(rat(rent)*rate[i]/rate[j]-rat(w))
                    s = 1 if delta > 0 else -1
                    step = min(amount[g[0]], amount[j]/ratio) if s > 0 else amount[i]
                    swaps.append((step*abs(delta), step, [(i,s), (g[0],-s), (j,-s*ratio)]))
        if swaps and max(swaps)[0] > 0 and max(swaps)[1] > 1e-14:
            _, step, direction = max(swaps)
            for i, s in direction:
                amount[i] = max(0., amount[i]+step*s)
            continue
        if gap <= TOL['gap']:
            break
        _, upper, direction = max(moves)
        dz = [0.]*n
        dc = 0.
        for i, s in direction:
            dz[index[i]] += s*rate[i]
            dc += s*cost[i]
        lower = 0.
        for _ in range(TOL['line_steps']):
            mid = (lower+upper)/2
            trial = [x+mid*y for x, y in zip(z, dz)]
            val = harmonic(trial)
            if val and (max(0, a-b*val)/n *
                        sum((val/x)**2*y for x, y in zip(trial, dz)) > dc):
                lower = mid
            else:
                upper = mid
        for i, s in direction:
            amount[i] += lower*s
    else:
        raise ArithmeticError(('gap too large', gap, z, amount))

    require(min(amount) >= 0 and 0 <= gap <= TOL['gap'], amount, gap)
    for g, (_, mu) in zip(groups, hh):
        require(abs(sum(amount[i] for i in g)-mu) <= TOL['feasibility'])
    require(all(cost[i]*amount[i] <= cap+TOL['feasibility'] for i in machines))
    work = [[amount[i] for i in g[1:n+1]] for g in groups]
    review = [amount[i] for i in groups[0][n+1:]]
    ai = ([x/(t*v) for x, v in zip(review, [v for y, _ in menu for v in y])]
          if t else [amount[i] for i in machines])
    for d in range(n):
        direct = sum(hours[d]*y[d] for hours, (y, _) in zip(work, hh))
        assisted = sum(ai[j*n+d]*y[d] for j, (y, _) in enumerate(menu))
        require(abs(direct+assisted-z[d]) <= TOL['feasibility'])
    h = sum(map(sum, work))+sum(review)
    bill = sum(amount[i]*cost[i] for i in ids)
    close(bill, w*h + sum(x*menu[j//n][1] for j, x in enumerate(ai)))
    wages = [max(w, *(v*pi[d] for d, v in enumerate(y))) for y, _ in hh]
    if t:
        wages[0] = max(wages[0], *((pi[d]-r/v)/t for m,r in menu for d,v in enumerate(m)))
    return dict(iterations=iteration, gap=gap, Q=q, z=z, pi=pi, work=work,
                direct=sum(map(sum, work)), wages=wages,
                review=sum(review), H=h, AI_by_model_task=ai, bill=bill,
                surplus=benefit(q, a, b)-bill)


def coordination():
    # Unit mass output under task assignment equals 1 for M and .8 for H.
    phi, zm, zh, rel = .5, .75, .95, .8
    def scale(m, z):
        return (1+m)**(z-1)*math.exp(phi*m/(1+m))
    gm, gh = scale(1, zm), scale(9, zh)
    bid = rel+(zh-zm)*math.log(2)
    ratio = rel*gh/gm
    price = 1/gm
    output = 100*(3-price)
    release = 9*rel*gh/gm
    require(bid < 1 < ratio and release > 9 and output > 9*rel*gh)
    return dict(phi=phi, z_M=zm, z_H=zh, relative=rel, n=2, rho=-1,
                y_M=[2, 2], y_H=[1.6, 1.6], rent=1, outside=1, supply=20,
                intercept=3, slope=.01, m_M=1, m_H=9, g_M=gm, g_H=gh,
                local_bid=bid, pure_ratio=ratio, Q_machine=output,
                savings=release-9)


def regressions():
    h = [([6, 6], .8)]
    for label, a in [('below', 1), ('equal', F(9, 8)), ('above', F(9, 8)+F(1, 10**6)),
                     ('tiny', F(9, 8)+F(1, 10**13))]:
        yield 'asym_'+label, [([4, 1], .8)], [([4, 1], 2)], 0, 1, a, 1
    yield 'third_above', h, [(G, 1.2)], 0, 1, F(1, 3)+F(1, 10**6), .25
    for sign in (-1, 1):
        yield f'near_{sign}', h, [(A, 1), (B, F(3, 2)+F(sign, 10**13))], 0, 1, 2, .25
    # A dominated rental's switch is within 1e-10 of the clearing wage.
    yield 'inactive', h, [(A, 1), (B, 1.80000000009), (B, 1.8)], 0, 1, 2, .25
    yield 'double_human', [([1], .8), ([1], .8)], [([1], 1)], 0, 1, 2, 1
    yield 'shared_task', [([2, 1], .4)]*2, [([2, 2], 1)], 0, 1, 2, 1
    pair = [([6, 1], .4), ([1, 6], .4)]
    for tag, a in [('zero', F(1, 3)), ('entry', .4), ('machine_equal', .48)]:
        yield 'pair_'+tag, pair, [(G, 1.2)], 0, 1, a, .25
    for tag, t in [('tie', F(1, 30)), ('before', .131), ('reentry', .132)]:
        yield 'review_'+tag, h, [(A, 1), (B, 1.2)], t, 1, 2, .25


def tied_work(hh, c, z, w):
    # With a common outside wage, a tied unit uses c_d/w hours for any type.
    # Augment paths from supplies to task capacities, allowing reassignment.
    m, n = len(hh), len(c)
    source, sink = m+n, m+n+1
    residual = [[0.]*(sink+1) for _ in range(sink+1)]
    for i, (y, mu) in enumerate(hh):
        residual[source][i] = mu
        for d, k in enumerate(c):
            if y[d]*k == w:
                residual[i][m+d] = mu
    for d, k in enumerate(c):
        residual[m+d][sink] = z[d]*k/w
    while True:
        queue, parent = [source], {source: None}
        for i in queue:
            for j, x in enumerate(residual[i]):
                if x > 0 and j not in parent:
                    queue.append(j)
                    parent[j] = i
        if sink not in parent:
            return [[residual[m+d][i] for d in range(n)] for i in range(m)]
        j, path = sink, []
        while j != source:
            path.append((parent[j], j))
            j = parent[j]
        amount = min(residual[i][j] for i, j in path)
        for i, j in path:
            residual[i][j] -= amount
            residual[j][i] += amount


def witness(args, z, work, pi, wages):
    hh, menu, t, w, a, b = args
    n = len(z)
    k = [0.]*(len(menu)*n)
    for d, zd in enumerate(z):
        j = min(range(len(menu)), key=lambda i: rat(menu[i][1])/menu[i][0][d])
        left = zd-sum(l[d]*y[d] for l, (y, _) in zip(work, hh))
        require(left >= -TOL['feasibility'])
        k[j*n+d] = max(0., left)/menu[j][0][d]
    direct = sum(map(sum, work))
    rev = float(t)*sum(x*menu[i//n][0][i%n] for i, x in enumerate(k))
    bill = (direct+rev)*w+sum(float(menu[i//n][1])*x for i, x in enumerate(k))
    q = harmonic(z)
    return dict(work=work, AI_by_model_task=k, direct=direct, review=rev,
                H=direct+rev, bill=bill, Q=q, z=z, pi=pi, wages=wages,
                surplus=benefit(q, float(a), b)-bill)


def validate(args, sol, bounds, reference, endpoint=False):
    """Reprice a witness, including the actual planner's factor allocations."""
    hh, menu, t, w, a, b = args
    n = len(hh[0][0])
    _, initial = prices(hh, menu, t, w)
    trade = viable(initial, a)
    a, t = float(a), float(t)
    k, work = sol['AI_by_model_task'], sol['work']
    require(len(k) == len(menu)*n and len(work) == len(hh) and all(len(l)==n for l in work))
    require(min(k+sum(work, [])) >= 0)
    eps = TOL['feasibility']
    def account(x, y):
        require(abs(x-y) <= eps, x, y)
    machine = [sum(k[j*n+d]*y[d] for j, (y, _) in enumerate(menu)) for d in range(n)]
    z = [x+sum(l[d]*y[d] for l, (y, _) in zip(work, hh)) for d, x in enumerate(machine)]
    q = harmonic(z)
    rev = t*sum(machine)
    direct = sum(map(sum, work))
    h = direct+rev
    bill = w*h+sum(x*float(menu[i//n][1]) for i, x in enumerate(k))
    surplus = benefit(q, a, b)-bill
    for key, x in dict(Q=q, bill=bill, surplus=surplus, direct=direct, H=h, review=rev).items():
        account(sol[key], x)
    require(len(sol['z']) == len(sol['pi']) == n)
    for zd, x in zip(z, sol['z']):
        account(zd, x)
    close(h, min(bounds[1], max(h, bounds[0])))
    pi = sol['pi']
    if not trade:
        require(q == h == sum(k) == bill == surplus == sum(z) == 0)
        require(all(sol[key] == 0 for key in ('Q','H','direct','review','bill','surplus','gap')))
        require(sol['z'] == z and min(pi) > 0 and bundle(pi)[0] >= a-eps)
        require(all(x <= float(v)+eps for x, v in zip(pi, initial)))
    else:
        require(q > 0 and sol['Q'] > 0)
        for d, x in enumerate(z):
            account(pi[d], (a-b*q)*(q/x)**2/n)
    # A review hour earns the residual after rent. Idle hours earn w.
    wages, gap = [], 0.
    for (y, mu), l in zip(hh, work):
        earned = [p*v for p, v in zip(pi, y)]
        hours = l[:]
        if t:
            require(len(hh)==1)
            earned += [(pi[d]-float(r)/v)/t for m,r in menu for d,v in enumerate(m)]
            hours += [t*v*x for x,v in zip(k,[v for m,_ in menu for v in m])]
        u = max(w, *earned)
        wages.append(u)
        require(sum(hours) <= mu+eps)
        gap += (u-w)*mu-sum(x*(p-w) for x,p in zip(hours,earned))
        for x, p in zip(hours, earned):
            if x > TOL['compare']:
                close(p, u)
        if u > w+TOL['compare']:
            close(sum(hours), mu)
    if not t:
        for i, x in enumerate(k):
            j,d = divmod(i,n)
            y,r = menu[j]
            gain = pi[d]*y[d]-float(r)
            box = a*a/(2*b*float(r))
            require(x <= box+eps)
            gap += max(0., gain)*box-x*gain
            if x > TOL['compare']:
                close(gain, 0.)
    if endpoint:
        account(gap, 0.)
    else:
        require(0 <= sol['iterations'] < TOL['iterations'] and 0 <= sol['gap'] <= TOL['gap'])
        account(sol['gap'], gap)
    require(len(sol['wages']) == len(hh))
    for u, x in zip(wages, sol['wages']):
        account(u, x)
    for key in ('Q', 'surplus'):
        close(sol[key], reference[key])
    for zd, x in zip(z, reference['z']):
        close(zd, x)
    if trade:
        for x, y in zip(pi, reference['pi']):
            close(x, y)
    for u, x in zip(wages, reference['wages']):
        close(u, x)


def run_case(name, args):
    hh, menu, t, w, a, b = args
    c, v = prices(hh, menu, t, w)
    row = dict(parameters=dict(humans=hh, menu=menu, review=t, outside=w, intercept=a, slope=b),
               trade=viable(v, a))
    sol = row['planner'] = planner(*args)
    if not t:
        row['machine_prices'] = list(map(float, c))
        row['machine_cost'] = bundle(c)[0]
        row['machine_trade'] = viable(c, a)
        best = [max(v*k for v,k in zip(y,c)) for y,_ in hh]
        row['best_at_machine_prices'] = list(map(float, best))
        if row['trade']:
            if max(best) > rat(w):
                require(sol['H'] > 0)
            else:
                require(row['machine_trade'])
                if max(best) < rat(w):
                    close(sol['H'], 0)
    if len(hh) == 1:
        pred = row['clearing'] = predict(*args)
        lo, hi = pred['hours']
        close(sol['Q'], pred['Q'])
        close(sol['surplus'], pred['surplus'])
        close(sol['wages'][0], pred['wage'])
        for x, y in zip(sol['z'], pred['z']):
            close(x, y)
        if row['trade']:
            close(float(a)-b*sol['Q'], pred['unit_cost'])
        if hi > lo:
            if not t:
                full = tied_work(hh, c, pred['z'], rat(w))
            else:
                require(name == 'review_tie')
                full = [[0., (hi-lo)/(1-6*float(t))]]
            row['endpoint_checks'] = [
                witness(args, pred['z'], plan, list(map(float, v)), [w])
                for plan in ([[0.]*len(v)], full)]
    elif name in ('pair_A', 'pair_AA'):
        lo, hi = .4, .8
        row['endpoint_checks'] = [
            witness(args, [80/9, 80/27], [[0., h], [0., .4]], [1/9, 1.], [1, 6])
            for h in (0., .4)]
    elif not row['trade'] or max(best) < rat(w):
        lo = hi = 0.
    elif max(best) == rat(w):
        _, _, z = demand(c, a, b)
        full = tied_work(hh, c, z, rat(w))
        lo, hi = 0., sum(map(sum, full))
        row['endpoint_checks'] = [
            witness(args, z, plan, list(map(float, c)), [w]*len(hh))
            for plan in ([[0.]*len(v) for _ in hh], full)]
    elif not row['machine_trade']:
        # Both specialists produce directly at the outside wage, below their caps.
        _, q, z = demand(v, a, b)
        require(v == [F(1,6)]*2 and z == [q,q] and q/6 < .4)
        lo = hi = q/3
        close(sol['Q'], q)
        close(sum(sol['AI_by_model_task']), 0)
    else:
        # Remaining pair fixtures have strict bids and full use of each entrant.
        lo = hi = .4 if name in ('pair_AG', 'pair_AG_equal') else .8
    row['hours'] = [lo, hi]
    return row


def check_row(name, args, row, fresh):
    ref = fresh['planner']
    if 'endpoint_checks' in fresh:
        ref = fresh['endpoint_checks'][0]
        require(len(row['endpoint_checks']) == 2)
        for plan, h in zip(row['endpoint_checks'], fresh['hours']):
            validate(args, plan, [h,h], ref, endpoint=True)
            require(abs(plan['H']-h) <= TOL['feasibility'])
    validate(args, row['planner'], fresh['hours'], ref)
    if name in ('pair_A','pair_AA'):
        for sol in [row['planner']]+row['endpoint_checks']:
            x = sol['work'][0][1]
            target = [0, x, 0, .4, 80/81, 76/135-x] + ([0, 0] if name=='pair_AA' else [])
            for got, want in zip(sum(sol['work'], [])+sol['AI_by_model_task'], target):
                close(got, want)
            close(sol['bill'], 158/81)
            close(sol['surplus'], 362/81)


def suite(inputs):
    rows = {}
    for name, *args in inputs:
        try:
            row = rows[name] = run_case(name, args)
            check_row(name, args, row, row)
        except Exception as error:
            raise RuntimeError(name) from error
    return rows


def experiment():
    rows = suite(cases())
    for label, sign in [('1.4999', -1), ('1.5', 0), ('1.5001', 1)]:
        row = rows['rent_'+label]
        exact = 6*F(label)/9-1
        require((exact > 0)-(exact < 0) == sign)
        close(float(exact)+1, row['best_at_machine_prices'][0])
        row['exact_entry_margin'] = str(exact)
    for k in ('AB', 'pair_AB', 'pair_AB_equal', 'AB_equal'):
        close(rows[k]['planner']['H'], 0)
    for k in ('tie_small', 'rent_1.5', 'tie_double'):
        require(len(rows[k]['endpoint_checks']) == 2, k)
    for k in ('below', 'equal'):
        close(rows[k]['planner']['Q'], 0)
    require(rows['human_entry']['planner']['Q'] > 0)
    ex = rows['C_example2']['planner']
    close(ex['Q'], 1/3)
    close(ex['H'], 1)
    close(sum(ex['AI_by_model_task']), 0)
    for x in ex['pi']:
        close(x, 1/3)
    for k, v in {'pair_B': .8,
                 'pair_G': .8, 'pair_GG': .8, 'pair_AG': .4, 'pair_AG_equal': .4,
                 'rent_1.4999': 0, 'rent_1.5001': .8}.items():
        close(rows[k]['planner']['H'], v)
    for k in ('AA', 'AG', 'AG_equal', 'GG', 'A', 'B', 'G'):
        close(rows[k]['planner']['H'], .8)
    for t in (.02, .1):
        sol = rows[f'review_{t}']['planner']
        close(sol['review'], sol['H'])
        require(sol['H'] > .2)
    for t in (.04, .05, .06):
        sol = rows[f'review_{t}']['planner']
        close(sol['H'], .8)
        require(.01 < sol['review'] < .79)
    close(rows['review_0.2']['planner']['review'], 0)
    close(rows['review_0.2']['planner']['H'], .8)
    for k in ('GG', 'G'):
        require(bundle([1/6, 1])[0] > rows[k]['machine_cost'] >
                bundle([1/6, 1/6])[0] > rows['AB']['machine_cost'])
    extra = suite(regressions())
    regression_checks(rows, extra)
    return dict(tolerances=TOL, rho=-1, results=rows, regressions=extra, coordination=coordination())


def regression_checks(rows, extra):
    for k in ('below', 'equal', 'asym_below','asym_equal','pair_zero'):
        row = (rows if k in rows else extra)[k]
        require(not row['trade'] and not row['machine_trade'])
        require(row['hours'] == [0, 0])
        if 'clearing' in row:
            pred = row['clearing']
            require(pred['Q'] == pred['low'] == pred['high'] == pred['surplus'] == 0)
            require(pred['hours'] == [0,0] and not any(pred['z']) and pred['wage'] == 1)
    for k, expected in [('asym_above',1e-6), ('asym_tiny',1e-13), ('third_above',4e-6)]:
        row = extra[k]
        require(row['trade'] and not row['machine_trade'])
        asymmetric = k.startswith('asym')
        hours = expected*(9/8 if asymmetric else 1/3)
        for field in ('planner', 'clearing'):
            sol = row[field]
            require(abs(sol['Q']/expected-1) < 1e-12 and sol['surplus'] > 0)
            for x, multiplier in zip(sol['z'], [1.5,.75] if asymmetric else [1,1]):
                require(abs(x/expected-multiplier) < 1e-12)
        for x in row['hours']+[row['planner'][key] for key in ('direct','H','bill')]:
            require(abs(x/hours-1) < 1e-12)
    for k, hours in [('near_-1', 0.), ('near_1', .8)]:
        row = extra[k]
        pred = row['clearing']
        require(row['hours'] == pred['hours'] == [hours, hours])
        require(pred['low'] == 0 and ((pred['high'] > .8 and pred['wage'] > 1) if hours
                                     else (pred['high'] == 0 and pred['wage'] == 1)))
        close(row['planner']['H'], hours)
    inactive = extra['inactive']['clearing']
    require(abs(inactive['wage']-1.2) < 1e-14 and inactive['low']==0 < .8 < inactive['high'])
    close(sum(extra['inactive']['planner']['AI_by_model_task'][2:4]), 0)
    for name, hi in [('double_human',1), ('shared_task',.5)]:
        require(extra[name]['hours'] == [0., hi])
    for k in ('pair_entry','pair_machine_equal'):
        row = extra[k]
        require(not row['machine_trade'] and row['trade'] and row['planner']['H'] > 0)
    for k in ('AB','review_0.02','review_0.1','review_before'):
        close((rows if k in rows else extra)[k]['planner']['direct'], 0)
    for k in ('review_0.04','review_0.05','review_0.06','review_reentry'):
        sol = (rows if k in rows else extra)[k]['planner']
        require(min(sol['direct'],sol['review']) > .01)
        close(sol['H'], .8)
    close(rows['review_0.2']['planner']['direct'], .8)
    tie = extra['review_tie']
    require(.45 < tie['hours'][0] < .46 and tie['hours'][1] == .8)
    low, high = tie['endpoint_checks']
    require(low['direct']==0 and high['direct'] > .43 and high['review'] < low['review'])


def compare_fields(got, expected):
    if isinstance(expected, dict):
        require(got.keys() == expected.keys())
        for k in expected:
            compare_fields(got[k], expected[k])
    elif isinstance(expected, list):
        require(len(got) == len(expected))
        for x, y in zip(got, expected):
            compare_fields(x, y)
    elif isinstance(expected, float):
        require(abs(got-expected) <= 1e-12, got, expected)
    else:
        require(got == expected, got, expected)


def check_saved(saved, fresh):
    require(saved.keys() == fresh.keys())
    for k in ('tolerances','rho','coordination'):
        compare_fields(saved[k],fresh[k])
    for section, inputs in [('results',cases()), ('regressions',regressions())]:
        require(saved[section].keys() == fresh[section].keys())
        for name, *args in inputs:
            row, ref = saved[section][name], fresh[section][name]
            require(row.keys() == ref.keys(), name)
            for k in row:
                if k not in ('planner', 'endpoint_checks'):
                    if k == 'parameters':
                        require(row[k] == ref[k], name)
                    else:
                        compare_fields(row[k],ref[k])
            check_row(name,args,row,ref)
    regression_checks(saved['results'],saved['regressions'])


if __name__ == '__main__':
    result = experiment()
    out = Path(__file__).with_name('results.json')
    data = json.dumps(result, default=float, allow_nan=False, indent=2, sort_keys=True)+'\n'
    if sys.argv[1:] == ['--check']:
        check_saved(json.loads(out.read_text()), json.loads(data))
    elif not sys.argv[1:]:
        out.write_text(data)
    else:
        raise SystemExit('usage: study.py [--check]')
    print('PASS', len(result['results']), 'cases,', len(result['regressions']), 'regressions, max original gap',
          max(r['planner']['gap'] for r in result['results'].values()))
