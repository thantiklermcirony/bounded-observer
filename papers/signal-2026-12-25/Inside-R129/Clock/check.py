"""Clock cross-check. Exact inequalities and synthetic predictions only."""
from fractions import Fraction as F
from math import isqrt

W=2**20
D=W-6
P=W**4
m=F(99,100)
g=98/(4*m)
assert (g/(1-g/P))*(1+F(150,P*W))+F(150,W)<250
assert F(516,2)/m**2<600
assert (4*250+2*F(250**2,P))/m+600<2000
assert F(16*D,70*W)>F(1,5)
# Scaled errors multiplied by W are decreasing from W=2^20.
a=(F(2000*W,P)+F(2,P))*5
b=(F(18000*W,P)+40)*F(2,9)
assert (a+b)/(1-b/W)<20
print('Relative coefficient upper bound',format(float((a+b)/(1-b/W)),'.9g'))
assert F(1,45)*(1-F(20,W))>F(1,50)
# Pointwise synthetic centre and both fit tolerances.
W=2**30
e=F(20,W)
p=F(1,1000)  # endpoint pair uncertainty / minimum rise
G=(1+e)*(1+p)/((1-e)*(1-p))
assert G<F(10021,10000)
# One candidate can be off by ((1+e)/(1-e) * (1+p)/(1-p))^2.
# The comparison of two descriptions uses the square of this factor.
def root(u):
    v=isqrt(u*10**24)
    return F(v,10**12),F(v+1,10**12)
def L(q):return '%.6f'%((q*10**6//1)/10**6)
def U(q):return '%.6f'%(-((-q)*10**6//1)/10**6)
values=[]
for u in (2,3,4):
    lo,hi=root(u)
    values.append((lo/G**4,hi*G**4))
    print('U',u,'normalized reciprocal',L(values[-1][0]),U(values[-1][1]))
(x,X),(y,Y),(z,Z)=values
for k in (1,2):
    lo=z**k-X**k-Y**k+1
    hi=Z**k-x**k-y**k+1
    assert (hi<0 if k==1 else lo<=0<=hi)
    print('k',k,'residual',L(lo),U(hi))
print('PASS')