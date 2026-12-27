"""R296. Exact threshold bracket and numerical checks for Ready.md.

The bracket uses integer arithmetic. The intervening optimal schedules
are computed by bisection using the unique stationary point proved in
the text. The floating checks are examples, not the continuum proof.
"""

from cmath import exp, phase
from fractions import Fraction as F
from math import isqrt, sqrt


ORDERS = (2, 3, 4, 6)
SIGNS = (1, -1, 1, -1)


def exact_threshold():
    # For h=sqrt((1+x)^2+x^2), multiply L' by 8 x^3 (1+x)^2 h.
    # The result is a h-b, with a,b below positive at both test points.
    def sign(x):
        h2 = (1+x)**2+x*x
        a = (1+x)**2*(2+4*(2*x*x-1)/(1-x*x)**2)
        b = 2*(1+x)*h2-x*x
        assert a > 0 and b > 0
        return a*a*h2-b*b

    lo, hi = F("0.7086863067690"), F("0.7086863067691")
    assert sign(lo) < 0 < sign(hi)

    def root_bounds(x):
        y = 1+(x/(1+x))**2
        scale = 10**22
        a = isqrt(scale**2*y.numerator//y.denominator)
        return F(a, scale), F(a+1, scale)

    # x^2(1-x^2) decreases here. The numerator in the second term grows.
    low = 1/(4*lo**2*(1-lo**2))+(root_bounds(lo)[0]-1)/(8*hi**2)
    high = 1/(4*hi**2*(1-hi**2))+(root_bounds(hi)[1]-1)/(8*lo**2)
    a, b = F("0.0399195107335"), F("0.0399195107337")
    assert a < 1-1/low**2 < 1-1/high**2 < b
    print("Exact failure threshold between 0.0399195107335 and 0.0399195107337.")


def bisect(fn, lo, hi):
    assert fn(lo) <= 0 <= fn(hi)
    for _ in range(60):
        mid = (lo+hi)/2
        if fn(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


T0 = bisect(lambda t: 25*t-1-47*t*t-9*t**3, 0., .1)


def masses(t, u):
    x, v = sqrt((1+u)/2), sqrt(1-u*u)
    z = complex(x, sqrt((1-u)/2))
    gamma = (1+(1-4*u)*t)/(4*(1-u))
    R = ((1+2*u)*t-1)/(2*v*v)
    A = complex((1+t)/(4*(1+u)), -t-gamma-R*x-t/(2*x))
    B = z**(-4)*complex(R, t/v)
    return z, gamma, A, B, R


def derivative(t, u):
    z, gamma, A, B, R = masses(t, u)
    x, v2 = z.real, 1-u*u
    da = -A.real/(1+u)
    dg = (1-3*t)/(4*(1-u)**2)
    de = (-dg-t*x/v2+(1-(1+2*u)*t)*(1/(8*x*v2)+x*u/v2**2)
          +t/(8*x**3))
    dj, df = -dg-da, (1-t)/sqrt(v2)+B.imag*u/v2
    return (A.imag/abs(A)*(de-A.imag*da/(abs(A)+A.real))
            +B.imag/abs(B)*(df-B.imag*dj/(abs(B)+B.real)))


def solve(t):
    lo = t/(1-t)
    u = lo if t == T0 else bisect(lambda x: derivative(t, x), lo, .06)
    z, gamma, A, B, R = masses(t, u)
    return u, gamma+abs(A)+abs(B)


def polynomial(t, u):
    z, gamma, A, B, R = masses(t, u)
    x, v2 = z.real, 1-u*u
    h3 = A.imag/abs(A)
    S, C = (1-A.real/abs(A)-h3)/2, (1+A.real/abs(A)-h3)/2
    h0 = (C+u*S+x*h3-R/abs(B))/(2*v2)
    h6 = u*h0+S/2+h3/(4*x)-t/(2*v2*abs(B))
    return h0, S-h6, h3, C-h0, h6


def perfect_weights():
    u = T0/(1-T0)
    x = sqrt((1+u)/2)
    s = 3/(4*x)+1/(4*(1+x))
    slope = -(3/x**2+1/(1+x)**2)/(16*x)
    raw = (.5-slope/4, 1., (s-u*slope)/2, -slope/4)
    assert abs(((s-u*slope)/2-.5)/sum(raw)-T0) < 2e-14
    return [a/sum(raw) for a in raw]


def check(t):
    u, L = solve(t)
    z, gamma, A, B, R = masses(t, u)
    nodes = (1., 1j, -1j, z, z.conjugate())
    coeff = (gamma, A/2, A.conjugate()/2, B/2, B.conjugate()/2)
    # A diagonal five-level generator and a fixed one-dimensional detector.
    energies = [-2*phase(q) for q in nodes]
    psi = [sqrt(abs(c)/L) for c in coeff]
    phi = [p*exp(-1j*phase(c)) for p, c in zip(psi, coeff)]
    assert max(energies)-min(energies) <= 2*phase(-1.)
    for v in (psi, phi):
        assert abs(sum(abs(x)**2 for x in v)-1) < 1e-13
    for n, expected in zip((0,)+ORDERS, (1., t, -t, t, -t)):
        direct = sum(q.conjugate()*p*exp(-.5j*n*E)
                     for p, q, E in zip(psi, phi, energies))
        assert abs(direct-expected/L) < 2e-13
    if t == T0:
        assert abs(L-1) < 2e-14
        return perfect_weights()
    assert A.imag > 0 and B.imag > 0 and abs(derivative(t, u)) < 1e-12
    h0, h2, h3, h4, h6 = polynomial(t, u)
    h = (h2, h3, h4, h6)
    D = sum(map(abs, h))
    assert h0 > 1 and all(c*s < 0 for c, s in zip(h, SIGNS))
    assert abs(h0-t*D-L) < 2e-13

    def H(q):
        return h0+sum(c*q**n for c, n in zip(h, ORDERS))

    for q, c in zip(nodes, coeff):
        assert abs(H(q)-c.conjugate()/abs(c)) < 2e-13
    x = z.real
    alpha = 64*h0*h6
    beta = (1+2*x)*alpha
    xi = -2*h3*(h2+h4-3*(h0+h6))/(x*x)
    assert min(alpha, beta, xi) > 0
    for i in range(65):
        y = i/64
        left = 1-abs(H(complex(y, sqrt(1-y*y))))**2
        right = y*(1-y)*(y-x)**2*(alpha*y*y+beta*y+xi)
        assert abs(left-right) < 2e-12
    return [abs(c)/D for c in h]


def schedule(epsilon):
    # Avoid inverting a nearly flat endpoint outside the allowed interval.
    if epsilon == 0:
        t = T0
    elif epsilon >= 1-1/solve(0.)[1]**2:
        t = 0.
    else:
        t = bisect(lambda y: epsilon-1+1/solve(y)[1]**2, 0., T0)
    u, L = solve(t)
    return (t/L)**2, check(t)


if __name__ == "__main__":
    exact_threshold()
    last = 2.
    for i in range(101):
        t = T0*i/100 if i < 100 else T0
        length = solve(t)[1]
        assert length < last
        check(t)
        last = length
    print("101 five-level checks including both endpoints.")
    print("Failure cap    Pooled floor     Draw probabilities at 1, 1.5, 2, 3")
    for epsilon in (0., .0001, .001, .005, .01, .02, .03, .039, .04):
        floor, w = schedule(epsilon)
        print(f"{epsilon:11.6f}   {floor:.11f}    " + "  ".join(f"{p:.8f}" for p in w))
