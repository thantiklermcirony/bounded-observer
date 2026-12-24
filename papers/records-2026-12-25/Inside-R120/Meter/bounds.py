"""Rational enclosure of analytic inputs used in Meter.lean."""
from fractions import Fraction as F
from math import factorial as fac
def atan(n,k):
    return sum(F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(k))
lower=16*atan(5,12)-4*atan(239,11)
upper=16*atan(5,11)-4*atan(239,12)
assert F('3.14159')<lower<upper<F('3.14160')
# |j-5/2| = (6-sqrt(33))/2 < .128. cos z >= 1-z^2/2.
assert F('5.744')**2<33<36
assert (1-(upper*F('.128'))**2/2)**2>F(84,100)
def sinh(x,m):
    return sum(x**(2*i+1)/fac(2*i+1) for i in range(m))
x=3*upper/10
assert x<1
assert (sinh(x,8)+F(2,fac(17)))**2<F(119,100)
assert sinh(4*lower/10,8)**2>F(259,100)
assert sum(F(6**(2*i),fac(2*i)) for i in range(8))>200
print('Exact rational checks for the two sine bounds, hyperbolic arguments and tail.')
print('s_2 > 0.84, sinh^2(0.3 pi) < 1.19, sinh^2(0.4 pi) > 2.59, cosh(6) > 200.')
