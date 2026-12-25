"""Exact enclosures for the separate two-copy control."""
from fractions import Fraction as Q
# Inputs common to Exchange, with deliberately relaxed bounds.
assert Q(354,1000)**2>Q(1,8)
assert Q(354,1000)*Q(1501,1000)*Q(186,100)<1
assert Q(186,100)**2 > Q(9,8)*Q(7,4)**2
assert Q(1499,1000)<1+Q(1,8)*Q(199996,100000)**2
assert 1+Q(1,8)*Q(200004,100000)**2<Q(1501,1000)
t=Q(21,10)
assert t*27*11/(512*1600)<Q(8,10000)
assert 17*Q(1,10**11)*t*t<Q(3,100000)**2
assert t*Q(1,20)**2/(2*1600)<Q(2,10**6)
assert Q(86,100)**2<Q(9,8)/Q(1501,1000)
assert Q(9,8)*t*t/Q(1499,1000)<Q(183,100)**2
# Lower Taylor bound. Cubic concave on this interval, minimum at an endpoint.
for x in [Q(86,100),Q(183,100)]:
    assert x-x**3/6>Q(3,4)
assert Q(499,1000)**2*Q(3,4)**2/(4*Q(1501,1000))>Q(23,1000)
assert (1-Q(104,1000)**2)**2*Q(1023,1000)>1
assert Q(104,1000)-Q(8,10000)-2*Q(3,100000)-Q(2,10**6)>Q(1,10)
assert Q(1,2)*Q(1,2)*Q(1,10)**2==Q(1,400)
print("Opposite-band perpendicular amplitude > 0.1 for both hypotheses.")
print("Antisymmetric outcome probability > 1/400 in the model.")
print("PASS. Two-copy control arithmetic. Ideal pure copies required.")
