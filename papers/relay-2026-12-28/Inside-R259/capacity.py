"""Exact arithmetic for a prescribed fixed-charge radiation marginal."""
from math import comb
from fractions import Fraction
from itertools import product
from collections import Counter

def blocks(n,q,t):
    assert 0<=t<=n and 0<=q<=n
    return [(j,comb(t,j),comb(n-t,q-j)) for j in range(max(0,q+t-n),min(q,t)+1)]
def caps(n,q,t):
    rows=blocks(n,q,t)
    return (min(a*d for j,a,d in rows),min(d for j,a,d in rows),min(d//a for j,a,d in rows))
def miss(n,q,t):
    return Fraction(sum(max(0,a-d)*d for j,a,d in blocks(n,q,t)),comb(n,q))
def repeat(n,q,t):
    # One equal number of labels for each branch, all branches joint.
    A=blocks(n,q,t)
    K=caps(n,q,t)[2]
    assert all(K*a<=d for j,a,d in A)
    assert any((K+1)*a>d for j,a,d in A)
    assert sum(a*d for j,a,d in A)==comb(n,q)
    if t:assert sum(j*a*d*n for j,a,d in A)==q*t*comb(n,q)
    assert (K>=1)==(t<=min(q,n-q) or q in (0,n))
    x,y,z=caps(n,q,t)
    assert x>=y>=z and (q in (0,n) or t!=min(q,n-q) or z==1)
    assert (miss(n,q,t)==0)==bool(z)
    if t>0:
        prev=caps(n,q,t-1)
        assert prev[2]>=z and prev[1]>=y

if __name__=='__main__':
    tests=0
    for n in range(1,61):
        for q in range(n+1):
            for t in range(n+1):
                repeat(n,q,t)
                tests+=1
    print(tests,"triples, all n=1..60, all charges and cut positions. Exact.")
    for n in range(1,11):
        for t in range(n+1):
            vals=Counter((sum(x),sum(x[:t])) for x in product([0,1],repeat=n))
            for q in range(n+1):
                for j,a,d in blocks(n,q,t):
                    assert vals[q,j]==a*d
    print("All bit strings at all cuts for n=1..10 agree.")
    print("n=12 q=3. t   counter    word   joint    optimal pure-state trace distance")
    for t in range(13):
        print('%12d  %8d %7d %7d    %s'%(t,*caps(12,3,t),miss(12,3,t)))
    assert caps(12,3,4)==(4,1,0) and miss(12,3,4)==Fraction(3,220)
    assert caps(12,6,2)==(210,210,126)
    print("n=12 q=6. Joint capacities",*[caps(12,6,t)[2] for t in range(13)])
    print("n=60 q=6. Joint capacities",*[caps(60,6,t)[2] for t in range(8)])
    print("Issuing one inward binary label per tick. Equal total, independent pair choices.")
    for m in (1,3,6,12,24):
        print("ticks",2*m,"pair words",2**m,"all half-filled words",comb(2*m,m))
        assert comb(2*m,m)>=2**m
