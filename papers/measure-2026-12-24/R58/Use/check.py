"""Second autonomous gate. Rational bounds, then a separate numerical check.
Python 3 standard library. The last test compares a smooth bend with the exact
geodesic formula by integrating its two second-order equations.
"""
from fractions import Fraction as Q
from math import cos, exp, pi, sin

if not __debug__:
    raise RuntimeError("Enable assertions")


def bounds():
    start = Q('1.27')
    uerr, derr = Q('4e-7'), Q('1e-5')
    # Free-clock envelope using log(t/start) <= (t-start)/start.
    err = uerr + derr/2 + derr*(Q('2.4')-start)
    assert err < Q('2e-5') and start*derr < 1
    assert (start-Q('1.25'))/start > Q('.015')+uerr+derr/2
    assert start < Q('1.77') < Q('1.8') < Q('1.98')
    assert Q('6e-7')-Q('5e-7') == Q('1e-7')
    # Bounds on a nonnegative bend of width W and angle in [1/2, 11/20].
    W = Q('.01')
    lo, hi = Q('.50'), Q('.55')
    assert lo < Q('3.14')/6 < Q(22, 7)/6 < hi
    kmax = 2*hi/W
    assert kmax == 110
    assert 1-kmax*Q('.008') == Q('.12')
    smin, cmin = lo-lo**3/6, 1-hi**2/2
    blank = Q('.0002')
    bend = (blank+W*hi)/cmin
    duration = (W+blank*hi)/cmin
    assert bend < Q('.007')
    assert duration < Q('.012')
    assert cmin/(1+kmax*Q('.008')) > Q('.45')
    # Offset of U_i relative to log(2) is -W/2.
    assert -Q('.01')+err < -W/2
    later = Q('.02')/Q('2.02')-err
    assert later > Q('.0098') > -W/2+duration
    assert 1/Q('2.4')-derr > 0
    print('Peak |b| upper during turn', float(bend))
    print('Reference-clock gate width upper', float(duration))
    print('Gate confined to 1.98 < t < 2.02')
    # U-U_f at 2.02 is below .09. At 2.4 and forever after it exceeds .11.
    assert Q('.01')+err < Q('.09')
    assert cmin*(Q('.4')/Q('2.4')-err+W/2-duration) > Q('.11')
    assert blank/cmin < Q('0.00025')
    read = Q('.09')*lo-blank/cmin
    threshold, noise = Q('.022'), Q('.020')
    assert read > Q('.044')
    assert blank+noise < threshold < read-noise
    print('Active b lower at earliest read', float(read))
    print('Worst inactive upper, threshold, active lower with error',
          float(blank+noise), float(threshold), float(read-noise))
    assert smin*(1-start*derr) > Q('.479')
    assert smin**2 > Q('.229')
    # Integral over [2.1,2.3] and unit periods in the three spatial coordinates.
    action = Q('.2')/2*Q('2.1')*(1/Q('2.3')-derr)**2
    assert action*smin**2 > Q('.009')
    print('Lower b contribution to matter action, t in [2.1,2.3]', float(action*smin**2))
    print('Rational bounds passed.')


def step(x):
    """C-infinity transition and its derivative."""
    if x <= 0:
        return 0., 0.
    if x >= 1:
        return 1., 0.
    a, b = exp(-1/x), exp(-1/(1-x))
    return a/(a+b), a*b/(a+b)**2*(1/x**2+1/(1-x)**2)


def bend_check(angle, b0):
    # In numerical units W=1. u is the actual U offset in units of W.
    # The independent parameter is (U_* - U_i)/W.
    def ode(state):
        u, b, p, q = state
        f, df = step(2*min(u, 1-u))
        k, dk = 2*angle*f, (4 if u < .5 else -4)*angle*df
        H = 1+k*b
        return p, q, -(dk*b*p*p+2*k*p*q)/H, H*k*p*p

    def shift(state, s, drift):
        return tuple(x+s*y for x, y in zip(state, drift))

    n = 1600
    dt = 1/n
    state = (0., b0/.01, 1., 0.)
    for _ in range(3*n//2):
        a = ode(state)
        b = ode(shift(state, dt/2, a))
        c = ode(shift(state, dt/2, b))
        d = ode(shift(state, dt, c))
        state = shift(state, dt/6, [w+2*x+2*y+z for w, x, y, z in zip(a,b,c,d)])
    u, b, p, q = state
    assert u > 1
    assert abs(p-cos(angle)) < 1e-9 and abs(q-sin(angle)) < 1e-9
    assert abs(p*p+q*q-1) < 1e-9
    return q*q


if __name__ == '__main__':
    bounds()
    print('Independent numerical geodesic check (not a proof)')
    for a in (0., .5, pi/6, .55):
        fractions = [bend_check(a, b) for b in (-.0002, 0., .0002)]
        print('Angle %.8f, outgoing fraction for three blanks:' % a,
              *(format(x, '.8f') for x in fractions))
