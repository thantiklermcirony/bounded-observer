"""R49 two currents. Exact rational certificates and an oblique propagation diagnostic.

Run with Python 3. No third-party packages. The theorem is in README.md.
"""
from fractions import Fraction as Q
from math import isqrt, sqrt, atanh, asinh, sinh, cosh, tanh

def root(x):
    assert x >= 0
    den = 10**30
    n = isqrt((x.numerator*den**2)//x.denominator)
    l, h = Q(n, den), Q(n+1, den)
    assert l*l <= x < h*h
    return l, h


def fmt_bracket(l, h, digits=12):
    den = 10**digits
    a, b = (l*den)//1, -((-h*den)//1)
    assert 0 <= Q(a, den) <= l <= h <= Q(b, den)
    return f"[{a//den}.{a%den:0{digits}d}, {b//den}.{b%den:0{digits}d}]"


def coflow(r0, r1, eta):
    x, y, e = map(Q, (r0, r1, eta))
    z, q = x+y, (y-x)/2
    A, B, D = (1+e)/2, (3-e)/2, (9+e)/2
    assert A*D-B*B == 4*e
    m0, m1 = 2+A*x+B*y, 2+B*x+D*y
    assert m1-m0 == 2*z+2*(1+e)*q
    f = 2*z+(z+q)**2+e*q**2
    assert x*m0+y*m1-f == (z+q)**2+e*q**2
    l, h = m0/x - A, m1/y - D
    assert (l*h-B**2)*x*y == 4+(3-e)*z
    if e <= 3+4/z:
        assert min(m0, m1, l, h) > 0
    if min(m0, m1) <= 0:
        assert e > 3+4/z
        return None
    a, b2, d = A*x/m0, B*B*x*y/(m0*m1), D*y/m1
    assert a*d-b2 == 4*e*x*y/(m0*m1)
    assert (1-a)*(1-d)-b2 == (4+(3-e)*z)/(m0*m1)
    if x == y:
        den = (2+z)*(2+3*z)
        assert a+d == z*(5+e+(3+e)*z)/den
        assert a*d-b2 == e*z*z/den
    return a, b2, d


def critical(a, b2, d):
    """Bracket the maximal relative speed on the central determinant boundary."""
    assert 0 < a < 1 and 0 < d < 1 and 0 < b2 < a*d
    assert b2 <= (1-a)*(1-d)
    def y(x):
        return d-b2/(a-x)
    def slope2(c, x):
        return x*((1-x)/(c-x))**2
    def diff(x):
        return slope2(a, x) - slope2(d, y(x))
    l, h = Q(0), a-b2/d
    assert diff(l) < 0 < diff(h)
    for _ in range(100):
        m = (l+h)/2
        if diff(m) <= 0:
            l = m
        else:
            h = m
    assert diff(l) <= 0 <= diff(h)
    def rel(v, w):
        return (v+w)/(1+v*w)
    lo = rel(root(l)[0], root(y(h))[0])
    hi = rel(root(h)[1], root(y(l))[1])
    assert hi-lo < Q(1, 10**24)
    return lo, hi, float((l+h)/2), float(y((l+h)/2))


def rational_cases():
    n = 0
    for z in (Q(1, 100), Q(1, 2), Q(1), Q(2), Q(20)):
        for x in (Q(1, 100), Q(1, 4), Q(1, 2), Q(9, 10)):
            for e in (0, Q(1, 10), 1, 2, 3, 4, 7, 3+4/z, 9, 100):
                coflow(z*(1-x), z*x, e)
                n += 1
    print(n, 'exact coflow and equation-of-state checks, including threshold cases')
    print('Balanced z=1. Squared speeds and critical relative speed.')
    for e in (Q(1, 10), 1, 2, Q(299, 100), 3, 4, 7):
        a, b2, d = coflow(Q(1,2), Q(1,2), e)
        gap = sqrt(float((a-d)**2+4*b2))
        slow, fast = (float(a+d)-gap)/2, (float(a+d)+gap)/2
        if e == 3:
            assert b2 == 0
            result = 'decoupled, every subluminal drift'
        else:
            lo, hi, _, _ = critical(a, b2, d)
            result = fmt_bracket(lo, hi)
        print(f'eta={str(e):>6}   {slow:.8f}  {fast:.8f}   {result}')

    # z=1, equal proper densities, eta=1, two stream velocities +/- 1/2.
    # For phase speed c=t/2 the quartic is P(t)/1280. Check five distinct
    # points to identify it, then prove the real root count by exact division.
    a, b2, d = coflow(Q(1,2), Q(1,2), 1)
    assert (a, b2, d) == (Q(1,6), Q(1,60), Q(1,2))
    P = list(map(Q, [-48,160,-184,-40,67]))
    def ev(t):
        return sum(v*t**i for i, v in enumerate(P))
    for t in map(Q, range(5)):
        v, c = Q(1, 2), t/2
        p = ((c-v)**2-a*(1-c*v)**2)*((c+v)**2-d*(1+c*v)**2)
        assert 1280*(p-b2*(1-c*v)**2*(1+c*v)**2) == ev(t)
    # Sturm chain, coefficients in ascending order.
    seq = [P, [i*P[i] for i in range(1, len(P))]]
    while len(seq[-1]) > 1:
        rem, div = list(seq[-2]), seq[-1]
        while len(rem) >= len(div):
            k, t = len(rem)-len(div), rem[-1]/div[-1]
            for i, v in enumerate(div):
                rem[k+i] -= t*v
            while rem and rem[-1] == 0:
                rem.pop()
        assert rem
        seq.append([-v for v in rem])
    def changes(sign):
        vals = [p[-1]*sign**(len(p)-1) for p in seq]
        return sum(a*b < 0 for a,b in zip(vals,vals[1:]))
    assert changes(-1)-changes(1) == 2
    print('eta=1, speeds +1/2 and -1/2. Sturm sign changes at -inf and +inf:',
          changes(-1), changes(1), '=> 2 real roots, 2 nonreal.')


def oblique_example():
    # Numerical diagnostic at a relative rapidity beyond the longitudinal
    # resonance. Choose the ray by the monotone equation in the proof.
    a, b2, d = map(float, coflow(Q(1, 2), Q(1, 2), 1))
    q, r = atanh(sqrt(a)), atanh(sqrt(d))
    rapidity = 2*(q+r)
    l, h = .01, 1.
    def rapidities(mu):
        return asinh(sinh(q)/mu), asinh(sinh(r)/mu)
    for _ in range(65):
        m = (l+h)/2
        if sum(rapidities(m)) > rapidity:
            l = m
        else:
            h = m
    mu = (l+h)/2
    t, u = rapidities(mu)
    assert abs(t+u-rapidity) < 1e-12
    def sig(c, t):
        w = c*cosh(t)-mu*sinh(t)
        return w/sqrt(1-c*c+w*w)
    assert abs(sig(0., t)+sqrt(a)) < 1e-13
    assert abs(sig(0., -u)-sqrt(d)) < 1e-13
    print('Oblique check at relative speed %.9f, ray cosine %.9f' %
          (tanh(rapidity), mu))
    # Interior determinant is negative at zero, positive at light speed.
    for c in (-1., 0., 1.):
        determinant = (sig(c, t)**2-a)*(sig(c, -u)**2-d)-b2
        assert abs(determinant-(((1-a)*(1-d) if c else 0.)-b2)) < 1e-12


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    rational_cases()
    oblique_example()
