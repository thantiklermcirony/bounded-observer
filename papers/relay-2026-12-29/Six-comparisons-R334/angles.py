"""Certify the finite scores by rational interval arithmetic. No data files."""
from fractions import Fraction as F
from math import isqrt, comb
from itertools import product

def sqrt_bounds(x):
    den=10**17
    n=isqrt((x.numerator*den*den)//x.denominator)
    a,b=F(n,den),F(n+1,den)
    assert 0<=a and a*a<=x<=b*b
    return a,b

def atan_small(t):
    assert 0<=t<=F(1,2)
    low=sum((-1)**i*t**(2*i+1)/(2*i+1) for i in range(24))
    return low,low+t**49/49

a,b=atan_small(F(1,5))
c,d=atan_small(F(1,239))
PI=(16*a-4*d,16*b-4*c)

def circle(t):
    # Bounds for atan(t) / pi in the first octant.
    if t>F(1,2):
        a,b=circle((1-t)/(1+t))
        return F(1,4)-b,F(1,4)-a
    a,b=atan_small(t)
    return a/PI[1],b/PI[0]

def angle(a,b,c,I):
    u=a*a+b*b+2*I*a*b
    v=a*a+c*c+2*I*a*c
    D=a*a+I*(a*(b+c)-b*c)
    if D==0:return F(1,2),F(1,2)
    t2=(u*v-D*D)/(D*D)
    assert t2>0
    lo,hi=sqrt_bounds(min(t2,1/t2))
    x,y=circle(lo)[0],circle(hi)[1]
    if t2>1:x,y=F(1,2)-y,F(1,2)-x
    if D<0:x,y=1-y,1-x
    r=10**13
    return F((r*x)//1,r),-F((-r*y)//1,r)

def table(t,I):
    t,I=F(t),F(I)
    return [angle(a,b,F(1),I) for a,b in product([t,1/t],[t*t,1])]

def score(t,I):
    u,v,w,z=table(t,I)
    return ((2-u[1]-v[1]+w[0]+z[0])/4,(2-u[0]-v[0]+w[1]+z[1])/4)

def cumulative(n,p,items):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,i)*a**i*(b-a)**(n-i) for i in items),b**n)

