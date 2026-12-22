"""Rational error and energy bounds, real-space propagation and mode variances."""
from fractions import Fraction as Q
from math import pi,factorial,sqrt,erfc
from functools import lru_cache
import numpy as np
def check():
    assert Q(22,7)+Q(3,4)<Q(79,20)
    x=Q(586,100)
    r=Q(140,219)
    assert r*r<Q(41,100)
    mu=32*(1-r)
    V=1+Q(705,1000)*((Q(17,2)+Q(137,60))/Q(314,100)+Q(5,8))
    assert mu>Q(1154,100) and V<Q(3862,1000)
    assert Q(1154,100)**2>Q(3862,1000)*x*x
    exp_lower=sum((x*x/2)**j/factorial(j) for j in range(51))
    err=2/(x*Q(5,2)*exp_lower)
    assert err<Q(5,10**9)
    assert Q(141,100)*Q(15,2)/16<Q(661,1000)
    print('late mean >=',mu,'V below',V,'joint error < %.6g'%float(err))
    print('excess launch 3072. Terminal field cost per region < .661.')
G=32
delta=.25
w=.2
def prim(z):
    # Odd primitive of g extended with period 2*pi.
    j=np.floor((z+pi)/(2*pi))
    x=np.clip(z-2*pi*j,-delta,delta)
    return G*(2*j+x/delta+np.sin(pi*x/delta)/pi)
@lru_cache(None)
def window(j,m):
    a=pi-(w if j==1 else .5)
    z=(np.arange(m)+.5)/m
    return a+w*z,(1-np.cos(2*pi*z))/m
@lru_cache(None)
def noise(j,N=8192):
    n=np.arange(1,N+1,dtype=float)
    mid=pi-(.1 if j==1 else .4)
    b=n*w/(2*pi)
    # Centered Hann window transform times cos of the center.
    c=np.sqrt(2/pi)*np.cos(n*mid)*(np.sinc(b)+.5*np.sinc(b+1)+.5*np.sinc(b-1))
    assert abs(1/pi+c@c-7.5)<1e-8
    return float((c*c/(2*n)).sum())
def read(j,u,m=1024):
    x,f=window(j,m)
    v=float((prim(x+u)-prim(x-u))@f/2)
    r=7/(7+u)
    mu=(1-r)*v/2
    if u<=pi-.75:mu=0.
    var=1+(.5+r*r/2)*((1+u*u)/(2*pi)+noise(j))
    return mu,var,.5*erfc(mu/sqrt(2*var))
if __name__=='__main__':
    check()
    print('u, region, signed magnitude, variance, estimated sign error')
    for u in (2.35,2.5,2.75,3.,pi,3.25,3.5,3.95,4.):
        for j in (1,2):
            mu,v,e=read(j,u)
            assert abs(mu-read(j,u,4096)[0])<2e-9
            if u>=3.95:assert abs(mu-32*u/(7+u))<1e-12 and e<2.5e-9
            if u==pi:assert abs(mu-16*u/(7+u))<1e-12
            print('%.5f %i %.7f %.7f %.7g'%(u,j,mu,v,e))
