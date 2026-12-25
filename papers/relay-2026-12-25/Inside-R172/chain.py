"""Exact spectral checks, inverse tridiagonal reconstruction and direct
comparison of different transfer geometries. Time is in units T, hbar=1.
"""
from fractions import Fraction as F
from math import comb, factorial, sin, cos, pi, prod
import numpy as np


def monic(roots):
    p = [1]
    for a in roots:
        p = [u-a*v for u,v in zip([0]+p,p+[0])]
    return p


def recover(n):
    # Shift and scale energies to x=(E-Emin)*T/pi.
    p,q = monic(range(0,2*n+1,2)), monic(range(1,2*n,2))
    for k in range(n,0,-1):
        # p=(x-a)q-w r
        a = q[-2]-p[-2]
        rem = [l-a*v-u for l,v,u in zip([0]+q,q+[0],p)]
        assert a==n and rem[-2:]==[0,0]
        w = rem[-3]
        assert w==F(k*(2*n-k+1),4)*(2 if k==n else 1)
        p,q = q,[F(v,w) for v in rem[:-2]]
    assert p==[-n,1] and q==[1]


def moments(d):
    mass = [F(comb(d,j),2**d) for j in range(d+1)]
    for k in range(d+1):
        val = sum((-1)**j * p * comb(j,k) for j,p in enumerate(mass))
        assert val==(F((-1)**d,2**d) if k==d else 0)
    assert sum(mass)==1
    assert sum(v*(j-F(d,2))**2 for j,v in enumerate(mass))==F(d,4)
    for j in range(1,d+1):
        others=[k for k in range(1,d+1) if j!=k]
        assert mass[0]*prod(others)+(-1)**j*mass[j]*prod(k-j for k in others)==0


def geometry(d):
    # General complex Hermitian layered graph. Endpoint blocks have
    # dimension >1. Auxiliary paths carry arbitrary other dynamics.
    rng = np.random.default_rng(172+d)
    m = 3
    dim = (d+1)*m
    H = np.zeros((dim,dim),complex)
    for k in range(d+1):
        i = k*m
        H[i,i] = d/2
        z = rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        H[i+1:i+m,i+1:i+m] = (z+z.conj().T)*d
        if k:
            H[i-m,i] = H[i,i-m] = -(k*(d-k+1))**.5/2
            H[i-m+1:i,i+1:i+m] = z
            H[i+1:i+m,i-m+1:i] = z.conj().T
    U = np.zeros_like(H)
    for k in range(d+1):
        s = slice(m*k,m*(k+1))
        M = rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
        U[s,s] = np.linalg.qr(M)[0]
    A = U@H@U.conj().T
    a,b = U[:,0],U[:,-m]
    E,V = np.linalg.eigh(A)
    weights = V.conj().T@a
    assert max(E)-min(E)>d
    for f in (0.,.115,.25,.31,.5,.61,.75,.9,.99,1.,1.31):
        psi = V@(np.exp(-1j*f*pi*E)*weights)
        r = sin(pi*f/2)**2
        prob = (abs(psi)**2).reshape(d+1,m).sum(axis=1)
        ref = np.array([comb(d,k)*r**k*(1-r)**(d-k) for k in range(d+1)])
        assert max(abs(ref-prob))<1e-10
        if f==1:
            assert max(abs(psi-b))<1e-10
    # Off optimum. Finite-error certificate using measured spectral weight.
    for g in (.55,.83,.96,.995):
        x = g*E
        keep = abs(weights)>1e-9
        y = np.clip(x[keep],0,d)
        assert max(abs(y-x[keep]))<1e-9
        Avalues = np.array([prod((k-r)/k for k in range(1,d)) for r in y])
        B = abs(weights[keep])**2 @ (Avalues*np.sin(pi*y))
        out = V@(np.exp(-1j*pi*x)*weights)
        Fout = np.linalg.norm(out[-m:])**2
        assert abs(Fout-sin(g*pi/2)**(2*d))<1e-10
        assert B>0 and Fout+B*B<=1+1e-10


if __name__=='__main__':
    for i in range(1,65):
        moments(i)
        if 2<=i<=32:
            recover(i)
        if i<=16:
            geometry(i)
    print('Exact moments d=1..64 and inverse recurrence N=2..32 agree.')
    print('Complex layered tests d=1..16 at 11 times, plus 64 early-read bounds.')
    print('d   P(half)     P(0.9 T)  P(0.99 T)   rms energy/width')
    for d in (1,2,4,6,8,12,20,32,48,64):
        print(f'{d:2}  {2**(-d):.3e}   {sin(.45*pi)**(2*d):.6f}   '
              f'{sin(.495*pi)**(2*d):.6f}   {1/(2*d**.5):.6f}')
    print('PASS')
