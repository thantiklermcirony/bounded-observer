"""Finite checks of the minimax law and its bandwidth limit."""
from fractions import Fraction as Q
from math import sqrt,sin,cos,pi,cosh,sinh,tanh,atanh,asin
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError('Assertions required')
def close(a,b):
    np.testing.assert_allclose(a,b,atol=4e-10,rtol=4e-10)

def ring(n,r):
    P=[Q(0)]*(n+1)
    for s in product([0,1],repeat=n):
        P[sum(s)]+=r**sum(a!=b for a,b in zip(s,s[1:]+s[:1]))
    assert sum(P)==(1+r)**n+(1-r)**n
    return [p/sum(P) for p in P]

def weights(n,r):
    # Trace by Cayley-Hamilton.
    A,B=[Q(2)],[Q(1),Q(1)]
    for _ in range(2,n+1):
        C=[Q(0)]*(len(B)+1)
        for j,p in enumerate(B):
            C[j]+=p
            C[j+1]+=p
        for j,p in enumerate(A):
            C[j+1]-=p*(1-r*r)
        A,B=B,C
    return [p/sum(B) for p in B]

def events():
    for n in range(1,13):
        for r in [Q(1,5),Q(1,2),Q(5,6)]:
            p=weights(n,r)
            assert p==ring(n,r) and min(p)>0
            u=Q(0)
            for _ in range(n):
                u=(u+r)/(1+u*r)
            assert u==((1+r)**n-(1-r)**n)/((1+r)**n+(1-r)**n)
            c=sqrt(1-float(r)**2)
            t=2*np.arccos(c*np.cos(np.arange(n+1)*pi/n))
            f=np.exp(1j*np.outer(t,np.arange(n+1)-n/2))@np.array(p,float)
            close(f,(-1.)**np.arange(n+1)*sqrt(1-float(u*u)))
            h=2*asin(float(r))
            ts=np.linspace(h,2*pi-h,1201)
            signal=np.exp(1j*np.outer(ts,np.arange(n+1)-n/2))@np.array(p,float)
            close(1-max(abs(signal))**2,float(u*u))
            if r==Q(1,2) and n in (1,2,4,8):
                print('gaps %2d, amplitude %s, worst availability %.12f'%(n,u,float(u*u)))
    print('36 transfer expansions matched direct enumeration, contact times and time scans.')

def continuum(b,t):
    return np.cos(b*np.sqrt(t*t-1))/cosh(b)
def limiting():
    rng=np.random.default_rng(8113)
    for b in (.5,1.,2.,3.,4.):
        t=np.linspace(1,8,81)
        f=continuum(b,t)
        for n in [64,256,1024]:
            arg=np.cos(b*t/n)/cos(b/n)
            g=np.cos(n*np.arccos(np.clip(arg,-1,1)))/cosh(n*atanh(sin(b/n)))
            if n==1024: assert np.max(abs(f-g))<2e-5
        K=1024
        indices=np.arange(K+1)
        times=np.sqrt(1+(pi*indices/b)**2)
        W=2*b*sinh(b)/(b*b+pi*pi*indices**2)
        W[0]/=2
        close(W@((-1.)**indices*continuum(b,times)),W.sum()/cosh(b))
        tail=cosh(b)-W.sum()
        assert 0<tail<2*b*sinh(b)/(pi*pi*K)
        F=np.cos(np.outer(times,np.r_[b,rng.uniform(0,b,59)]))
        assert max(abs((W*(-1.)**indices)@F-1))<=tail+1.e-12
    b=2.
    K=20
    W=sinh(b)/b+sum(2*b*sinh(b)/(b*b+pi*pi*i*i) for i in range(1,K+1))
    lb=(1-cosh(b)+W)/W
    print('300 bounded frequencies passed finite-tail interpolation. Five ladder limits checked.')
    print('Half-width times wait = 2. Infinite-window optimum %.12f.'%tanh(b)**2)
    print('21 fixed read times up to %.9f waits force availability <= %.12f at some read.'%(
        sqrt(1+(pi*K/b)**2),1-lb**2))

if __name__=='__main__':
    events()
    limiting()
