"""R48 density trigger. Exact rational inequalities, then a phase diagnostic.

The proof is in README.md. No oscillator simulation or sky data fit here.
"""
from fractions import Fraction as F
from math import exp, fsum, isqrt, log, pi, sin, sqrt

A0, C = F('0.00080594'), F('0.00034124')
s, P = 18, 10**90
E, r = P**2, F(1, 10**54)
k2 = (17393*10**42)**4*C/(2*s*P)**2
width, guard = F('1e-10'), F('1e-5')
delta = F('2.1e-20')
pi_upper = F(22, 7)


def bound():
    # The moment at y=1 is kept in the centered square.
    def drift(k):
        n = 3*k+3
        return 72*r*(1+2**n) + F(7000, n)*r*2**n
    rem = drift(2) + 2*drift(1)
    assert rem < F('6e-49')
    assert F('2e-20')**2 + rem < delta**2
    print('Two-moment drift bound %.7g, density rms < %.4g' % (rem, delta))
    # Kinetic packet derivative and effective Ricci difference in units of C.
    assert 12*(delta+F(1, s*E)) + 18*(F('1e-23')+F(1, s*E)) < F('3e-19')
    print('Effective Ricci difference today, central value %.8g' % (-9*C))

    # Log-distance envelope, including an edge shifted just before launch.
    assert 1+F('.7')+F('.7')**2/2+F('.7')**3/6 > 2
    d = F('.71')
    assert F('.7') + 2*width < d
    assert 1+3*d+(3*d)**2/2 > 1/(1-d)
    assert 1+1+F(1, 2)+F(1, 6)+F(1, 24) > F('2.7')
    assert F('2.7')**46 > 1/delta
    edge_cost = 8*2*delta*47*pi_upper/width
    assert edge_cost < F('4.97e-7')
    print('Eight edge errors in state norm <= %.9g' % edge_cost)

    # Lower bounds on the free log-time gaps: ln(4/3)/2 and ln(3)/2.
    assert 3*guard+3*width < F(1, 8) < F(1, 3)
    assert k2 < F('.156')**2
    floor, ceiling = F('.028'), F('.060')
    assert floor**2 < A0 and A0+8*C/(1-3*guard) < ceiling**2
    assert 24*F('.156')/floor < 134
    assert 24*F('.156') + pi_upper * ceiling / width < 2*10**9
    assert C < F('.019')**2
    assert 2*(2*10**9)*F('.019')*8/(P*A0) < F('1e-78')
    assert 64*C/(s*E*A0) < F('2e-180')
    other = ((2*10**9)*F('1e-78')/(4*floor)
             + 134*(delta+F(8, E)) + pi_upper/width * F('2e-180'))
    assert other < F('3e-18')
    state = edge_cost + other + 8*134*width
    assert state < F('6.1e-7')
    print('Total vector norm bound %.9g before phase comparison' % state)

    # Guarded impulses shift by g-u, -u and -g-u.
    assert 2*F('.156')/floor * (6+24) < 335
    phase = F(335, 2)*5*guard**2
    assert phase == F('8.375e-8')
    error = F('6.1e-7')
    full = (error+(F('2e-6')+phase)/2)**2
    half = error+(F('2e-6')+phase)/8
    assert full < F('2.73e-12') and half < F('8.71e-7')
    print('Guard drift <= %.9g, full wrong <= %.9g, half deviation <= %.9g' %
          (phase, full, half))
    assert 6*width/(1-6*width) < F('6.01e-10')
    assert 3*guard/(1-3*guard) < F('3.001e-5')


def phase_certificate():
    """Enclose the nominal weighted phase. The corner costs one Lipschitz cell."""
    assert A0+C > F('.033')**2
    assert 11/F('.033') < 334
    assert (4+24+F(39, 2))/F('.033') < 1500
    n, scale, total = 65536, 10**13, 0
    for j in range(n, 2*n+1):
        b = min(j*j - n*n, 8*n*n - 2*j*j)
        assert 0 <= b <= 2*n*n
        num = (scale*b)**2 * 10**8 * k2.numerator
        den = n * (80594*n**3 + 34124*j**3) * k2.denominator
        sample = isqrt(num // den)
        assert sample**2 * den <= num < (sample+1)**2 * den
        total += sample * (1 if j in (n, 2*n) else 2)
    floor = F(total, 2*n*scale)
    error = F('.156') * F(125+334, n**2)
    def atan_inv(j):
        a = sum(F((-1)**i, (2*i+1)*j**(2*i+1)) for i in range(16))
        return a, a+F(1, 33*j**33)
    a, b = atan_inv(5)
    c, d = atan_inv(239)
    lo = floor - error - (16*b - 4*c)
    hi = floor + error + F(1, scale) - (16*a - 4*d)
    assert 0 < lo < hi < F('2e-6')
    print('Rational enclosure for phase minus pi within (0, 2e-6)')


def numerical():
    # Independent midpoint quadrature for the displaced instantaneous gates.
    # The diagnostic uses floating point. The norm bounds above do not.
    g, w, k = float(guard), float(width), sqrt(float(k2))
    a, b = -log(2.), -log(3.)/2
    def phase(u, pad):
        x, y, z = a+pad-u, b-u, -pad-u
        def part(l, h, q, m):
            n = 32768
            dy = (exp(-l)-exp(-h))/n
            ys = (exp(-h)+(i+.5)*dy for i in range(n))
            return dy*k*fsum((q+m*t*t)/sqrt(float(A0)+float(C)*t**3) for t in ys)
        return part(x, y, 8, -2)+part(y, z, -1, 1)
    ref = phase(0., 0.)
    assert abs(ref-pi) < 2e-6
    print('Floating check of instantaneous gates. Nominal phase minus pi %.8g' % (ref-pi))
    for u in (-g, 0., g):
        theta = phase(u, g)
        assert abs(theta-ref) < 8.4e-8
        print('Log offset %+.1e, phase shift %+.8g, P_half %.10f' %
              (u, theta-ref, sin(theta/8)**2))
    assert a+w-2*w < a and b-w/2-2*w > a and -4*w > b+w/2-2*w
    print('Unguarded offset +2w removes the first pulse, ideal P=0.5.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    bound()
    phase_certificate()
    numerical()
