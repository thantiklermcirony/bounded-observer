"""Analytic thresholds and finite examples. No measurement data."""
from math import pi, sin, cos, asin, exp
from fractions import Fraction as F

def cap(d):
    return (1+sin(min(pi*d,pi/2)))**(-.5)

def measure(a,b):
    """Random sum-axis, difference-axis or fair pair."""
    joint = {(+1,+1): (abs(a+b)/2,(a+b)/2),
             (-1,-1): (abs(a+b)/2,-(a+b)/2),
             (+1,-1): (abs(a-b)/2,(a-b)/2),
             (-1,+1): (abs(a-b)/2,-(a-b)/2)}
    rest = 1 - (abs(a+b)+abs(a-b))/2
    assert rest > -1e-12
    for ij,(s,v) in joint.items():
        joint[ij] = (s+rest/2,v)
        assert abs(v) <= s+rest/2+1e-12
    assert abs(sum(s for s,v in joint.values())-2) < 1e-12
    for i,x in enumerate((a,b)):
        u = [sv for key,sv in joint.items() if key[i]==1]
        assert abs(sum(s for s,v in u)-1) < 1e-12
        assert abs(sum(v for s,v in u)-x) < 1e-12

for d in [0,1/60,1/6,.25,.5,1]:
    eta=cap(d)
    print('Width/T %.7f   contrast cap %.8f   error floor %.8f' %
          (d,eta,(1-eta)/2))
    for j in range(-100,101):
        t=pi*d*j/100
        measure(eta,eta*complex(cos(t),sin(t)))
assert F(2,3)<(1-2*F(917,10000))**2
width=asin(.98**(-2)-1)/pi
assert width < .0132
print('At contrast .98, maximal width/T %.9f' % width)
tail=exp(-8192*.1**2/8)
assert tail < .000036
print('Planned joint score cutoff 1.12, upper tail %.10f' % tail)
print('1206 pairwise joint constructions checked.')
