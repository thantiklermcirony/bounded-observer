"""R316. Check the signed clock, including the operational time witness."""
from fractions import Fraction as F
from math import cos, sin
from itertools import product
import cmath
import numpy as np

assert __debug__
offsets = [F(i,2) for i in (-3,-1,1,3)]
weights = [F(i,16) for i in (-1,9,9,-1)]
assert sum(weights)==1 and sum(map(abs,weights))==F(5,4)
moments = [sum(w*x**j for w,x in zip(weights,offsets)) for j in range(5)]
assert moments == [1,0,0,0,F(-9,16)]
print("Moments 0 through 4:", ' '.join(map(str,moments)))
print("Total clock access",sum(map(abs,weights)))
for d in range(1,10):
    radius = F(2*d+1,2)
    n = 1/(4*radius**2-1)
    assert (1+n)/4 == n*radius**2 and (4*radius**2+1)/(4*radius**2-1)==1+2*n
delta=F(1,2)
a = tuple(1 + (delta/2 if w>0 else -delta/2) for w in weights)
b = tuple(2-x for x in a)
rate = lambda p:sum(x*w for x,w in zip(p,weights))
assert max(abs(x-y) for x,y in zip(a,b))==delta
assert rate(a)-rate(b)==F(5,8)
err = (sin(float(rate(a)-rate(b)))-float(delta))/2
assert err > .0425
print("Rates",rate(a),rate(b),"unit-access worst-case half-diamond error at least %.8f"%err)

def gate(t):
    return np.diag([cmath.exp(-1j*t),cmath.exp(1j*t)])

X=np.array([[0,1],[1,0]])
for p in product([F(3,4),F(7,8),F(1),F(5,4)],repeat=4):
    U=np.eye(2)
    for w,x in zip(weights,p):
        step=gate(float(abs(w)*x))
        U= (X@step@X if w<0 else step)@U
    assert np.linalg.norm(U-gate(float(rate(p))))<1.e-14
print("256 clock schedules verified with sign reversal and four timed calls.")
for k in (.3,.15,.075,.0375):
    g=sum(float(w)*cos(float(x)*k) for w,x in zip(weights,offsets))
    assert abs((1-g)/k**4-3/128)<.0003
print("Signed filter loses no term at second order. Its first loss is quartic.")
