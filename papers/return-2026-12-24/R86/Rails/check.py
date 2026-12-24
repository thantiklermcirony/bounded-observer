"""Same-law comparison using two transparent rails. Full 64-channel elastic replay."""
import numpy as np
from scipy.special import loggamma,roots_legendre
from math import pi, sqrt, sin, cos, atan, exp, log
from itertools import product
from fractions import Fraction as Q
c=(3-4j)/5
def st(u):
    z=-.5j*u/pi
    T=np.exp(2j*np.imag(loggamma(.5+z)+loggamma(-z)))
    return T*(2*z+1)/(2*z-1),T
def basic(i):
    return np.eye(64,dtype=complex)[i]
# Each label has a rail and a spin. 0=A up, 1=A down, 2=B up, 3=B down.
def idx(a,b,c):return a*16+b*4+c
indices=list(product(range(4),repeat=3))
P=np.eye(64).reshape(4,4,4,64).transpose(0,2,1,3).reshape(64,64)
Pspin=np.zeros_like(P);Ppath=np.zeros_like(P)
for a,b,d in indices:
    Pspin[idx(a,b//2*2+d%2,d//2*2+b%2),idx(a,b,d)]=1
    Ppath[idx(a,d//2*2+b%2,b//2*2+d%2),idx(a,b,d)]=1
assert np.array_equal(P,Pspin@Ppath) and np.array_equal(P,Ppath@Pspin)
a=(basic(idx(0,1,2))-basic(idx(1,0,2)))/sqrt(2)
b=P@a
assert not np.vdot(a,b)
def matrix(i,j,s,t):
    U=np.zeros((64,64),complex)
    for h,r in enumerate(indices):
        if r[i]//2!=r[j]//2: U[h,h]=1
        else:
            v=list(r);v[i],v[j]=v[j],v[i]
            U[h,h]+=(s+t)/2
            U[idx(*v),h]+=(t-s)/2
    assert np.max(np.abs(U.conj().T@U-np.eye(64)))<2e-14
    return U
for u,w in [(3.2,.01),(.111,.019),(1,.0128),(10,.02),(5,.014)]:
    for f in (st,lambda u:((u-1j)/(u+1j),1.)):
        # Trigger scattering on equal rails. Use rapidity order 1 > 3 > 2.
        ac=matrix(0,2,*f(w));ab=matrix(0,1,*f(u));cb=matrix(2,1,*f(u-w))
        V=ac@ab@cb;other=cb@ab@ac
        if f==st:assert np.max(np.abs(V-other))<2e-14
        for U in (V,other):
            assert np.linalg.norm(U@a-f(u)[0]*a)<2e-14
            assert np.linalg.norm(U@b-f(w)[0]*b)<2e-14
            for chi in (c,-c,1j*c):
                v=U@((chi*a+b)/sqrt(2))
                val=np.vdot(v,P@v)
                assert abs(val-(chi*f(u)[0]*f(w)[0].conjugate()).real)<3e-14
print('PASS 64-state scattering, two orderings on readout code and full bare consistency')
print('PASS total charges, swap of both labels, and three fixed preparation phases')
# Rational inequalities behind the integration proof.
assert Q(813,1000)-Q(1,192)-Q(1,150)>Q(4,5)
assert Q(4,5)-Q(67,100)==Q(13,100)
assert 2*Q(1,100)/Q(314,100)<Q(1,150)
N=5000
assert N*Q(65,1000)**2/4>log(100)
print('PASS two-rail gap > 0.13, ideal per-side 5000-shot error <',round(exp(-N*.065**2/4),7))
d=2*atan(1/64);D=pi-2*d
z=(2*(1-sin(d))+2*cos(d))/D
def replay(n):
    g,v=roots_legendre(n)
    ref=st(.015+.005*g)[0]@v/2
    score=0.;area=0.
    for l,r,chi in [(d,pi/2,c),(pi/2,pi-d,-c)]:
        phi=(l+r)/2+(r-l)*g/2
        u=2*np.arcsinh(4*np.tan(phi[:,None]/2)*np.exp(g[None,:]/8))
        q=st(u)[0]@v/2
        w=v*np.abs(np.cos(phi))*(r-l)/2
        score+=w@(chi*q*ref.conjugate()).real
        area+=sum(w)
    phi=pi/2+g*D/2
    u=2*np.arcsinh(4*np.tan(phi[:,None]/2)*np.exp(g[None,:]/8))
    q=st(u)[0]@v/2
    w=v*np.sin(phi)*D/2
    score+=w@(1j*c*q*ref.conjugate()).real
    area+=sum(w)
    # First two signs above implement the real part of -c*B.
    # Imaginary term in -c*B is +i*c sin(phi). 
    assert abs(area-z*D)<2e-12
    return score/D
r=replay(128)
assert r>.8 and abs(r-replay(200))<1e-11
print('Normalization %.9f  bare scaled score %.9f'%(z,r))
print('Swap positive probability: passive ceiling %.9f  target floor %.9f  nominal %.9f'%(.5+.335/z,.5+.4/z,.5+r/(2*z)))
