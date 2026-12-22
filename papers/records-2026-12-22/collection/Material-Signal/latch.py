"""Finite checks for Latch.md. Exact fractions for inequalities, RK4 for illustration."""
from fractions import Fraction as F
from math import sin, cos, exp


def rigor():
    w, beta = F(1, 4), F(1, 8)
    assert w + beta / (1 + w) == F(7, 20)
    r0, r1 = F(59, 20), F(61, 20)
    a, b = F(49, 10), F(51, 10)
    d = b - a
    left, right = r0 - d, r1 + d
    assert F(27, 10) < left < right < F(33, 10)
    assert F(1, 4) < left - a/2 < right - a/2 < F(5, 6)
    assert 1 < left + a/2 < right + a/2 < 16 - 1
    print('radial domain on gate entry', left, right)
    print('outgoing shell arguments', left-a/2, right-a/2)
    print('sound speed squared at background', w, 'through', w + beta/(1+w))
    # Integral of the unit-height symmetric gate, using reflection on each ramp
    mass = F(3, 20)
    u = beta*d*d/2
    assert u == F(1, 400)
    # I = int C(mass-C) where C is the running gate area
    lo_i = mass**3/6
    hi_i = lo_i + (d-mass)*mass**2/4
    lo = beta*mass - beta**2*hi_i
    hi = beta*mass - beta**2*(1-u)*lo_i
    assert 0 < beta*mass*(1-u) <= lo <= hi <= beta*mass
    print('gain bracket', lo, hi)
    print('first derivative lower, weak gravity limit', lo/r1)
    print('copy derivative lower, weak gravity limit', lo*lo/r1)
    assert lo/r1 > F(1, 200)
    assert lo*lo/r1 > F(1, 10000)
    # Hyperbolic margin in the entire homogeneous gate
    assert F(7, 20) < 1 and F(1, 4) < F(1, 3)
    return float(lo), float(hi)


def step(t):
    if t <= 0:
        return 0.
    if t >= 1:
        return 1.
    x, y = exp(-1/t), exp(-1/(1-t))
    return x/(x+y)


def gate(t):
    # t = time since gate entry
    return step(20*t)*step(20*(.2-t))


def step_slope(t):
    # support is flat at both ends, skip values far below machine precision
    if not 1.e-5 < t < 1-1.e-5:
        return 0.
    v = step(t)
    return v*(1-v)*(t**-2+(1-t)**-2)


def slope(t):
    return 20*(step_slope(20*t)*step(20*(.2-t))-step(20*t)*step_slope(20*(.2-t)))


def solve(rhs, x, n):
    h = .2/n
    def add(x, f, s):
        return tuple(u+s*v for u, v in zip(x, f))
    for i in range(n):
        t = i*h
        a = rhs(t, *x)
        b = rhs(t+h/2, *add(x, a, h/2))
        c = rhs(t+h/2, *add(x, b, h/2))
        d = rhs(t+h, *add(x, c, h))
        x = tuple(u+h*(k+2*l+2*m+r)/6 for u,k,l,m,r in zip(x,a,b,c,d))
    return x


def linear(n):
    return solve(lambda t,u,v:(v,gate(t)*(1-u)/8), (0.,0.), n)[1]


def copy(z,n):
    # Exact local nonlinear copy equations reparametrized by the material clock.
    # Initial P=1 is for a device check only. The coupled PDE determines P otherwise.
    def rhs(t,r,s,p):
        assert p > .9
        mismatch = z - sin(r)
        return (s/p, gate(t)*mismatch*cos(r)/(8*p), -slope(t)*mismatch**2/(16*p))
    r,s,p = solve(rhs, (0.,0.,1.), n)
    assert abs(p*p+s*s-1) < 1.e-11
    return s,p


if __name__ == '__main__':
    lo,hi=rigor()
    g=linear(2048)
    assert lo < g < hi and abs(g-linear(1024)) < 1.e-11
    print('RK4 linear gain %.10f'%g)
    print('r=3 linear write %.10f copy %.10f'%(g/3,g*g/3))
    for z in (0.,.05,.1):
        s,p=copy(z,2048)
        assert abs(s-copy(z,1024)[0])<1.e-11
        assert abs(s+copy(-z,2048)[0])<1.e-11
        if z>0:
            assert s>0 and p<1
        print('copy check z=%.2f S=%.10f P=%.10f'%(z,s,p))
    assert abs(copy(1.e-4,1024)[0]/1.e-4-g)<1.e-10
    print('copy energy, reversed signs, small-signal slope checked')
