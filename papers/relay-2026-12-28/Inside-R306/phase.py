"""Competing fixed-charge states, orthogonality and pair test. See Phase.md."""
from math import comb, ceil
from fractions import Fraction as F
from itertools import combinations
from charge import words, law, best
import numpy as np


def residues(k,j):
    # Direct enumeration of all occupied subsets (including the weight extrema).
    histogram=[0]*k
    for occ in combinations(range(k),j):
        histogram[sum(occ)%k]+=1
    return histogram


def controls():
    for k in (3,13):
        for j in range(1,k):
            assert len(set(residues(k,j)))==1
        assert sum(residues(k,k))==1
        print(k,"sites, all interior weight sectors have equal phase multiplicities.")
    for m in range(1,9):
        for t in range(1,8):
            shared=m+6-t
            assert law(14,13,shared)[shared] and law(14,13,shared+1)[shared]
            if shared==0 or shared==13:
                assert (m,t) in [(1,7),(8,1)]
            else:
                assert len(set(residues(13,shared)))==1
    assert F(13,14)*F('.512')+F(1,14)<F('.547')
    assert F('.9245')-F('.917405')==F('.007095')
    print("m=8 endpoint collision: second score < .547. Other collisions orthogonal.")
    print("Occupation statistics agree. Guaranteed gap exceeds 0.7095 percentage points.")


def four():
    # Four balancing sites, first three accessible. Phase is applied only at M=1.
    k=3
    omega=np.exp(2j*np.pi/3)
    Z=np.array([omega**sum(i for i in range(k) if x&(1<<i)) for x in range(2**k)])
    mats=[]
    for m in [2,1]:
        state=np.zeros((8,2),complex)
        for w in words(4,m):
            state[w%8,w>>3]=1/np.sqrt(comb(4,m))
        mats.append(state)
    a,b=mats
    twisted=Z[:,None]*b
    assert np.allclose(abs(b)**2,abs(twisted)**2,rtol=0,atol=1e-15)
    for B,ex in [(b,.75),(twisted,1.)]:
        R,S=a@a.conj().T,B@B.conj().T
        d=np.abs(np.linalg.eigvalsh(R-S)).sum()
        assert abs(.5+d/4-ex)<1e-14
    diag=np.diag(np.diag(b@b.conj().T))
    assert abs(.5+np.abs(np.linalg.eigvalsh(a@a.conj().T-diag)).sum()/4-.875)<1e-14
    assert best(4,3,2)==F(3,4)
    # Antisymmetric pair reading including the two possible occupations of the rest.
    def singlet(A,i,j):
        flat=A.T.ravel()
        ix=[x for x in range(16) if x&(1<<i) and not x&(1<<j)]
        return sum(abs(flat[x]-flat[x^(1<<i)^(1<<j)])**2/2 for x in ix)
    for v,expected in [(a,0),(b,0),(twisted,F(5,16))]:
        data=[singlet(v,i,j) for i,j in combinations(range(4),2)]
        assert abs(sum(data)/6-float(expected))<1e-13
    assert abs(singlet(twisted,0,1)-3/8)<1e-13
    assert singlet(twisted,0,3)<1e-13 and abs(singlet(twisted,1,3)-3/8)<1e-13
    print("Four-site two-time guess: counts 3/4, symmetric 3/4, twisted 1, single branch dephased 7/8.")
    print("Twisted single occupation: pair hits five pairs at 3/8, one at zero, 5/16 mean.")
    print("Ideal false negative after 13 independent mean-pair tests:",round((11/16)**13,8))
    assert F(11,16)**13<F(1,100)<F(11,16)**12


def gap():
    for n in range(2,10):
        for m in range(1,n):
            idx={x:i for i,x in enumerate(words(n,m))}
            L=np.zeros((len(idx),len(idx)))
            for x,s in idx.items():
                for i,j in combinations(range(n),2):
                    if ((x>>i)^(x>>j))&1:
                        y=x^(1<<i)^(1<<j)
                        L[s,s]+=.5
                        L[s,idx[y]]-=.5
            d=np.linalg.eigvalsh(L)
            assert abs(d[0])<1e-12 and abs(d[1]-n/2)<1e-12
    print("Pair penalty gap n/2 verified numerically in every internal sector through n=9.")


if __name__=='__main__':
    controls()
    four()
    gap()
