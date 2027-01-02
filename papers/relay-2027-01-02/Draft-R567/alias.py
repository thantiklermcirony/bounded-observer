"""Exact aliasing calculation for the one-angle diagnostic. Python standard library."""
from fractions import Fraction as Q
from collections import defaultdict
if not __debug__:raise RuntimeError('Enable assertions')
def product(a,b):
    p=defaultdict(Q)
    for i,u in a.items():
        for j,v in b.items():p[i+j]+=u*v
    return dict(p)
def experiment(m,t,r):
    width=2*m+1
    c={j:m+1-abs(j) for j in range(-r,r+1)}
    square=sum(k*k for k in c.values())
    P={0:Q(17,25),1:Q(4,25),-1:Q(4,25)}
    K={0:8,1:-4,-1:-4}
    C=defaultdict(Q)
    factor={0:Q(4,25)}
    for j in range(t):
        for k,v in factor.items():C[k]+=v
        factor=product(factor,P)
    p=product(product(c,c),product(product(C,C),K))
    assert max(p)==2*r+2*t-1
    assert all(p[-k]==v for k,v in p.items())
    integral=p[0]/square
    grid=sum(v for k,v in p.items() if k%width==0)/square
    gap=(integral-grid)/integral
    assert grid-integral==2*p.get(width,0)/square
    if r<=m-t:assert grid==integral
    print(m,t,r,"degree",max(p),"Haar",integral,"grid",grid,"gap",gap,f"{100*float(gap):.6f}%")
    return gap
g=experiment(12,3,12)
assert Q(842,10000)<g<Q(844,10000)
experiment(12,3,9)
experiment(12,2,12)
experiment(12,2,10)
for m in (8,27,64):
    t=round(m**(1/3))
    assert t**3==m
    experiment(m,t,m-t)
print("Orthogonality uses the full grid, with no floating Fourier integral.")
