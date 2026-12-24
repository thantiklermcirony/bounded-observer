"""Rational Darboux enclosures with integer roots. All times are conformal."""
from math import isqrt
from fractions import Fraction as Q
from functools import lru_cache
@lru_cache(None)
def box(r,n=65536):
    # L = integral 1/sqrt(1+x^3+r*x^4) on [0,1].
    # P = integral r^2*x^4/[2*(1+x^3+r*x^4)^(3/2)].
    # Drop the decreasing factor to its right endpoint for a lower sum.
    A,B=r.numerator,r.denominator
    scale=10**13
    d=B*n**4
    d2=d*scale**2
    lo=hi=slo=shi=0
    old=scale
    for i in range(1,n+1):
        h=d+B*n*i**3+A*i**4
        w=isqrt(d2//h)
        lo+=w
        hi+=old+1
        slo+=(i-1)**4*w**3
        shi+=i**4*(old+1)**3
        old=w
    k=Q(r*r,2*n**5*scale**3)
    return Q(lo,n*scale),Q(hi,n*scale),slo*k,shi*k
def dist(r):
    l,h,_,_=box(r)
    t=Q(4,100)+Q(12,100)/r
    return (l-t)/2,(h-t)/2
def show(p):
    print('%7.4f  L [%.8f, %.8f]   reach [%.8f, %.8f]'%(p,*box(p)[:2],*dist(p)))
for s in ['.5','2','12','512']:
    r=Q(s)
    show(r)
    l,h,_,_=box(r)
    b=Q('.37')+Q('.06')/r
    if r==Q('.5'): assert b<l<h<2*b
    if r==2: assert 2*b<l
    if r==12:assert b<l<h<Q('.7')
    if r==512:assert h<Q('.35')

u,v=Q('2.124'),Q('2.125')
assert box(u)[3]<Q('.12')<box(v)[2]
assert dist(u)[0]>Q('.36818')
assert (box(u)[1]-Q('.04')-Q('.12')/v)/2<Q('.36822')
print('Unique maximizing load in (2.124,2.125), optimum in (0.36818,0.36822)')
p=Q('.35')
for lo,hi in [('.9219','.9224'),('5.896','5.899')]:
    x,y=Q(lo),Q(hi)
    if x<u: assert dist(x)[1]<p<dist(y)[0]
    else: assert dist(y)[1]<p<dist(x)[0]
    print('Boundary for d=0.35 in (%s,%s)'%(lo,hi))
assert Q('.01')+Q(11,7)*(Q('.01')+Q('1.01')*(Q('.03')**2+Q('.01')**2)/2)<Q('.03')
print('Four-stage tolerance implication holds.')
