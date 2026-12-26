"""Exact comparisons for the finite equal-charge predictions and resource proof.
Use only integer or rational bounds, pi < 22/7, and the analytical estimates.
"""
from fractions import Fraction as F
from math import isqrt

def sqrt_bounds(x):
    assert x>=0
    den=10**30
    a=isqrt(x.numerator*den*den//x.denominator)
    lo,hi=F(a,den),F(a+1,den)
    assert lo*lo<=x<hi*hi
    return lo,hi

def bounds(s,cutlo,cuthi):
    t1,t2=1-s,1-s/4
    g=F(1,4)
    # Increasing equation p^2 s2^2 / ((1-p)^2 s1^2) = t2/t1.
    def sign(p):
        return p**2*(1-2*g*(1-p)**2)*t1-(1-p)**2*(1-2*g*p**2)*t2
    l,h=F(0),F(1)
    for _ in range(110):
        mid=(l+h)/2
        if sign(mid)>0:h=mid
        else:l=mid
    assert sign(l)<=0<=sign(h)
    a=[sqrt_bounds(t) for t in (t1,t2)]
    u=[sqrt_bounds(1-2*g*h*h)[0],sqrt_bounds(1-2*g*(1-l)**2)[0]]
    v=[sqrt_bounds(1-2*g*l*l)[1],sqrt_bounds(1-2*g*(1-h)**2)[1]]
    x=[a[i][1]/u[i] for i in (0,1)]
    K=F(22,7)**2*(x[0]*(3-s)+x[1]*(12-s))/2
    L=min(range(250,500),key=lambda k:K/k**2+g*k**3/(4*10**10))
    eps=K/L**2+g*L**3/(4*10**10)
    assert eps<sum(a[i][0]*(1-v[i]) for i in (0,1))
    e=[sqrt_bounds(2*eps/j[0])[1] for j in a]
    low=[j[0]*max(sqrt_bounds(1-2*g)[0],k-r) for j,k,r in zip(a,u,e)]
    high=[j[1]*min(1,k+r) for j,k,r in zip(a,v,e)]
    assert low[1]>cutlo*high[0] and high[1]<cuthi*low[0]
    print("b squared",s,"trial side",L,"strict binding and Z in",cutlo,"to",cuthi)

if __name__=='__main__':
    bounds(F(0),F(91,100),F(11,10))
    bounds(F(16,25),F(146,100),F(178,100))
    # Rational checks of numerical guards in the small-a proof (Limit.md).
    a=F(1,10**8)
    assert 23*40**4*a<1
    assert 2-2*a-2*F(3,2)/40>F(19,10)
    assert 2-2*a*(1+F(1,3))>F(199,100)
    assert F(19,10)*F(74,100)>1 and 1/(800*a)>10
    assert (1-a)*(2-800*a)>F(7,5)**2 and 800*a<F(1,100)**2
    assert F(253,100)**3>4**2
    assert 10*F(253,100)*16*800**2*F(1,10**10)<F(26,1000)<F(1,16)
    assert F(8,3*256**2)<F(8,125*3*18**2)
    print("High-speed constants passed. No continuum claim checked here.")
