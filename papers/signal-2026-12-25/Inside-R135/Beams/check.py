"""Rational two-channel exchange and adversarial cases."""
from fractions import Fraction as F
from itertools import product

def row(x,m):
    x,m=F(x),F(m)
    y=m*x/(m+2*x)
    return x,y,y/x,x/y

def delta(i):
    x,y,d,l=i
    return 1/y-1/x

def cross(i,j):
    x,y,d,l=i
    u,v,h,g=j
    return h*(u-x)-l*(v-y)

def error(i,j):
    x,y,d,l=i
    u,v,h,g=j
    r,t=h*u-v,l*y-x
    a=u*y*cross(i,j)-y*(u-x)*r+u*(v-y)*t
    assert delta(j)-delta(i)==a/(x*y*u*v)
    return (abs(cross(i,j))+abs(u-x)*abs(r)/u+abs(v-y)*abs(t)/y)/(x*v)

def measure(i):
    x,y,d,l=i
    return x-y,x+y,(l+d)/2,(l-d)/2

rows=[row(F(i,9),3) for i in range(1,21)]
for i,j in product(rows,repeat=2):
    assert error(i,j)==0
    k,p,t,x=measure(i)
    assert t*t-x*x==1 and k==3*(t-1) and p==3*x
    assert (k+3)**2-p*p==9 and (k+3)*t-p*x==3
    # Round a pair of independently perturbed calibration inputs.
    a=(*i[:3],i[3]+F(1,500))
    b=(*j[:2],j[2]-F(1,700),j[3])
    assert abs(delta(b)-delta(a))<=error(a,b)
print('400 ordered pairs, noisy audit, two-channel invariant and phase pairing passed.')
# Two disconnected sets retain independent shifts.
two=rows[:8]+[row(F(i,9),4) for i in range(9,21)]
bad=sum(bool(cross(i,j)) for i in two[:8] for j in two[8:])
assert bad==96 and len({delta(i) for i in two})==2
print('Two disconnected scales. All',bad,'bridging comparisons detect the split.')
# Path accumulation can be attained exactly with a small linearly drifting shift.
walk=[row(F(i+1,7),F(2)/(1+F(i,1000))) for i in range(25)]
assert all(abs(cross(i,j))/(i[0]*j[1])==F(1,1000) for i,j in zip(walk,walk[1:]))
assert delta(walk[-1])-delta(walk[0])==F(24,1000)
print('24 normalized edge errors of .001 can hide a .024 endpoint difference.')
# Arbitrary response per transfer size can force agreement across a bad edge.
i=row(1,3)
j=row(3,4)
x,y,d,l=i
u,v,h,g=j
fake=l*(v-y)/(u-x)
assert fake!=h and fake*(u-x)==l*(v-y)
print('Adaptive gain can hide one bad comparison. True gain',h,'false gain',fake)
# Stacking the same signed changes on opposite channels gives
# a direct common denominator comparison when units are commensurate.
from math import lcm
N=lcm(*(a.denominator for a in i+j))
assert all((a*N).denominator==1 for a in i+j)
print('A finite grid for the eight example readings has denominator',N)
