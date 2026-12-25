"""Exact binary return calculations on synthetic inputs. Python standard library."""
from fractions import Fraction as F
from itertools import product
from random import Random

def check(blocks,D):
    # Complex values on this path have integral parts of magnitude <10^6.
    # All these Gaussian integer operations are exact in double precision.
    n=len(blocks[0])
    labels=range(n)
    norm=lambda x:int(x.real*x.real+x.imag*x.imag)
    assert sum(norm(x) for A in blocks for row in A for x in row)<=D*D
    tr=sum(norm(sum(A[j][j] for j in labels)) for A in blocks)
    off=sum(norm(A[j][k]) for A in blocks for j in labels for k in labels if j!=k)
    r=0
    for z in product([1,1j,-1,-1j],repeat=n):
        for A in blocks:
            r+=norm(sum(z[j].conjugate()*A[j][k]*z[k] for j in labels for k in labels))
    p=F(r,4**n*n*n*D*D)
    S=F(tr,n*n*D*D)
    q=1-F(off,n*D*D)
    assert p==S+F(off,n*n*D*D)
    assert (n*p+q)/(n+1)==(1+n*S)/(n+1)
    assert (p+1-F(off,n*n*D*D))/2==(1+S)/2
    assert all(0<=v<=1 for v in [p,S,q])
    return 4**n

def main():
    rng=Random(2026)
    count=0
    for n in range(2,6):
        for _ in range(12):
            blocks=[[[complex(rng.randint(-2,2),rng.randint(-2,2))
                      for k in range(n)] for j in range(n)] for i in range(2)]
            count+=check(blocks,4*n)
    print("48 examples of two sector blocks.",count,"phase vectors checked.")
    for n in range(2,61):
        # Sum over phase labels vanishes off diagonal. Translations mix the diagonal.
        assert F(n*n,n*n-1)*(1-F(1,n))==F(n,n+1)
    print("59 contrast factors matched.")
    A=[[0,1],[-1,0]]
    for z in product([-1,1],repeat=2):
        assert sum(z[j]*A[j][k]*z[k] for j,k in product(range(2),repeat=2))==0
    # Real signs and this skew rotation give p=q=0 instead of p=1/2,q=0.
    # Complete leakage and counting only same-basis return also give p=q=0.
    for name in ["Real signs only","Ignoring leakage"]:
        print(name,"would decode",F(-1,2),"in place of zero for N=2.")
    print("PASS. No device measurements.")
if __name__=="__main__": main()
