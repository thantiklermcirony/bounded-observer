"""Exact harmonic threshold tests and the small-error example. Python 3.11+."""
from fractions import Fraction as F
from math import prod
from decimal import Decimal as R, getcontext
from functools import lru_cache
getcontext().prec=66
@lru_cache(None)
def cheb(j,t):
    if j==0:return F(1)
    if j==1:return t
    return 2*t*cheb(j-1,t)-cheb(j-2,t)
def port(j,x):return (1+cheb(j,2*x-1))/2
def attempt(D,k):
    r,w=divmod(D,k)
    m=2*r-(w==0)
    N=m+1
    xs=[F((i+1)**2,(N+1)**2) for i in range(N)]
    weights=[1/prod(x-y for y in xs if y!=x) for x in xs]
    assert sum(weights)==0 and sum(q*x**m for x,q in zip(xs,weights))==1
    def normalized(s):
        norm=sum(a for a in weights if s*a>0)
        return [(x,a/norm) for x,a in zip(xs,weights) if s*a>0]
    L,H=sorted([normalized(-1),normalized(1)],key=len)
    count=w if w else 1
    code=[L]*(k-count)+[H]*count
    assert sum(map(len,code))==D and len(set(x for col in code for x,_ in col))>r
    for col in code:
        assert sum(p for x,p in col)==1 and min(p for x,p in col)>0
    # Disjoint physical supports make off-diagonal terms exactly zero.
    for j in range(m+1):
        values={sum(p*port(j,x) for x,p in col) for col in [L,H]}
        assert len(values)==1+(j==m)
    return m
count=0
for D in range(2,25):
    for k in range(2,D+1):
        m=attempt(D,k)
        count+=1
        if D==k:assert m==1
        elif 2*k>D:assert m==2
print(count,"sharp rational examples for 2 <= k <= D <= 24 passed.")
# Equal copies of every distinct speed at the threshold D=2k.
for k in range(2,18):
    for j in range(1,41):
        basis=[[(i,F(2,9),F(3,7)),(i+k,F(4,7),F(4,7))] for i in range(k)]
        assert len({i for col in basis for i,x,p in col})==2*k
        assert len({sum(p*port(j,x) for i,x,p in col) for col in basis})==1
print("16 codes at exactly half dimension, each checked at 40 delays.")
g=R(1)/4
for n in [1,2,3,4,6,9]:
    a=R(10)**(-n)
    z=(g*(g+4*a*a)).sqrt()+((1-g)*(1-g-4*a*a)).sqrt()
    e=(1-z)/2
    delta=(e*(1-e)).sqrt()
    assert a*a/2<=delta**2+R('2.5')*delta
    print("a=%s error=%6.4E error/a^4=%.9f"%(a,e,e/a**4))
assert abs(e/a**4-1/(g*(1-g)))<R('1e-15')
print("Fourth-order asymptotic and effect bound passed.")
