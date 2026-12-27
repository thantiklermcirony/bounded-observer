"""Hypergeometric and coherent checks. Clocks and battery counts in Charge.md."""
from fractions import Fraction as F
from math import comb,sqrt
from itertools import combinations
from functools import lru_cache
import numpy as np


def c(n,k):
    return comb(n,k) if 0<=k<=n else 0


@lru_cache(None)
def law(n,k,m):
    return tuple(F(c(m,j)*c(n-m,k-j),comb(n,k)) for j in range(k+1))


def best(n,k,m):
    return sum(max(a,b) for a,b in zip(law(n,k,m),law(n,k,m-1)))/2


def words(n,m):
    return [sum(1<<i for i in S) for S in combinations(range(n),m)]


def reductions(n,k,m):
    # Direct coefficient matrix across a cut, then a partial trace.
    mat=np.zeros((2**k,2**(n-k)))
    for w in words(n,m):
        mat[w%(2**k),w>>k]=1/sqrt(comb(n,m))
    return mat@mat.T


def main():
    pairs=0
    for n in range(1,21):
        for k in range(n+1):
            for m in range(n+1):
                L=law(n,k,m)
                assert sum(L)==1 and sum(j*x for j,x in enumerate(L))==F(k*m,n)
                assert L==tuple(F(c(k,j)*c(n-k,m-j),comb(n,m)) for j in range(k+1))
                if m>0 and k>0:
                    assert best(n,k,m)>=best(n,k-1,m)
                    pairs+=1
                if k==1 and m:
                    assert best(n,1,m)==F(n+1,2*n)
                if k==n and m:
                    assert best(n,k,m)==1
    print("Exact adjacent-charge comparisons through 20 sites:",pairs)
    checked=0
    for n in range(1,9):
        for k in range(n+1):
            sets=words(n,k)
            for m in range(n+1):
                # All occupation words separately, including extreme sectors.
                for word in words(n,m):
                    counts=[0]*(k+1)
                    for A in sets:
                        counts[(word&A).bit_count()]+=1
                    assert tuple(F(u,len(sets)) for u in counts)==law(n,k,m)
                    checked+=1
                R=reductions(n,k,m)
                diag=np.zeros_like(R)
                for j,h in enumerate(law(n,k,m)):
                    lab=words(k,j)
                    diag[np.ix_(lab,lab)]=float(h)/len(lab)
                assert np.linalg.norm(diag-R)<1e-12
                if m:
                    tr=np.abs(np.linalg.eigvalsh(R-reductions(n,k,m-1))).sum()
                    assert abs(.5+tr/4-float(best(n,k,m)))<1e-12
    print("All labelled words and cut sizes through eight sites:",checked)
    print("Dicke partial traces and optimal binary discrimination passed.")
    # Explicit nontrivial launch, including coherent off-diagonal entries of the battery.
    n=7
    S=np.zeros(2*2**n)
    for b,m in enumerate([4,3]):
        S[np.array(words(n,m))+b*2**n]=sqrt((.3 if b==0 else .7)/comb(n,m))
    v=np.zeros_like(S)
    v[15]=1
    d=(S-v)/np.linalg.norm(S-v)
    assert np.linalg.norm(v-2*d*np.dot(d,v)-S)<1e-13
    assert all(i.bit_count()==4 for i in np.nonzero(d)[0])
    print("Single charge sector launch verified for 8 binary sites.")
    print("m | one-site guess | 13-site guess | shared chance for time 7")
    for m in range(1,9):
        print(m,best(14,1,m),best(14,13,m),F(m,14))


if __name__=="__main__":
    main()
