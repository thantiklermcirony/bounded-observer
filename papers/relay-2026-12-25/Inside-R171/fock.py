"""Exact single-mode port implementation and an independent norm check.
A normalized matrix entry is divided by sqrt(i! j!). In this basis
the attenuator formula and all normal monomials have rational entries.
"""
from fractions import Fraction as F
from math import factorial as fac,comb
import numpy as np

a=(-F(1,3),F(2,3),F(2,3))
def s(k):return sum(t**k for t in a)

def lift(X, b):
    # Normalized |i><j| element under the dual, losing l excitations.
    def entry(i,j):
        return sum((1-b*b)**l*b**(i+j-2*l)*X[i-l][j-l]/fac(l)
                   for l in range(min(i,j)+1))
    return [[entry(i,j) for j in range(len(X))] for i in range(len(X))]

def monomial(p,q,N):
    return [[F(1,fac(i-p)) if i>=p and i-p==j-q else F(0)
             for j in range(N+1)] for i in range(N+1)]

def exact(N):
    n=0
    for p in range(N+1):
        for q in range(N+1):
            X=monomial(p,q,N)
            Y=[lift(X,t) for t in a]
            assert all(sum(A[i][j] for A in Y)==X[i][j]*s(p+q)
                       for i in range(N+1) for j in range(N+1))
            n+=1
    assert s(1)==s(2)==1 and s(3)==F(5,9)
    assert max(s(k) for k in range(3,2*N+1))==F(5,9)
    print(n,"single-mode normally ordered matrices checked in rational arithmetic.")
    print("Degrees 1..6",*(s(k) for k in range(1,7)))
    # For a real normalized vacuum-plus-three superposition,
    # the |0><3| + h.c. signal is 1, its port sum is s(3).
    print("Pure number tests see zero. Coherent superposition defect",1-s(3))

def kraus(b,N):
    out=[]
    for lost in range(N+1):
        t=np.zeros((N+1,N+1))
        for i in range(lost,N+1):
            t[i-lost,i]=(comb(i,lost)*(1-b*b)**lost)**.5*b**(i-lost)
        out.append(t)
    assert np.max(np.abs(sum(t.T@t for t in out)-np.eye(N+1)))<1e-11
    return out

def exercise(N,gen):
    ops=sum([kraus(float(b),N) for b in a],[])
    K=lambda X:sum(t.T@X@t for t in ops)
    norm=lambda X:np.max(np.abs(np.linalg.eigvalsh(X)))
    low=np.add.outer(np.arange(N+1),np.arange(N+1))<=2
    ladder=np.diag(np.sqrt(np.arange(1,N+1)),1)
    for X in [ladder,ladder.T,ladder@ladder,ladder.T@ladder.T,ladder.T@ladder]:
        assert np.max(np.abs(K(X)-X))<1e-10
    for i in range(10):
        Z=gen.normal(size=low.shape)+1j*gen.normal(size=low.shape)
        A=(Z+Z.conj().T)
        A[low]=0
        D=A-K(A)
        assert np.max(np.abs(D[low]))<1e-13 and norm(A)<10*N*norm(D)
    H=np.diag(np.maximum(0,np.arange(N+1)-1))
    err=norm(H-K(H))
    ref=2-sum((1-t*t)**N for t in a)
    assert abs(err-float(ref))<1e-9
    assert norm(H)==N-1 and norm(H)/err>=(N-1)/2
    print("N, low-calibrated discrepancy, port defect, ratio",N,N-1,"%.6f %.6f"%(err,(N-1)/err))

def lower():
    total=0
    for n in range(2,19):
        for r in range(n+1):
            orig=F(r*(n-r),n)
            actual=F(0)
            for b in a:
                p=b*b
                actual+=sum(comb(r,i)*comb(n-r,j)*p**(i+j)*(1-p)**(n-i-j)*F(i*j,i+j)
                   for i in range(1,r+1) for j in range(1,n-r+1))
            defect=F(r*(n-r),n*(n-1))*(2-sum((1-t*t)**n for t in a))
            assert 0<=defect<=1 and orig-actual==defect
            if r*2==n: assert orig/2==F(n,8)
            total+=1
    print(total,"exact two-mode loss tests. Even cutoffs give best-fit error at least N/8.")

def rotor():
    checks=0
    for m in range(-120,121):
        for l in range(-25,26):
            assert (2*m+l)**2 % 2 == l % 2
            checks+=1
    print(checks,"integer rotor phases.")
    # Direct diagonalization with nonconstant connection g=(1-cos(theta))/2.
    # A smooth test signal is far from the truncation edges.
    for n in (12,20,36):
        x=np.arange(-n,n+1)
        state=np.exp(-x*x/3.0)*(1+0.25j*x)
        state/=np.linalg.norm(state)
        mx=0
        for l in range(-5,6):
            D=np.diag(x+l/2)-np.diag(np.full(2*n,l/4),1)-np.diag(np.full(2*n,l/4),-1)
            val,Q=np.linalg.eigh(D)
            final=Q@(np.exp(-4j*np.pi*val**2)*(Q.T@state))
            mx=max(mx,np.linalg.norm(final-(-1)**l*state))
        print("Rotor Fourier cutoff",n,"error below",next(t for t in [1e-9,1e-6,1e-3,0.1,2.1] if mx<t))
    assert mx<1e-9

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    exact(8)
    rng=np.random.default_rng(171)
    for n in [2,4,8,16,32]:exercise(n,rng)
    lower()
    rotor()
    print("PASS")
