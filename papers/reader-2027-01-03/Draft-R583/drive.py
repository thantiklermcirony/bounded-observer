"""Fixed-duration one-site drive, with rational lower bounds and numerical controls."""
from fractions import Fraction as F
from math import comb, factorial, pi, sqrt, sin
import numpy as np


def tail(n,k,p):
    return sum(comb(n,r)*p**r*(1-p)**(n-r) for r in range(k,n+1))


def drive():
    # Basis 00,(01-10)/sqrt(2),(01+10)/sqrt(2),11. Units w=1.
    h=np.array([[0,-1,1,0],[-1,0,0,1],[1,0,128,1],[0,1,1,128]],dtype=object)
    P2=np.array([[0,0,0,0],[0,1,-1,0],[0,-1,1,0],[0,0,0,2]],dtype=object)
    weights=np.diag([4,2,2,1]).astype(object)
    # Evolve for 201. Evaluate degree-12 Taylor polynomial on 1/1024 step.
    D=128*1024
    d=D**12*factorial(12)
    A=np.zeros_like(h)
    B=A.copy()
    term=np.eye(4,dtype=object)
    for k in range(13):
        c=d//(D**k*factorial(k))
        if k%2:
            B+=(-1)**((k+1)//2)*c*term
        else:
            A+=(-1)**(k//2)*c*term
        term=term@(201*h)
    rem=F(2,4**13*factorial(13))
    assert F(201*130,D)<F(1,4)
    assert rem<F(1,10**17)
    for _ in range(10):
        A,B=A@A-B@B,A@B+B@A
        d=d*d
    v=F(int(np.trace(P2@(A@weights@A.T+B@weights@B.T))),18*d*d)
    assert v-F(1,10**12)>F(4999,10000)
    print('Degree-12 scaled Taylor with exact integer squaring: %.12f'%float(v))
    print('Rigorous probability error under 1e-12')
    e,u=np.linalg.eigh(h.astype(float)/128)
    V=(u*np.exp(-201j*e))@u.T
    numerical=(np.trace(P2.astype(float)@V@weights.astype(float)@V.conj().T)/18).real
    assert abs(numerical-float(v))<1.e-12
    # Independently check in the ordinary computational basis.
    X=np.kron([[0.,1.],[1.,0.]],np.eye(2))
    N=np.diag([0.,1.,1.,2.])
    psi=np.array([0,1,-1,0])/sqrt(2)
    H=2*N-np.outer(psi,psi)-np.diag([0,0,0,1])
    g=1/(64*sqrt(2))
    e,u=np.linalg.eigh(H-N+g*X)
    V=(u*np.exp(-201j*e))@u.T
    assert abs(float(v)-np.diag(V@weights.astype(float)@V.conj().T)[2:].sum()/9)<1.e-12
    print('Both bases agree with the rational approximation')


def null_checks():
    rng=np.random.default_rng(583)
    for i in range(300):
        n=2+i%4
        N=np.array([k.bit_count() for k in range(2**n)])
        A=np.diag(N*1.4).astype(complex)
        for j in range(n+1):
            I=np.where(N==j)[0]
            M=rng.normal(size=(len(I),len(I)))+1j*rng.normal(size=(len(I),len(I)))
            M=M+M.conj().T
            A[np.ix_(I,I)]+=M/(8*np.linalg.norm(M,2))
        # Adjacent sectors separated by at least 1 in rotating frame.
        g=rng.uniform(0.001,0.25)
        X=np.kron([[0.,1.],[1.,0.]],np.eye(2**(n-1)))
        e,u=np.linalg.eigh(A+g*X)
        U=(u*np.exp(-1j*e*rng.uniform(0.,500.)))@u.conj().T
        q=rng.uniform(.01,.49)
        w=q**N*(1-q)**(n-N)
        weights=abs(U)**2*w[None,:]
        crossing=weights[N[:,None]!=N[None,:]].sum()
        assert abs(weights[2**(n-1):].sum()-q)<=crossing+1e-11
        assert crossing<=(2*g)**2+1e-11
    print('300 rotating-frame gap controls satisfy the leakage and reading bounds')


def counts():
    assert sin(3*pi/16)**2<.308659
    pairs=((155,62,F(308659,10**6),F(1,2)),(324,139,F(35,96),F(4999,10000)))
    power=F(1)
    for n,k,null,alt in pairs:
        b,a=tail(n,k,null),tail(n,k,alt)
        print('At least %d of %d. Null tail <= %.9f, alternative tail >= %.9f'
              %(k,n,float(b)+1e-9,float(a)-1e-9))
        assert b<F(1,100)
        power*=a
    assert power>F(99,100)
    print('Joint power exceeds %.9f'%(float(power)-1e-9))


if __name__=='__main__':
    drive()
    null_checks()
    counts()
