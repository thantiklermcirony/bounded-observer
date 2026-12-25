"""R188 finite bounds. Rational arithmetic only. Python 3, assertions enabled."""
from fractions import Fraction as F
from math import factorial


def moment(n):
    return F(4**(3*n) * factorial(3*n)**2, factorial(6*n+1))


def choose_half(n):
    c = F(1)
    for j in range(n):
        c *= (F(1, 2)-j)/(j+1)
    return c


def phase(q):
    """Magnitude of the negative third difference, through order 18."""
    assert 0 <= q <= 1
    return 12*768768*sum(choose_half(k)*moment(k)*(q/108)**k*(3**k-3)
                         for k in range(3, 19, 2))


tail = 8*6*768768 * F(1, 36)**19 / (1-F(1, 36))
lo = phase(F(1))-tail
hi = phase(F(1))+tail
assert F('3.11814361548') < lo < hi < F('3.11814361549')
small_lo = phase(F(1, 4))-tail
small_hi = phase(F(1, 4))+tail
assert F('.04870751131') < small_lo < small_hi < F('.04870751132')
print('Third-difference magnitude q=1 in (3.11814361548, 3.11814361549)')
print('Third-difference magnitude q=1/4 in (.04870751131, .04870751132)')

# A two-point test of the integrated norm. The phase difference is in (0,pi).
for q, eps, threshold in [(F('.94'), F('.005'), F('8.03')),
                          (F('.97'), F('.001'), F('8.78'))]:
    x = (lo-phase(q)-tail)/2
    assert 0 < x < (hi-phase(q)+tail)/2 < 1
    lower_chord = 2*(x-x**3/6)
    assert lower_chord-8*eps > (1-q)*threshold
    print('q =', q, 'and 1, complex error <=', eps,
          'per coherence, total action >', threshold)

# Machin's formula with alternating tails.
def atan_inv(m):
    return sum(F((-1)**j, (2*j+1)*m**(2*j+1)) for j in range(20))


pi_mid = 16*atan_inv(5)-4*atan_inv(239)
pi_err = F(16, 41*5**41)+F(4, 41*239**41)
assert F('3.14159') < pi_mid-pi_err < pi_mid+pi_err < F('3.14160')
assert F('.0488')*64 < pi_mid-pi_err
u = F('.0487')/4
assert u**2/2-u**4/24 > F('.000074')
print('Mixed d<=64, |angle| in [.0487,.0488], mean deficit > .000074')

# Check both neighbours of the nominal grid position. Values of k outside
# [0,d] cannot give the desired error. Interval calculations include both
# the uncertainty in pi and the truncation error in the target phase.
for radius, first_d in [(F('.001'), 129), (F('.0001'), 268)]:
    for d in range(1, first_d+1):
        nearest = (lo*d)//(2*pi_mid)
        assert 0 <= nearest < d
        for k in [nearest-1, nearest+2]:
            assert (2*k*pi_mid/d < lo-radius-2*pi_err or
                    2*k*pi_mid/d > hi+radius+2*pi_err)
        certified = False
        for k in [nearest, nearest+1]:
            a = 2*k*(pi_mid-pi_err)/d
            b = 2*k*(pi_mid+pi_err)/d
            if d < first_d:
                assert b < lo-radius or a > hi+radius
            else:
                certified |= (hi-radius < a and b < lo+radius)
        if d == first_d:
            assert certified
    print('First grid within', radius, 'rad at q=1 has dimension', first_d)
print('PASS')
