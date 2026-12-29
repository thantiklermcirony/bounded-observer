"""R392. A phase sign read by a finite resonant reference.
Numerical checks of the tradeoff, two exact binomial tails and an analytic
clock-error estimate. No physical observations.
"""
from math import pi, sqrt, sin, cos, comb
from fractions import Fraction
import numpy as np


def neg(rho):
    n = len(rho)//2
    pt = rho.reshape(2,n,2,n).transpose(2,1,0,3).reshape(2*n,2*n)
    return -np.minimum(np.linalg.eigvalsh(pt),0).sum()


def lower(N, D, s, u):
    """Finite dual inequality for one N-site path of energy levels."""
    t = np.asarray(s)
    m = t[1:-1]
    d = (np.sqrt(1-m*m)-1)/2+(t[:-2]-t[2:])/4-(t[:-2]+t[2:])**2/(16*u)
    return max(0., min(d)*(1-D) - (1+u+max(abs(t)))*D/2)


def primal(a,b,c):
    # a and b are level populations, c nonnegative adjacent coherence.
    m = a[:-1]
    w = b[1:]
    return sum(np.maximum(0.,np.sqrt((m-w)**2+4*c*c)-m-w))/2


def shifted(N, delta):
    h = pi/N
    x = np.sin(h*(np.arange(N)+delta))/sqrt(N)
    y = np.sin(h*(np.arange(1,N+1)-delta))/sqrt(N)
    a,b,c = x**2,y**2,x[1:]*y[:-1]
    assert abs(sum(a+b)-1) < 5e-12
    D = 2*(1-1/N)*sin(delta*h)**2
    assert abs(1-2*sum(c)-D) < 5e-12
    v = primal(a,b,c)
    assert v <= (1-1/N)*(sin((1-delta)*h)**2-sin(delta*h)**2)+1e-12
    return a,b,c,D,v


def matrices():
    rng = np.random.default_rng(392)
    for n in range(2,13):
        for d in [0.,.1,.25,.4,.5]:
            a,b,c,D,v = shifted(n,d)
            rho = np.diag(np.r_[a,b])
            M = np.zeros_like(rho)
            for j in range(1,n):
                rho[j,n+j-1]=rho[n+j-1,j]=c[j-1]
                M[j,n+j-1]=M[n+j-1,j]=1
            Q = np.diag(np.r_[np.arange(n),np.arange(1,n+1)])
            assert np.allclose(rho@Q,Q@rho)
            assert np.allclose(M@Q,Q@M)
            assert np.linalg.eigvalsh(rho).min()>-1e-12
            assert abs(neg(rho)-v)<1e-12
            for ph in [0.,.712,pi]:
                R=np.diag(np.repeat([1.,np.exp(-1j*ph)],n))
                assert abs(np.trace(M@R@rho@R.conj().T)-(1-D)*cos(ph))<1e-12
        # A twirled product saturates the separable bound.
        u=np.sqrt(2/(n+1))*np.sin(pi*np.arange(1,n+1)/(n+1))
        assert abs(u[:-1]@u[1:]-cos(pi/(n+1)))<1e-12
        assert primal(u*u/2,u*u/2,u[:-1]*u[1:]/2)<1e-12
        for _ in range(50):
            a,b = rng.random((2,n))**3
            z=sum(a+b)
            a,b=a/z,b/z
            c=np.sqrt(a[1:]*b[:-1])*rng.random(n-1)
            V=2*sum(c)
            N=primal(a,b,c)
            C=cos(pi/(n+1))
            assert V <= C+(C+1/(4*C))*N+1e-12
            assert lower(n,1-V,rng.uniform(-1,1,n+1),rng.uniform(.1,1.9)) <= N+1e-12
    print("55 shifted states, 11 twirled products and 550 random paths passed.")


def hidden():
    # Unrestricted S,R correlations, nonstationary states, two separate
    # resonant chains and uneven hidden degeneracies.
    rng=np.random.default_rng(3921)
    for trial in range(24):
        levels=[np.repeat(np.arange(k),rng.integers(1,4,size=k)) for k in (4,3)]
        modes=np.r_[levels[0],levels[1]+.5]
        n=len(modes)
        rank=1+trial%5
        X=rng.normal(size=(2*n,rank))+1j*rng.normal(size=(2*n,rank))
        rho=X@X.conj().T
        rho/=np.trace(rho).real
        a,b,c=np.zeros(4),np.zeros(4),np.zeros(3)
        M=np.zeros_like(rho)
        for off,k in ((0.,4),(.5,3)):
            blocks=[np.flatnonzero(modes==off+j) for j in range(k)]
            for j,I in enumerate(blocks):
                a[j]+=rho.diagonal()[I].real.sum()
                b[j]+=rho.diagonal()[I+n].real.sum()
                if j==0:
                    continue
                J=blocks[j-1]+n
                U,d,V=np.linalg.svd(rho[np.ix_(I,J)],full_matrices=False)
                c[j-1]+=d.sum()
                M[np.ix_(I,J)]=U@V
                M[np.ix_(J,I)]=(U@V).conj().T
        Q=np.diag(np.r_[modes,modes+1])
        assert np.allclose(Q@M,M@Q)
        assert np.linalg.norm(M,2)<=1+1e-12
        assert np.max(c*c-a[1:]*b[:-1])<1e-12
        assert primal(a,b,c)<=neg(rho)+1e-12
        assert abs(np.trace(M@rho)-2*sum(c))<1e-12
    print("24 nonstationary states with degenerate, disjoint ladders passed.")


def large():
    print("delta  levels    N^2 lower     N^2 upper   limiting cost")
    for d in (0.,.125,.25,.375):
        for n in (256,4096,65536):
            k=1-d if d else .999
            B=.5*n**.6
            h=pi/(n+2*B)
            s=2*k*h/np.tan((np.arange(n+1)+B)*h)
            L=lower(n,2*pi*pi*d*d/(n*n),s,k/(1-k))
            _,_,_,_,U=shifted(n,d)
            assert L<=U+1e-11
            print("%5.3f %7d   %10.4f    %10.4f      %10.4f" %
                  (d,n,n*n*L,n*n*U,(1-2*d)*pi*pi))


def paths():
    # Full sign histories on the single-excitation sector.
    from itertools import product
    p0=np.diag([1.,0.])
    p1=np.diag([0.,1.])
    X=np.array([[0.,1.],[1.,0.]])
    Y=np.array([[0.,-1j],[1j,0.]])
    Z=p0-p1
    W=np.eye(4)[:,[1,2]]
    G=np.kron(p1,np.eye(2))+np.kron(np.eye(2),p1)
    Q=np.diag([0.,0.,1.,1.])
    signs=(X,Y,Z)
    ops=tuple(W@a@W.T+np.diag([1.,0.,0.,-1.]) for a in signs)
    for a in ops:
        assert np.allclose(a@G,G@a) and np.allclose(a@a,np.eye(4))
    for labels in product(range(3),repeat=3):
        for outcomes in product([-1,1],repeat=3):
            state=W@W.T/2
            simple=np.eye(2)/2
            for i,o,angle in zip(labels,outcomes,(0.,.372,-.905)):
                V=np.diag(np.exp(-1j*angle*np.diag(Q)))
                U=np.diag(np.exp(-1j*angle*np.diag(p1)))
                P=(np.eye(4)+o*ops[i])/2
                p=(np.eye(2)+o*signs[i])/2
                state=P@V@state@V.conj().T@P
                simple=p@U@simple@U.conj().T@p
            assert np.allclose(state,W@simple@W.T)
    print("216 three-read branches matched under all three encoded signs.")


def finite():
    d=16384
    h=64/d
    p=(2*h)**3.5
    alpha=6*pi*h
    beta=h*h*2*pi*(2+3*pi)
    zeta=(2+80*pi/h)*p
    err=2*(beta+alpha**2/2+4*p+zeta)+(alpha+4*p+zeta)**2
    assert err<.019
    print("R390 reader d=%d. Analytic total variation bound %.9f." % (d,err))
    def tail(p):
        return sum(Fraction(comb(64,j)*p**j*(1000-p)**(64-j),1000**64)
                   for j in range(59,65))
    false=tail(769)
    miss=1-tail(981)
    assert max(false,miss) < Fraction(14,10000)
    print("59/64 count. Binomial bounds %.10f and %.10f." % (false,miss))


if __name__=="__main__":
    matrices()
    hidden()
    large()
    paths()
    finite()
