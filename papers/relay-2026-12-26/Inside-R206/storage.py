"""Stored energy cap, coherent passes and center-of-momentum tests."""
from math import pi,atan,tan,asinh,acosh,cosh,sinh,atanh,sin,ceil,sqrt
from itertools import combinations
import random
import cmath

def U(a,u):
    return 2*sum(atan(sinh(abs(x-y))/a) for x,y in combinations(u,2))
def pair(a,X):
    return 2*atan(X*sqrt(X*X-4)/(2*a))
def totals(u):
    return sum(map(cosh,u)),sum(map(sinh,u))
rng=random.Random(2062)
for _ in range(1500):
    u=[rng.uniform(-2.,2.) for i in range(rng.randint(2,12))]
    a=10**rng.uniform(0.,4.)
    e,p=totals(u)
    r=U(a,u)
    assert a*r<=e**2-p**2-len(u)+1e-9
    v=[x-atanh(p/e) for x in u]
    ec,pc=totals(v)
    assert abs(pc)<1e-10 and ec<=e+1e-10 and abs(U(a,v)-r)<1e-10
    target=r*rng.uniform(.05,.95)
    lo,hi=0.,1.
    for _ in range(55):
        s=(lo+hi)/2
        if U(a,[s*x for x in v])<target:lo=s
        else:hi=s
    w=[s*x for x in v]
    er,pr=totals(w)
    w=[x-atanh(pr/er) for x in w]
    em,pm=totals(w)
    assert em<ec and abs(pm)<1e-10
    assert abs(U(a,w)-target)<1e-10
    total=(ec+em)/2
    assert total<e and total-em>abs(pm)
    passes=rng.randint(1,50)
    z=(1+cmath.exp(2j*passes*U(a,w)))/2
    assert abs(1-abs(z)**2-sin(passes*target)**2)<3e-10
print("1500 recentering, reservoir slack and repeated phase checks passed.")
A=1000000
for X in (2.1,2.5,3.,4.,10.):
    r=pair(A,X)
    assert X<3 or r>(X**2-3)/A
    assert abs(U(A,[-acosh(X/2),acosh(X/2)])-r)<1e-12
    t=ceil(pi/(2*r))
    assert (t-1)*r<pi/2<=t*r
    gap=asinh(A*tan(pi/(4*t)))
    assert 2*cosh(gap/2)<=X+1e-11
    assert abs(2*t*U(A,[-gap/2,gap/2])-pi)<1e-10
    print("A=%d  cap %.1f  minimum passes %d  asymptotic estimate %.3f"%(A,X,t,pi*A/(2*X*sqrt(X**2-4))))
for T in [1,4,16,64]:
    h=sqrt(pi/(2*T))
    for A in (1e12,1e18,1e24):
        n=ceil(A**.25)
        v=acosh(h*sqrt(A)/(2*n))
        r=2*n*n*atan(sinh(2*v)/A)
        assert 0<=r<=h*h+1e-12
        if A==1e24:assert abs(2*T*r-pi)<1e-8
    print("passes %2d  limiting critical scaled storage %.9f"%(T,h))
