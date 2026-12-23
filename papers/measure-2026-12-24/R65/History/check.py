"""Finite-band covariance and overlap checks for the scalar reference field."""
from math import pi
from cmath import exp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre

def coeff(N):
    k,w=roots_legendre(N)
    k=1.5+k/2
    def rhs(v,y):
        q,p,u=y.reshape(3,N)
        s=v-1
        b=v**(4/3)
        z=s**4*(1-s)**6*(s-.407443822537)
        rate=1/np.sqrt(3*v**3*((15+(1-s)**3)/16+s**2/256))
        return rate*np.r_[k*p,-k*b*q,b*z*q*q]
    y=np.r_[np.ones(N),-1j*np.ones(N),np.zeros(N)]
    o=solve_ivp(rhs,[1,2],y,method='DOP853',rtol=1.e-13,atol=1.e-21,max_step=1/64)
    assert o.success
    q,p,u=o.y[:,-1].reshape(3,N)
    assert max(abs((q.conj()*p).imag+1))<5.e-14
    return (w@(k**4*abs(u)**2))/(20*pi**2)

def transfer(b,k):
    def rhs(t,S):
        x=S.reshape(2,2)
        return k*np.r_[x[1],-b(t)*x[0]]
    o=solve_ivp(rhs,[0,1],np.eye(2).ravel(),method='DOP853',rtol=2.e-13,atol=1.e-15)
    assert o.success
    S=o.y[:,-1].reshape(2,2)
    assert abs(np.linalg.det(S)-1)<1.e-10
    return S

print('Initial radial interval [1,2], one scalar, rounded R64 center, first variation.')
c1=coeff(12)
c2=coeff(32)
assert abs(c1/c2-1)<1.e-8 and c2>0
print('D, 12 and 32 nodes %.9e %.9e'%(c1,c2))
print('D / gamma prime %.9e, one e-fold when V a^2 approaches %.9e in the small-drive law.'%(c2/3.077283376393e-7,1/c2))
for k in (.1,.4,1,2,4,8):
    A=transfer(lambda t:1+.25*np.sin(2*pi*t),k)
    B=transfer(lambda t:1+.25*np.sin(4*pi*t),k)
    q,p=A@np.array([1.,-1j])
    r,s=B@np.array([1.,-1j])
    m=-p/q
    assert abs(m-(-A[0]@A[1]+1j)/(A[0]@A[0]))<1.e-11
    wr=q*s-p*r
    log=-np.log1p(abs(wr)**2/4)/4
    det=np.linalg.det((A@A.T+B@B.T)/2)
    assert abs(log+np.log(det)/4)<1.e-11
    assert abs(abs(wr)-abs((q*exp(-1j*k))*s-(p*exp(-1j*k))*r))<1e-12
    def rhs(t,h):
        u=1+.25*np.sin(2*pi*t)
        v=1+.25*np.sin(4*pi*t)
        return k*np.array([h[1],-u*h[0],h[3],-v*h[2],(u-v)*h[0]*h[2]])
    o=solve_ivp(rhs,[0,1],[1,-1j,1,-1j,0],method='DOP853',rtol=1.e-13,atol=1.e-15)
    assert abs(o.y[4,-1]-wr)<1.e-11
print('Six frequencies: Wronskian integral, determinant overlap, slope and waiting invariance passed.')
print('Same maximum change 0.25. Largest covariance norm on sampled k = 0.5,1,1.5,2.')
last=2
for n in (2,4,8,16,32,64):
    d=0
    for k in (.5,1.,1.5,2.):
        S=transfer(lambda t:1+.25*np.sin(2*n*pi*t),k)
        d=max(d,np.linalg.norm(S@S.T-np.eye(2),2)/2)
    assert .01/n<d<.4/n and d<last
    last=d
    print('oscillations %2d   %.7e'%(n,d))
print('Floating point examples. Uniqueness uses exact continuum data.')
