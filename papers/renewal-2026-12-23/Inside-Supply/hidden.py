"""Rank-and-moment certificates for invisible order, not a simulation of 3^192 words."""
from math import comb
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from supply import shell
if not __debug__:raise RuntimeError('Keep assertions enabled.')

def rank_bound(n,h,m,L):
    assert n>=3 and 2<=h<=n and h%2==0 and 7*m<L
    D=sum(comb(n,j)*2**j for j in range(h+1))
    t=-1
    for i in range(n-2):
        if min(shell(n-3)[n-3+i],shell(n-3)[n-3-i])<L*2**m*D:break
        t=i
    assert t>=0
    tail=Q(sum((n-k)**h*v for k,v in enumerate(shell(n))),3**n*(t+1)**h)
    return D,t,tail,(1-tail)*(1-8*Q(7*m,L)**2-2*Q(5,6)**min(512,L))

def blocks(n,m,L):
    # A concrete diagonal source. Each block sums to zero modulo 3.
    assert n%4==0 and 7*m<L
    block=[x for x in product(range(3),repeat=4) if sum(x)%3==0]
    assert len(block)==27
    for cols in combinations(range(4),3):
        vals=Counter(tuple(x[i] for i in cols) for x in block)
        assert len(vals)==27 and set(vals.values())=={1}
    # Uniform mixture over three residue arrangements recovers uniform words.
    assert all(sum((sum(x)%3==q) for q in range(3))==1 for x in product(range(3),repeat=4))
    a=Counter(map(sum,block))
    counts=Counter({0:1})
    for _ in range(n//4):
        old=counts
        counts=Counter()
        for k,d in old.items():
            for j,b in a.items():counts[j+k]+=d*b
    den=27**(n//4)
    assert sum(counts.values())==den
    ready=sum(min(d,shell(n-3)[k-3]//(L*2**m)) for k,d in counts.items() if 3<=k<=2*n-3)
    good=Q(ready,den)
    return good,good*(1-8*Q(7*m,L)**2-2*Q(5,6)**min(512,L))

if __name__=='__main__':
    print('Existence by finite convex reduction. N=192, L=2^20. Static marginals through h.')
    for h,m in [(12,128),(24,96),(32,64),(48,16)]:
        D,t,q,f=rank_bound(192,h,m,2**20)
        assert f>Q(99999,100000)
        print('h %d   M %3d   radius %3d   charge loss bound %.6g   floor %.10f'%(h,m,t,q,f))
        print('  support cap',D)
    print('Explicit independent groups of four. All three-site inputs are uniform.')
    for m in [16,32,48,64]:
        g,f=blocks(192,m,2**16)
        print('M %2d   launch %.9f   floor %.9f   unknown-arrangement mean %.4e'%(m,g,f,2.**-m))
        if m==32:assert f>Q(999,1000)
