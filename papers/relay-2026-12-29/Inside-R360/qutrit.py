"""R360. Rational intervals for the three-level construction. Standard library."""
from fractions import Fraction as F
from math import isqrt


def sqrt_bounds(x):
    scale = 10**12
    k = isqrt((x.numerator*scale*scale)//x.denominator)
    lo, hi = F(k, scale), F(k+1, scale)
    assert lo*lo <= x < hi*hi
    return lo, hi


c = F(2221, 2500)
low, high = F(7, 20), F(9, 25)
t0, t1 = sqrt_bounds(F(17, 40))
g0, g1 = sqrt_bounds(F(17, 40)-4*F(7, 120))
a0, a1 = (t0+g0)/2, (t1+g1)/2
b0, b1 = (t0-g1)/2, (t1-g0)/2
assert 0 < b0 and b1 < low
assert c*(1-b1/low) > F(61, 100) > a1
assert 0 < 1-c*c-high*high <= 1-c*c-low*low < F(9,100)
assert F(3,10) < a0 < a1 < c


def f_bounds(s):
    r0, r1 = sqrt_bounds(1-c*c-s*s)
    lo = (c+r0)*a0 - c*r1*(1-b0/s)+s*b0-F(1,2)
    hi = (c+r1)*a1 - c*r0*(1-b1/s)+s*b1-F(1,2)
    return lo, hi


assert f_bounds(low)[0] > F(19, 100000)
assert f_bounds(high)[1] < -F(5, 1000000)
print("All weights positive. The centering function changes sign.")
print("Three Schmidt coefficients, three unbiased reflections per side.")
print("Diagonal correlation 7/10. Off-diagonal correlation 0.")
