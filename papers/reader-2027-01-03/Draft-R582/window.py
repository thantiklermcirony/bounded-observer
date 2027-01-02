"""Conditional logarithms on a quantum overlap. Local, ideal calculations."""
from math import comb, pi, atanh, sin
import numpy as np


def spec(H, f):
    w, v = np.linalg.eigh(H)
    return (v * f(w)) @ v.conj().T


def rand(n, rng):
    T = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    S = T@T.conj().T + .2*np.eye(n)
    return S/S.trace().real


def data(rho, a, b, c):
    state = rho.reshape(a,b,c,a,b,c)
    ab = np.trace(state,axis1=2,axis2=5).reshape(a*b,a*b)
    bc = np.trace(state,axis1=0,axis2=3).reshape(b*c,b*c)
    m = np.trace(ab.reshape(a,b,a,b),axis1=0,axis2=2)
    L = np.kron(ab,np.eye(c))
    R = np.kron(np.eye(a),bc)
    M = np.kron(np.eye(a),np.kron(m,np.eye(c)))
    X,Z,Y = (spec(t,np.log) for t in (L,M,R))
    D,E = X-Z,Y-Z
    return L,M,R,X,Z,Y,D,E


def kick(L,E,D,s,c):
    U = spec(E,lambda w:np.exp(1j*s*w))
    return np.trace((L-U@L@U.conj().T)@D).real/c


def main():
    rng = np.random.default_rng(582)
    positives, zeros = 0,0
    for a,b,c in ((2,4,2),(2,4,3),(3,4,2)):
        for kind in ('product','split','random'):
            for _ in range(32):
                if kind=='product':
                    rho=np.kron(rand(a*b,rng),rand(c,rng))
                elif kind=='split':
                    rho=np.kron(rand(2*a,rng),rand(2*c,rng))
                else:
                    rho=rand(a*b*c,rng)
                L,M,R,X,Z,Y,D,E=data(rho,a,b,c)
                n=a*b*c
                comm=D@E-E@D
                width=np.ptp(np.linalg.eigvalsh(E))
                s=pi/width
                w=kick(L,E,D,s,c)
                s2=pi/(np.ptp(np.linalg.eigvalsh(Y))+np.ptp(np.linalg.eigvalsh(Z)))
                U=spec(Y,lambda v:np.exp(1j*s2*v))@spec(Z,lambda v:np.exp(-1j*s2*v))
                w2=np.trace((L-U@L@U.conj().T)@D).real/c
                H=X+E
                V=spec(H,np.exp)
                # Global completion = product of five half factors in the compatible case.
                theta=spec(L,np.sqrt)@spec(M,lambda x:1/np.sqrt(x))@spec(R,np.sqrt)
                if kind=='random':
                    assert min(w,w2)>1e-8 and np.linalg.norm(comm)>1e-5
                    assert np.linalg.norm(theta-theta.conj().T)>1e-6
                    positives+=1
                else:
                    assert max(abs(w),abs(w2))<1e-11 and np.linalg.norm(comm)<1e-10
                    assert np.linalg.norm(theta-theta.conj().T)<1e-11
                    assert np.linalg.norm(V-rho)<1e-11
                    if kind=='split':
                        assert np.linalg.norm(X@Y-Y@X)>1e-6
                    zeros+=1
                # Fourth-order path test, normalized maximally mixed input.
                t=1e-3
                ux,uz,uy=(spec(T,lambda x:np.exp(1j*t*x)) for T in (X,-Z,Y))
                gap=ux@uz@uy-uy@uz@ux
                pred=np.linalg.norm(comm)**2/(4*n)
                assert abs(np.linalg.norm(gap)**2/(4*n*t**4)-pred)<1e-4*(1+pred)
    print('Compatible product/split states checked:', zeros)
    print('Noncommuting examples with positive excess:', positives)
    print('Difference-generator and two-pulse tests agreed:', positives+zeros)
    print('Fourth-order path coefficients checked:', positives+zeros)
    b=atanh(.5)
    z=np.diag([1.,-1.])
    x=np.array([[0.,1.],[1.,0.]])
    P=np.kron(z,np.kron(x,np.eye(2)))
    for name,B in [('commuting',x),('incompatible',z)]:
        Q=np.kron(np.eye(2),np.kron(B,z))
        I=np.eye(8)
        rho=(I+.5*P)@(I+.5*Q)/8 if name=='commuting' else (I+.5*P+.5*Q)/8
        L,M,R,X,Z,Y,D,E=data(rho,2,2,2)
        for frac in (.5,1.,2.):
            t=frac*pi/(2*b)
            w=kick(L,E,D,t,2)
            assert abs(w-(0 if name=='commuting' else b*sin(t*b)**2))<1e-12
            if abs(w)<1e-13:w=0.
            print('%14s  s/s*=%.1f  excess %.9f'%(name,frac,w))
    prob=sum(comb(19,j)*3**j for j in range(10))/4**19
    print('19 trials, one-sided false alarm and miss %.10f'%prob)
    assert prob<.01


if __name__=='__main__':
    main()
