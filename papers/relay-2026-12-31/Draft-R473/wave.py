"""Convergence check for the full twenty-component step on a periodic slice.

Physical length and elapsed time 2*pi. One direction varies. The other two
are Fourier modes. Independent continuum reference by spectral truncation.
"""
import numpy as np
from lattice import G, CHI, E, R, RAIL

PI = np.pi
V = np.kron(RAIL[:,None], E)
ALPHA = -1j*CHI@np.array(G)
S0 = np.kron(np.diag([1,-1,-1,-1,-1]),CHI)
B = (np.sqrt(2)*np.exp(7j*PI/12)-1)/1j
ENC = (V+B*S0@V)/np.sqrt(1+abs(B)**2)
C = np.exp(-1j*PI/3)*np.kron(np.eye(5)-1j*R,E)/2
U0 = C@(np.eye(20)+1j*S0)
SPEED = 1/(8*np.sqrt(3))
TRANSVERSE = np.array([0,2,-1,0])
P = (E+np.array(G))/2


def coefficients(x):
    return np.array([.5*np.cos(x),.25*np.cos(2*x),-.3*np.sin(x),1.+.4*np.sin(x)])


def reference(n):
    # Continuum generator in orthonormal Fourier modes exp(i*k*x).
    k = np.arange(-n//2,n//2)
    x = np.arange(n)*2*PI/n
    c = np.fft.fft(coefficients(x),axis=1)/n
    d = (k[:,None]-k[None,:])%n
    delta = np.abs(k[:,None]-k[None,:])<=2
    h = np.kron(np.diag(-k),ALPHA[0])
    for j in range(4):
        h += np.kron(c[j,d]*delta+np.eye(n)*TRANSVERSE[j], ALPHA[j])
    assert abs(h-h.conj().T).max()<1e-12
    eig, w = np.linalg.eigh(h)
    psi = np.zeros((n,4,4),complex)
    psi[n//2] = E/np.sqrt(1.25)
    psi[n//2+1] = .5*E/np.sqrt(1.25)
    a = w@(np.exp(-2j*PI*SPEED*eig)[:,None]*(w.conj().T@psi.reshape(-1,4)))
    return k,a.reshape(-1,4,4)


def tick(v, u):
    # v[x,route,spin,input]. Forward and inverse use the same links.
    s = np.empty_like(v)
    s[:,0] = CHI@v[:,0]
    for j in range(4):
        z = v[:,j+1]
        phase = u[j,:,None,None]
        f = phase*(np.roll(z,1,axis=0) if j==0 else z)
        b = phase.conj()*z
        if j==0:
            b = np.roll(b,-1,axis=0)
        s[:,j+1] = -CHI@(P[j]@f+(E-P[j])@b)
    return (C@(v+1j*s).reshape(-1,20,4)).reshape(v.shape)


def simulate(n, ref):
    k,a = ref
    x = np.arange(n)*2*PI/n
    target = (np.exp(1j*np.outer(x,k))@a.reshape(len(k),-1)).reshape(n,4,4)
    phi = (1+.5*np.exp(1j*x))/np.sqrt(1.25)
    v = (phi[:,None,None]*ENC).reshape(n,5,4,4)
    phases = np.exp(2j*PI/n*(coefficients(x)+TRANSVERSE[:,None]))
    for _ in range(n):
        v = tick(v, phases)
    assert np.max(abs(v.reshape(-1,4).conj().T@v.reshape(-1,4)/n-E))<1e-11
    return np.linalg.norm((v.reshape(n,20,4)-ENC@target).reshape(-1,4),2)/np.sqrt(n)


def first_order():
    assert np.max(abs(ENC.conj().T@ENC-E))<1e-12
    assert np.max(abs(U0@ENC-ENC))<1e-12
    proj = ENC@ENC.conj().T
    for j in range(4):
        d = np.zeros((20,20),complex)
        d[4*j+4:4*j+8,4*j+4:4*j+8] = ALPHA[j]
        u = 1j*C@d@ENC
        a = -1j*SPEED*ALPHA[j]
        assert abs(ENC.conj().T@u-a).max()<1e-12
        corr = np.linalg.solve(np.eye(20)-U0+proj,(np.eye(20)-proj)@u)
        assert abs(ENC.conj().T@corr).max()<1e-12
        assert abs(u+U0@corr-corr-ENC@a).max()<1e-12


if __name__=="__main__":
    first_order()
    print("four first-order correctors and encoder checked")
    k,a = reference(64)
    _,b = reference(96)
    assert abs(a-b[16:80]).max()<1.e-12
    assert abs(b[:16]).max()+abs(b[80:]).max()<1.e-12
    print("spectral truncations 64 and 96 agree to 1e-12")
    print("full outputs at time 2*pi, worst error over input spinors")
    print("steps   error         steps*error")
    errors = []
    for n in (24,48,96,192,384):
        err = simulate(n,(k,a))
        print("%4d    %.9f   %.9f"%(n,err,n*err))
        errors.append(err)
    assert all(y<x for x,y in zip(errors,errors[1:]))
    assert 1.6<errors[-2]/errors[-1]<2.4
