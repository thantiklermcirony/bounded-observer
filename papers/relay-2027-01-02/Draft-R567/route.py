"""Finite Fourier records. Direct joint POVM and scalar uniform bound checks."""
import numpy as np
from math import sqrt,pi
if not __debug__:raise RuntimeError("Enable assertions")
def window(M):
    return np.sqrt(2/M)*np.sin(np.arange(M)*pi/M)
for M in (4,8,16,64,256):
    coeff=window(M)
    z=2*pi*np.fft.fftfreq(M)
    for theta in np.linspace(-pi/2,pi/2,129):
        p=abs(np.fft.fft(coeff*np.exp(1j*theta*np.arange(M)),norm='ortho'))**2
        chord=p@abs(np.exp(1j*z)-np.exp(1j*theta))**2
        assert abs(p.sum()-1)<1e-12 and abs(chord-(2-2*np.cos(pi/M)))<1e-12
        assert p@((z-theta)**2)<=(4*pi/M)**2
print('645 Fourier window tests, including both endpoints, passed')

def check(n):
    x=np.array([[0.,1],[1,0]])
    y=np.array([[0,-1j],[1j,0]])
    def slot(p,j): return np.kron(np.eye(2**j),np.kron(p,np.eye(2**(n-j-1))))
    A=sum(slot(x,j) for j in range(n))/sqrt(n)
    B=sum(slot(y,j) for j in range(n))/sqrt(n)
    h=n**(-.25);alpha=pi/(6*sqrt(n))
    M=2**int(np.ceil(np.log2(12*sqrt(n)/h)))
    out=2*pi*np.fft.fftfreq(M)/alpha; d=len(A)
    def read(T):
        vals,V=np.linalg.eigh(T)
        a=np.exp(1j*alpha*np.outer(np.arange(M),vals))*window(M)[:,None]
        fm=np.fft.fft(a,axis=0,norm='ortho')
        return (V[None,:,:]*fm[:,None,:])@V.conj().T
    F=read(A);G=read(B)
    e=f=0.;I=np.eye(d);unit=np.zeros_like(A,dtype=complex)
    for value,K in zip(out,F):
        Z=G@K
        unit+=np.einsum('aji,ajk->ik',Z.conj(),Z)
        e+=np.linalg.norm(Z@(value*I-A))**2/d
        f+=np.linalg.norm(out[:,None,None]*Z-Z@B)**2/d
    assert np.linalg.norm(unit-I)<1.e-10
    c=np.linalg.norm(A@B-B@A)/sqrt(d)
    assert abs(c-2*h*h)<1.e-11
    assert sqrt(e)<=4*pi/(alpha*M)
    assert sqrt(f)<=4*pi/(alpha*M)+alpha*M*c
    print(f'{n:4d} {M:5d} {sqrt(e)/h:10.6f} {sqrt(f)/h:10.6f}')
print('n        M   errorA/h   errorB/h')
for n in range(1,6):check(n)
print('Finite Pauli POVMs, direct rotations. No unknown-door ensemble sampled.')
