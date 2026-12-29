"""Unequal split verification. Python 3.9+, stdlib only. All tests use integers or fractions."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

Q = F('4432740874549.75925152162534256827')
RADIUS = F('1e-14')
EPS, TAU, BETA = F(1, 100), F(1, 20), F(5003, 10000)
SITES = (50102179581, 25054298045, 25054298044, 25054298045)
SCALE = 10**92
GRID = 10**64


def require(ok):
    if not ok:
        raise ArithmeticError("failed certificate")


def power(x, k, upper):
    """Outward bound on SCALE*x**k for positive rational x, integer k >= 1."""
    def div(a, b):
        return -((-a)//b) if upper else a//b

    base = div(x.numerator*SCALE, x.denominator)
    acc = SCALE
    while k:
        if k % 2:
            acc = div(acc*base, SCALE)
        base = div(base*base, SCALE)
        k //= 2
    return acc


@lru_cache(None)
def rates(n):
    # Locate n**beta / h on a rational grid, h=floor(sqrt(n)).
    # Compare 10000th powers after dividing out h**10000.
    h = isqrt(n)
    require(h > 0 and BETA == F(5003, 10000))
    target = [n**3*power(F(n, h*h), 5000, up) for up in (False, True)]

    def below(m):
        x = F(m, GRID)
        if power(x, 10000, True) < target[0]:
            return True
        require(power(x, 10000, False) > target[1])
        return False

    lo, hi = GRID, 2*GRID
    require(below(lo) and not below(hi))
    while hi-lo > 1:
        mid = (lo+hi)//2
        if below(mid):
            lo = mid
        else:
            hi = mid
    return tuple((1-EPS + EPS*F(h*m, GRID))/n for m in (lo, hi))


def cube_root_four():
    l, u = GRID, 2*GRID
    while u-l > 1:
        t = (l+u)//2
        if t**3 < 4*GRID**3:
            l = t
        else:
            u = t
    require(l**3 < 4*GRID**3 < u**3)
    return F(l, GRID), F(u, GRID)


JL, JU = cube_root_four()


def misses(x, j):
    return (1/x+1/(j*x)**2)/2


def root(b, n, r, j):
    """Sandwich the FOC solution for x = sqrt(1+2*z_weak)."""
    rhs = b*(1+r*(n+TAU*b))

    def below(x):
        d = 1-r*b*misses(x, j)
        return d <= 0 or 2*x**3*d*d < rhs

    lo, hi = F(1), F(10**6)
    require(below(lo) and not below(hi))
    for _ in range(205):
        mid = (lo+hi)/2
        if below(mid):
            lo = mid
        else:
            hi = mid
    return lo, hi


def bill(bl, bu, n):
    rl, ru = rates(n)
    # Root increases in b and r and decreases in j.
    xl = root(bl, n, rl, JU)[0]
    xu = root(bu, n, ru, JL)[1]
    require(1 < xl < xu)
    ml, mu = bl*misses(xu, JU), bu*misses(xl, JL)
    dl, du = 1-ru*mu, 1-rl*ml
    require(0 < dl < du)
    lower = (xl*xl+JL*xl-2)/2 + (n+TAU*bl+ml)/du
    upper = (xu*xu+JU*xu-2)/2 + (n+TAU*bu+mu)/dl
    require(0 < lower < upper)
    # Fixed-site envelope derivative of the total bill wrt load.
    slope_low = (TAU+(1+n*rl)*misses(xu, JU))/du**2
    slope_high = (TAU+(1+n*ru)*misses(xl, JL))/dl**2
    return (lower, upper), (slope_low, slope_high)


def show(interval, digits=26):
    # Exact outward decimal display, including for negatives.
    lo, hi = interval
    require(lo <= hi)
    step = 10**digits

    def dec(t):
        return ('-' if t < 0 else '') + f'{abs(t)//step}.{abs(t)%step:0{digits}d}'
    return '[' + dec((lo*step)//1) + ', ' + dec(-((-hi*step)//1)) + ']'


def global_bill(bl, bu, n):
    best, slope = bill(bl, bu, n)
    margins = [bill(bl, bu, t)[0][0]-best[1] for t in (n-1, n+1)]
    require(min(margins) > 0)
    print('N', n, 'bill', show(best), 'neighbor gaps >=',
          *(show((v, v), 18).split(',')[0][1:] for v in margins))
    return best, slope


def diff(a, b):
    return a[0]-b[1], a[1]-b[0]


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def main():
    print('a=1/2 b=2 epsilon=', EPS, 'tau=', TAU, 'beta=', BETA)
    print('Q center', show((Q, Q), 20), 'radius', RADIUS)
    print('Power scale', SCALE, 'grid denominator', GRID, 'FOC bisections 205')
    print('All bills and gaps in total hours. Neighbor order N-1, N+1.')
    for loc in (-1, 1, 0):
        print({-1: 'Left point', 1: 'Right point', 0: 'Closed interval'}[loc])
        l = Q + (loc or -1)*RADIUS
        u = Q + (loc or 1)*RADIUS
        one, full_slope = global_bill(l, u, SITES[0])
        half, half_slope = global_bill(l/2, u/2, SITES[1])
        two = plus(half, half)
        gap = diff(two, one)
        print('equal minus one', show(gap))
        if loc:
            require(gap[0] > 0 if loc < 0 else gap[1] < 0)
            require(gap[1]-gap[0] < F('1e-40'))
        else:
            gap_slope = diff(half_slope, full_slope)
            require(gap_slope[1] < 0)
            print('d(equal minus one)/dQ', show(gap_slope))
            small, _ = global_bill(l/2-44, u/2-44, SITES[2])
            large, _ = global_bill(l/2+44, u/2+44, SITES[3])
            uneven = plus(small, large)
            for label, base in [('one', one), ('equal', two)]:
                saving = diff(base, uneven)
                require(saving[0] > F('1.3e-11'))
                print(label, 'minus unequal', show(saving))
    print('PASS')


if __name__ == '__main__':
    main()
