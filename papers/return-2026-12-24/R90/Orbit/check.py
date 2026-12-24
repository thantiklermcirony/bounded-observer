"""Independent checks of a fixed-total-energy clock and a lifted detector."""
from pathlib import Path
from runpy import run_path
from fractions import Fraction as F
from math import comb,sqrt,pi
from itertools import combinations
import numpy as np

def windows():
    n=0
    for h in range(1,7):
        for L in range(1,10):
            for pts in combinations(range(10),L):
                masses={x:F(x+1,sum(i+1 for i in pts)) for x in pts}
                rate=sum(min(masses.get(j-i,F(0)) for i in range(h+1)) for j in pts)
                assert rate<=F(max(0,L-h),L)
                n+=1
            uni=sum(F(1,L) for j in range(h,L))
            assert uni==F(max(0,L-h),L)
    print(n,'finite-set reference checks, including unequal weights and gaps')
    assert F(17-16,17)==F(1,17)

def clock():
    # n=h in the 17 x 17 system. The total energy remains fixed.
    h=16
    k=np.arange(h+1)
    B=np.array([comb(h,j) for j in k],float)
    H=np.diag((k[:,None]+k[None,:]).ravel())
    V=np.eye((h+1)**2)[:,k*(h+1)+h-k]
    assert np.array_equal(H@V,h*V)
    # Symmetric Hadamard (energy to position). Matrix elements via binomials.
    S=np.array([[sqrt(B[j]/B[i])/2**(h/2)*sum((-1)**a*comb(j,a)*comb(h-j,i-a)
        for a in range(i+1)) for j in range(h+1)] for i in range(h+1)])
    assert np.linalg.norm(S.T@S-np.eye(17))<1e-12
    basis=np.diag(1j**k)@S
    g=run_path(str(Path(__file__).resolve().parents[1]/'Coherent/check.py'))
    for both in (False,True):
        L,Q=g['matrix'](both)
        K=(np.sqrt(B)[:,None]*np.array(L,float)/float(Q)/np.sqrt(B)[None,:])*(2.**(k-h))[None,:]
        A=V@basis.conj().T@K@basis@V.T
        assert np.linalg.norm(H@A-A@H)<1e-12
        assert np.linalg.eigvalsh(K.T@K)[-1]<1
        n=0
        for u in np.linspace(0,2*pi if both else pi,257):
            # z=e^(+iu). (1-z) has phase -i relative to (1+z).
            z=np.exp(1j*u)
            y=V@(np.sqrt(B/2**h)*z**k)
            X=y.reshape((17,17))
            for R in (X@X.conj().T,X.conj().T@X):
                assert np.linalg.norm(R-np.diag(B/2**h))<1e-12
            p=np.sin(u/2)**2
            before=abs(basis@(V.T@y))**2
            assert max(abs(before-B*p**k*(1-p)**(h-k)))<1e-12
            raw=abs(basis@(V.T@(A@y)))**2
            assert raw.sum()>=(4 if both else 1024)/4**16*(1-1e-8)
            goal=4*p/(1+3*p)
            assert abs(raw/raw.sum()-B*goal**k*(1-goal)**(h-k)).sum()/2 < (.001 if both else .0001)
            n+=1
        print('Lifted', 'two-leg' if both else 'outward', 'filter:',n,'phases, unchanged marginals, total energy 16')
    eps=F(2,10**10)
    assert F(1,10000)+eps/(F(1024,4**16)-eps)<F(1,1000)
    print('Unconditional error 2e-10 sufficient for outward conditional error <0.001')

if __name__=='__main__':
    windows()
    clock()
