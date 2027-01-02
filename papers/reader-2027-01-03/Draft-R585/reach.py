"""Spin constraints, local field statistics and path boundary checks."""
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
from collections import Counter
def g(t,n,k):return (t**k+t**(n-k))/(1+t**n)
def cuts():
    t=F(1,3)
    total=0
    for n in range(4,65):
        c=t/(1+t*t)
        for j in range(1,n):
            assert c*(g(t,n,j-1)+g(t,n,j+1))==g(t,n,j)
            total+=1
        h=n//4+1
        s=min(2*h,n-1)
        assert s>n-s
        a=(t**(n-s)-t**s)/(t**(-s)-t**s-t**(s-n)+t**(n-s))
        assert a==t**n/(1+t**n)
    print("Exact boundary recurrences",total,"complete-graph overlaps",61)

def law(n,t):
    # Uniform lift. Compute probabilities from symmetrized moments by Krawtchouk inversion.
    trunc=[]
    for m in range(0,n+1,2):
        # m negatives
        coeff=[sum((-1)**r*comb(m,r)*comb(n-m,j-r) for r in range(j+1))
               for j in range(n+1)]
        trunc.append(sum(f*t**min(j,n-j) for j,f in enumerate(coeff))/2**n)
    assert sum(comb(n,2*j)*v for j,v in enumerate(trunc))==1
    return trunc

def marginal(n,s,law):
    return [sum(comb(n-s,k)*law[(j+k)//2] for k in range(n-s+1) if (j+k)%2==0)
            for j in range(s+1)]
def complete():
    checks=0
    for n in range(4,25):
        t=F(1,9)
        v=law(n,t)
        assert min(v)>0
        for h in range(1,n//4+1):
            s=h*2
            prob=marginal(n,s,v)
            for k,p in enumerate(prob):
                assert p==((1+t)/2)**(s-k)*((1-t)/2)**k
                checks+=1
        m=min(n-1,2*(n//4+1))
        a=marginal(n,m,v)
        assert any(a[i]*(1-t)**2!=a[i+2]*(1+t)**2 for i in range(m-1))
    print("Exact complete-graph marginals",checks,"next-level failures",21)

def grid():
    checks=0
    for L in range(4,37):
        verts=[(i,j) for i in range(L) for j in (range(L) if i%2==0 else reversed(range(L)))]
        edges={frozenset(((i,j),((i+a)%L,(j+b)%L))) for i,j in verts for a,b in [(1,0),(0,1)]}
        seen=set();boundary=set()
        for (i,j),nxt in zip(verts,verts[1:]):
            seen.add((i,j))
            for a,b in [(1,0),(0,1),(-1,0),(0,-1)]:
                e=frozenset(((i,j),((i+a)%L,(j+b)%L)))
                assert e in edges
                boundary.symmetric_difference_update([e])
            assert len(boundary)<=2*L+2 and frozenset(((i,j),nxt)) in boundary
            checks+=1
        if L>=16:
            h=2*L-1
            assert h*h+32*h<8*L*L
    print("Periodic grid prefix cuts",checks)
    # Exhaust every small vertex set on a 4x4 torus
    L=4
    E=[(L*i+j,L*((i+a)%L)+(j+b)%L) for i in range(L) for j in range(L) for a,b in [(1,0),(0,1)]]
    count=0
    for x in range(1<<16):
        h=sum(((x>>i)^(x>>j))&1 for i,j in E)
        if h<8:
            assert 16*min(x.bit_count(),16-x.bit_count())<=h*h
            count+=1
    print("4x4 torus, 65536 cuts, below threshold",count)
if __name__=='__main__':
    cuts();complete();grid()
