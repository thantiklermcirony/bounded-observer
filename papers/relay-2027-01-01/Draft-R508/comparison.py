"""Exact arithmetic on Gaussian rationals for Comparison.md. No dependencies."""
from fractions import Fraction as Q
from itertools import combinations

ZERO = (Q(0),Q(0))
ONE = (Q(1),Q(0))


def mul(u,v):
    a,b = u
    c,d = v
    return a*c-b*d,a*d+b*c


def lin(*pairs):
    return tuple(tuple(tuple(sum(c*x[i][j][k] for c,x in pairs)
                             for k in range(2)) for j in range(len(pairs[0][1])))
                 for i in range(len(pairs[0][1])))


def tr(x):
    return sum(row[i][0] for i,row in enumerate(x))


def state(n,i,j=None,imag=False):
    out = [[ZERO]*n for _ in range(n)]
    out[i][i]=ONE
    if j is None:
        return tuple(map(tuple,out))
    out[j][j]=ONE
    out[j][i]=(Q(0),Q(1)) if imag else ONE
    out[i][j]=(out[j][i][0],-out[j][i][1])
    return lin((Q(1,2),out))


def projected(x,y,s):
    # Trace out second slot of (I+sS)(x tensor y)(I+sS)/4, by indices.
    n=len(x)
    def entry(i,j):
        terms=[]
        for k in range(n):
            for a,b,u in ((i,k,1),(k,i,s)):
                for c,d,v in ((j,k,1),(k,j,s)):
                    re,im=mul(x[a][c],y[b][d])
                    terms.append((u*v*re,u*v*im))
        return tuple(sum(t)/4 for t in zip(*terms))
    return tuple(tuple(entry(i,j) for j in range(n)) for i in range(n))


def prod(x,y):
    return tuple(tuple(tuple(map(sum,zip(*(mul(a,b) for a,b in zip(row,col)))))
                       for col in zip(*y)) for row in x)


def mean(x,y):
    return lin((Q(1,2),x),(Q(1,2),y))


def expected(x,y,s):
    return lin((Q(1,4),x),(Q(1,4),y),(Q(s,4),prod(x,y)),(Q(s,4),prod(y,x)))


for n in range(2,6):
    coords=[state(n,i) for i in range(n)]
    real=[state(n,i,j) for i,j in combinations(range(n),2)]
    imag=[state(n,i,j,True) for i,j in combinations(range(n),2)]
    B=coords+real+imag
    assert len(B)==n*n
    for x in B:
        for y in B:
            minus,plus=(projected(x,y,s) for s in [-1,1])
            assert minus==expected(x,y,-1) and plus==expected(x,y,1)
            assert lin((1,minus),(1,plus))==mean(x,y)
    mid=[mean(x,y) for x,y in combinations(B,2)]
    for x in B+mid:
        a,b=(expected(x,x,s) for s in [-1,1])
        assert lin((1,a),(1,b))==x
    for x in coords+real:
        assert tr(expected(x,x,-1))==0
    assert all(tr(expected(x,y,-1))==Q(1,2) for x,y in combinations(coords,2))
    # Replace the output, report a fair coin, always report +, reset only
    # the minus output. Each shortcut loses its designated condition.
    x,y=coords[:2]
    z=mean(x,y)
    assert x!=y and tr(expected(y,y,1))==1
    assert tr(lin((Q(1,2),x)))==Q(1,2)>0
    assert 0!=tr(expected(x,y,-1))
    assert tr(expected(z,z,-1))==Q(1,4)
    assert lin((1,expected(z,z,1)),(Q(1,4),x))!=z
    # Misreport plus as minus with probability a, minus as plus with b.
    for a,b in [(Q(0),Q(1,8)),(Q(1,4),Q(0)),(Q(1,10),Q(1,5))]:
        h=(b-a)/2
        residual=n*(n+1)*a/2+n*(n-1)*b/2
        assert residual==n*(n-1)*h+n*a+n*(n-1)*a
        assert residual<=n*(n-1)*h+(n+8*n*(n-1))*a
        p=lin((1-b,expected(x,y,-1)),(a,expected(x,y,1)))
        assert Q(1,2)-tr(p)==h
        # Midpoint polarization on diagonal densities. Reset fraction b.
        err=lambda u,v:lin((b,x),(-b,mean(u,v)))
        norm=lambda w:sum(abs(row[i][0]) for i,row in enumerate(w))
        assert lin((2,err(z,z)),(-Q(1,2),err(x,x)),(-Q(1,2),err(y,y)))==err(x,y)
        delta=max(norm(err(u,u)) for u in [x,y,z])
        assert norm(err(x,y))<=3*delta
    print(f"m={n}: {len(B)**2} ordered basis pairs, {len(B)+len(mid)} identical-state returns,"
          " effect tests, four controls and perturbation examples passed")
