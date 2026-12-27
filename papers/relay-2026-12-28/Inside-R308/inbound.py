"""Isolate the inbound band within a fixed isotropic dispersion.
Numerical checks of the conditional phase-space integral, not populations."""
from math import pi, sin, cos, sqrt, exp, expm1, log, log1p
import numpy as np
from numpy.polynomial.legendre import leggauss

A=.5
B=1.
C=.02


def quad(a,b,m):
    x,w=leggauss(m)
    return (a+b)/2+x*(b-a)/2,w*(b-a)/2


def bose(y):
    return y/expm1(y)-log(-expm1(-y))


def truncated(lo,hi):
    # Integral from lo to hi using a regularized log endpoint at zero
    if hi<=lo:
        return 0.
    hi=min(hi,70.)
    if hi<=lo:
        return 0.
    if lo==0:
        x,w=quad(0,hi,128)
        return hi*(1-log(hi))+sum(wi*(bose(t)+log(t)) for t,wi in zip(x,w))
    x,w=quad(lo,hi,64)
    return sum(wi*bose(t) for t,wi in zip(x,w))


def band(M,width):
    x,wx=quad(0,width,12)
    k,wk=quad(A,B,12)
    T=1/(8*pi*M)
    s=0.
    for z,w in zip(x,wx):
        v=sqrt(2*M/(2*M+z))
        for p,t in zip(k,wk):
            freq=2*sin(p/2)
            assert freq < v*p
            # Outgoing wave vector, inward coordinate group velocity.
            assert cos(p/2)<v
            s+=w*t*(2/pi)*(2*M+z)**2*p*T/v*truncated(0,freq/T)
    return s


def main():
    slow=sqrt(2/(2+C))
    print("minimum flow %.9f, maximum phase speed %.9f, maximum group speed %.9f"%
          (slow,2*sin(A/2)/A,cos(A/2)))
    assert slow>2*sin(A/2)/A>cos(A/2)
    I=truncated(0,70)
    assert abs(I-pi*pi/3)<2.e-11
    fixed=(B**2-A**2)/6
    area=(B**2-A**2)*2/21*expm1(3.5*log1p(C/2))
    print("proxy integrals in nats. coefficients fixed %.10f area %.10f"%(fixed,area))
    print("M      one grain / M      0.02 M / M^2   thermal y=1, k=.75 at x=1")
    for M in [100,1000,10000,1000000]:
        a=band(M,1.)/M
        b=band(M,C*M)/M**2
        v=sqrt(2*M/(2*M+1))
        k=.75
        u=(2*sin(k/2)-1/(8*pi*M))/(v*k)
        dr=u*cos(k/2)-v
        print("%7d   %.10f      %.10f      mu %.7f, dr %.7f, relative %.7f"%
              (M,a,b,u,dr,dr+v))
        assert abs(b-area)<2.e-12 and abs(a-fixed)<.09/M
        assert 0<u<1 and -v<dr<0
    # Same rays, different populations. One thermal quantum of stationary
    # frequency T corresponds to a large local frequency for this detector.
    print("entropy per oscillator at y=1 %.9f, vacuum 0"%bose(1.))


if __name__=='__main__':
    main()
