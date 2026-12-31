"""Sharp-width counterexamples. Exact fractions, no physical data."""
from fractions import Fraction as Q
from math import comb,ceil,floor,factorial
from itertools import permutations

def boundary(b):
    d,M=floor(1/b),ceil(1/b)
    D=M-1
    assert D in (d,d-1)
    A=Q(1,D**D)
    a=Q(1,D)
    z=(a-b)*A**2
    w=z/(1+b+z)
    assert 0<w<1
    for m in range(1,D+1):
        u=Q(comb(D,m),D**m)
        q=((1-w)*u**2*a-w)/((1-w)*u**2+w)
        assert q>=b and (m<D or q==b)
    assert ((1-2*w)*A**2*a-2*w)<b*((1-2*w)*A**2+2*w)
    return d,M,w

for i in range(2,201):
    for j in range(1,min(i,21)):
        if Q(i,j)<=20:
            boundary(Q(j,i))
for b in (Q(1,2),Q(1,3),Q(251,1000),Q(1,4),Q(249,1000),Q(1,5)):
    d,M,w=boundary(b)
    print('b',b,'d',d,'M',M,'shorter test misses',w,'%.9g'%float(w))

# Compute the alternating trace directly from the cycle counts.
def cycles(p):
    left=set(range(len(p)))
    n=0
    while left:
        i=min(left)
        n+=1
        while i in left:
            left.remove(i)
            i=p[i]
    return n

for m in range(1,9):
    counts=[cycles(p) for p in permutations(range(m))]
    for D in range(1,10):
        total=sum((-1)**(m-c)*D**c for c in counts)
        assert total==comb(D,m)*factorial(m)
print('alternating trace verified from permutations through width eight')
