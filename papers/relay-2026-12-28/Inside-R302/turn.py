"""Exact probabilities after 230 pairs of reflections. No approximation in decisions."""
from fractions import Fraction as F
from math import acos, cos
import numpy as np

c,a,b=F(63,253),F(64,253),F(2945,11891)

def return_rate(x,n):
    v=2*x-1
    p,q=v.numerator,v.denominator
    l,h=1,p
    for _ in range(n):
        l,h=h,2*p*h-q*q*l
    return F(l*l,q**(2*n))

def independent(x,n):
    """Numerical check from physical plane reflections."""
    X=float(x)
    v=np.sqrt(np.array([X,1-X]))
    P=np.diag([1.,0.])
    Q=np.outer(v,v)
    W=(2*P-np.eye(2))@(2*Q-np.eye(2))
    return np.linalg.matrix_power(W,n)[0,0]**2

def demo():
    n=230
    u,v,w=[return_rate(x,n) for x in (c,a,b)]
    assert u<F(26,10**7)
    assert F(749,1000)<v<F(750,1000)
    assert F(432,1000)<w<F(433,1000)
    weighted=(64*v+188*w)/252
    assert weighted>F(513,1000)
    for x,l in zip((c,a,b),(u,v,w)):
        assert abs(float(l)-independent(x,n))<1e-11
        assert abs(float(l)-cos(n*acos(float(2*x-1)))**2)<1e-11
    print('One final return probability at 230 pairs')
    print('Flat %.12f, upper %.12f, lower %.12f, mixed %.12f'%(u,v,w,weighted))
    for m,p,eta in [(10,weighted,F(0)),(13,min(v,w),F(0)),(13,min(v,w),F(7,100000))]:
        err1=m*(u+eta)
        err2=(1-p+eta)**m
        assert max(err1,err2)<F(1,1000)
        print('%d runs, probability error %.6f. False signal <= %.9f. Miss <= %.9f.'%
              (m,eta,err1,err2))

    # Matching forward sector means for an exactly flat silence rival.
    D=252
    dims=(210,210,120,120,45,45,10)
    N=sum(dims)
    L=np.exp(2j*np.pi*((np.arange(N)[:,None]*np.arange(D))%N)/N)/np.sqrt(N)
    V=np.vstack((np.eye(D)*np.sqrt(float(c)),L*np.sqrt(1-float(c))))
    assert np.linalg.norm(V.conj().T@V-np.eye(D))<1e-11
    i=0
    for h in (252,)+dims:
        X=V[i:i+h,:]
        assert abs(np.linalg.norm(X)**2/D-h/1012)<1e-12
        i+=h
    # One may right-compose V by a unitary eigenbasis. A similar construction
    # for the variable case is supplied by R301. Here test arbitrary rotations.
    rng=np.random.default_rng(302)
    for dim in (3,11):
        q=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
        W=np.linalg.qr(q)[0]
        V=np.vstack([np.diag(np.sqrt([float(a)]+[float(b)]*(dim-1))),
                     np.diag(np.sqrt([1-float(a)]+[1-float(b)]*(dim-1)))])@W
        P=np.diag([1.]*dim+[0.]*dim)
        Q=V@V.conj().T
        G=(2*P-np.eye(2*dim))@(2*Q-np.eye(2*dim))
        H=np.linalg.matrix_power(G,n)[:dim,:dim]
        assert np.max(abs(np.linalg.eigvalsh(H.conj().T@H)-
                          np.array([float(w)]*(dim-1)+[float(v)])))<1e-10
    print('Flat rival means and rotated subspace checks passed.')

if __name__=='__main__':
    demo()
