"""Finite local witnesses for the written sharpness proof. No large instance needed."""
import numpy as np
from itertools import product
from math import comb
from fractions import Fraction as Q
from records import build, support, reduced, dist, labels, subsets, unit

def main():
    # Enumerate every real sign convention of the 4-bit square, global sign fixed.
    x=np.arange(1<<4)
    plans=np.arange(1<<15)[:,None]
    g=((plans<<1)>>x)&1
    count=np.zeros(len(plans),dtype=int)
    top=[]
    for i in range(4):
        bit=1<<i
        others=15^bit
        inputs=np.array([v for v in x if not v&bit])
        # A={0,1} and B={2,3}. Opposite partners use i xor 1.
        a=g^g[:,x^bit]^((x&others==others)&(i<2))
        top.append(a[:,inputs].sum(axis=1)%2)
        changes=(a[:,inputs]!=a[:,inputs^(1<<(i^1))]).sum(axis=1)
        count+=changes
        assert np.all((top[-1]==0)|(changes>=2))
    assert np.all(sum(top)==2) and count.min()==4
    print('four bits, real phase conventions',len(count),'least mean sensitivity',Q(int(count.min()),8))

    # Fourth-root phases for each of the 4^4 choices of affine constant + 3 unit values.
    # Orthogonality can hold for two active increments but never three.
    ok=[]
    for p in product(range(4),repeat=4):
        z,*values=map(unit,p)
        inc=[t-z for t in values]
        if all(abs(z+sum(w*b for w,b in zip(inc,bits)))==1 for bits in product((0,1),repeat=3)):
            ok.append(sum(a!=0 for a in inc))
    assert max(ok)==2
    print('unit affine functions on three bits',len(ok),'maximum active',max(ok))

    # Two squares with opposite pairs {0,1} / {5,6} and {2,3} / {4,6}.
    n=7
    A=[(0,1),(2,3)]
    B=[(5,6),(4,6)]
    G={(i,j) for a,b in zip(A,B) for i in a for j in b}
    phases=[(i,sum(1<<j for j in a+b if j!=i),2) for a,b in zip(A,B) for i in a]
    M=build(n,[],phases,[])
    R=reduced(M,n)
    T=support(R,n)
    d=dist(n,G)
    assert G<=T and d[4,5]==4 and (4,5) in T
    assert max(d[i,j] for i,j in T)==4
    print('two squares, distance 4 pair',(4,5),'initial and reduced support sizes',len(support(M,n)),len(T))
    # One explicit sufficient (very loose) size for the probabilistic argument.
    N=10**12
    expectation=Q(comb(N,4)*144,N**3)
    short=sum(144**k for k in range(2,6))
    assert expectation-short>4*N
    print('existence check at N',N,'lower bound on expected surviving sets',int(expectation-short))
    print('Large existence uses the proof, not an enumerated device.')

if __name__=='__main__':main()
