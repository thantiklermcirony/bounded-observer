"""Integer bounds for the output interval and necessary-record experiment."""
from fractions import Fraction as F
from math import comb
D=256
t=F(1,20)
g=F(3,14)
p=(t*g)**2
e=F(99098158,100000000)
assert 1-e*e<F(135,1000)**2
assert 2*(1-e)<F(135,1000)**2
assert comb(D,3)*p**3<F(4,1000)**2
assert (4*t)**2*comb(D,4)*p**4<F(1,1000)**2
delta=F(135+4+1,1000)
assert delta==F(14,100)
assert 1-delta**2==F(9804,10000)
assert (1+4*delta)/2==F(78,100)
assert F(9,5)-1-4*delta==F(24,100)
print('Rational checks for the 256-edge device at all offsets up to 1/20')
print('Endpoint vector < 0.135, unswapped tail < 0.004, evolution correction < 0.001')
print('Intact score >= 0.9804 throughout the interval')
print('Zero local distance forces best global score <= 0.78')
print('At 90% required success the residual local distance is at least 0.24')
