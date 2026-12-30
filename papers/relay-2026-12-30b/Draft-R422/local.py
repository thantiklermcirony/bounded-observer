"""Private R422 checks. The asymptotic claims are analytic."""
import numpy as np
from math import pi, sin, sqrt, ceil, log2, e
from scipy.linalg import eigh
from scipy.stats import binom

def cheb(k,x):
    a,b=1,x
    for _ in range(k):
        a,b=b,2*x*b-a
    return a

# Exact integer floor calculation at Delta=1. Store delta as 1/D.
D=2
for N in range(1,6):
    n=(2*D-1).bit_length()
    assert 2**n>=2*D
    D*=2*cheb(n-1,3)
    assert D<=2**((7*4**N-4)//3)
    print('local propagation steps %d, floor >= 2^(-%d)'%(N,(D-1).bit_length()))

def matrices(n,d,J=1.):
    T=pi*(n+1)/(2*J)
    dim=2*(n+1)
    H=np.zeros((dim,dim))
    for j in range(1,n+1):
        mid=j==(n+1)//2
        v=pi/(2*T)*sqrt(j*(n+1-j))
        for f in [0,1]:
            k=2*(j-1)+f
            t=2*j+(1-f if mid else f)
            H[k,t]=H[t,k]=v*(d if mid else 1)
    assert abs(H).sum(axis=0).max()<=J+1e-13
    return T,H

cases=0
for n in (1,3,5,9,15,31,63):
    for d in (0,1):
        T,H=matrices(n,d)
        energies,basis=eigh(H)
        assert max(abs(energies))<=1+1e-12
        for t in np.linspace(0,2*T,65):
            v=basis@(basis[0]*np.exp(-1j*energies*t))
            observed=sum(abs(v[1::2])**2)
            p=sin(pi*t/(2*T))**2
            expected=d*binom.sf(n//2,n,p)
            assert abs(observed-expected)<1e-11
            if .75*T<=t<=T:
                assert abs(d-observed)<=2**(-n/2)+1e-11
            if abs(t-T)<=.5:
                assert abs(d-observed)<=(1/(n+1))**n+1e-11
            cases+=1
print(cases,'full single-excitation Hamiltonian/flag comparisons passed')
print('J=1 w=1. Sufficient odd n and peak time T')
for bits in [10,30,60,120,240]:
    nf=2*bits+1
    n=1
    while n*log2(n+1)<bits:
        n+=2
    for k,z in [(nf,7.),(n,pi*(n+1))]:
        b=pi*(k+1)/2+(.5 if k==n else 0)
        degree=max(2,ceil(4*e*b))
        assert 2+(degree-1)*log2(2*z)>=bits
    print('2^(-%d) fractional %d T %.3f, fixed %d T %.3f'%
          (bits,nf,pi*(nf+1)/2,n,pi*(n+1)/2))
