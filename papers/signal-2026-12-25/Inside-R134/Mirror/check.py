"""Rational sparse mirror tests. No device inputs."""
from fractions import Fraction as F
from random import Random

def rows(n):
    assert n%2==0 and n>=2
    a=set()
    for i in range(1,n//2):
        if 4*i<=n:
            a.add(tuple(i*j for j in range(4)))
            a.add(tuple(i*j for j in range(1,5)))
        if 4*i>=n:
            a.add((2*i-n//2,i,n//2,n-i))
    return sorted(a|{tuple(n-i for i in r[::-1]) for r in a})

def rank(rows):
    piv={}
    for r in rows:
        v=dict(zip(r,map(F,(-1,3,-3,1))))
        while v:
            i=min(v)
            c=v[i]
            if i not in piv:
                piv[i]={j:d/c for j,d in v.items()}
                break
            for j,d in piv[i].items():
                v[j]=v.get(j,0)-c*d
                if v[j]==0:del v[j]
    return len(piv)

def gap(y,r):
    a,b,c,d=(y[i] for i in r)
    return (d-3*c+3*b-a)/4

def estimate(n,a,y):
    e=max((abs(gap(y,r)) for r in a),default=F(0))
    def err(i):
        t=F(i,n)
        return abs(y[i]-(y[0]*(1-t)*(1-2*t)+4*y[n//2]*t*(1-t)+y[n]*t*(2*t-1)))
    d=max(map(err,range(n+1)))
    assert d<=8*e
    return e

rng=Random(134)
for n in [*range(2,66,2),96,128,256]:
    a=rows(n)
    assert rank(a)==n-2
    assert len(a)<=2*n
    for i,j,k,l in a:
        assert 0<=i<j<k<l<=n and j-i==k-j==l-k
        h=F(j-i,2*n)
        x=F(i+l,2*n)
        assert h<=F(1,8) and -F(1,2)<=x-7*h<x+7*h<=F(3,2)
    t=[F(i,n) for i in range(n+1)]
    assert estimate(n,a,[9+3*x-17*x*x for x in t])==0
    for _ in range(8):
        estimate(n,a,[F(rng.randrange(-10000,10001),57) for x in t])
    cubic=[x**3 for x in t]
    e=estimate(n,a,cubic)
    for r in a:
        assert gap(cubic,r)==12*F(r[1]-r[0],2*n)**3
    if n in (4,16,64,256):
        assert e==F(3,128)
        print('N',n,'settings',len(a),'rank',n-2,'cubic max',e,'adjacent',gap(cubic,range(4)))
    # A smooth polynomial invisible at every node can be normalized to one
    # at 1/(2N). No assertion between nodes from finite data alone.
    from math import prod
    hidden=lambda x:prod(x-z for z in t)
    assert hidden(F(1,2*n))!=0 and all(hidden(z)==0 for z in t)
print('35 grids. Quadratics, cubic gaps, 280 arrays, guard range and inter-node ambiguity passed.')
