"""R304. Rational bounds for the finite latch example in Latch.md.
Only the final rendering to decimal strings uses floating point.
"""
from fractions import Fraction as F
from math import factorial, ceil


def atan_bounds(q):
    # Alternating Taylor sums through indices 15 and 16 at 1/q.
    s = sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(16))
    return s, s+F(1, 33*q**33)


a, b = atan_bounds(5)
c, d = atan_bounds(239)
pi_lo, pi_hi = 16*a-4*d, 16*b-4*c  # Machin's identity
assert 3 < pi_lo < pi_hi < F(22, 7)


def hyper(x, odd=0):
    # cosh(sqrt(x)) or sinh(sqrt(x))/sqrt(x)
    assert 0 <= x <= 16 and odd in (0, 1)
    first = sum(x**j/factorial(2*j+odd) for j in range(21))
    tail = x**21/factorial(42+odd)
    return first, first+2*tail  # following ratios less than 1/2


def interval(beta_half, low, high, N, n):
    # beta is zero or pi/2. The entire band up to low is ruled out
    # by testing low as an allowed upper bound on the occupied half-width.
    b2_min, b2_max = ((pi_lo/2)**2, (pi_hi/2)**2) if beta_half else (F(0), F(0))
    y2 = low*low-b2_min
    assert (N*pi_hi)**2 <= low**2*(duration**2-1)+b2_min
    C = hyper(y2)[1]
    S = hyper(y2, 1)[1]
    rem = 2*S*low**2 / (N*(pi_lo**2-b2_max/(N+1)**2))
    rhs = m*C + (1-m)*rem
    assert rhs < 1
    # B_star < high and n is sufficient in the finite construction.
    assert hyper(high**2-b2_max)[0] > 1/m
    assert high*(duration+1) < n*pi_lo
    print("beta %s  %.5f < B_inf < %.5f  excluded RHS <= %.7f  levels <= %d"
          % ("pi/2" if beta_half else "0", low, high,
             ceil(rhs*10**7)/10**7, n+1))


duration, m = 10000, F(1, 10)
interval(False, F(29925, 10000), F(29933, 10000), 9500, 9530)
interval(True, F(33796, 10000), F(33804, 10000), 10750, 10765)
eps = m*m
room = ceil(duration*(1-eps)**2/(1+(duration-1)*eps))
assert room == 98
print("rank per orthogonal answer sector >=", room)
print("total dimension for 1024 labels including blank >=", 1024*(1+room))
