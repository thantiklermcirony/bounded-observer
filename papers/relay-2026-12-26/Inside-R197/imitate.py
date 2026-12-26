"""Unequal limiting speeds, a positive completion and exact finite calibration.
Integrals are illustrations by quadrature. The existence proof is in Imitation.md.
"""
import numpy as np
from math import pi,hypot,exp,sqrt
from numpy.polynomial import Polynomial,Chebyshev

A=4.
def block(p,n=144):
    z,w=np.polynomial.legendre.leggauss(n)
    # r in (0,6), u in (-1,1), k has uniform azimuthal measure
    r=3*(1+z[:,None])
    u=z[None,:]
    E=hypot(1,2*p)
    R=np.sqrt(1+A*(p*p+r*r-2*p*r*u))
    K=R+r
    numer=6*pi*w[:,None]*w[None,:]*r**3*np.exp(-2*r*r)*A*A*(1-u*u)/(E*R)
    S0=(numer/K).sum()
    if p<.28:
        # rationalization avoids subtracting nearly equal energies
        D=r*(1+A*(r-2*p*u)/(R+E))
        assert D.min()>0
        diff=(numer*E/(D*K)).sum()
        assert abs(diff+S0-(numer/D).sum())<1e-11
        return E,K,numer,S0,D,diff
    return E,K,numer,S0,None,None

def root(p,coef,n=144):
    E,K,N,S0,D,diff=block(p,n)
    extra=exp(-p*p)*coef(p*p)**2
    h=p*p
    bare=E+h*(S0+extra)
    assert bare-h*(N/K).sum()>=E-1e-12
    if D is None:return None
    short=h*(diff-extra)
    # Positive shortfall means the new eigenvalue lies below the edge.
    def residual(x):return short-x-h*x*(N/(D*(D+x))).sum()
    if abs(short)<2.e-12:return 0.
    assert short>0 and residual(0)>0 and residual(short)<=0
    lo,hi=0.,short
    for _ in range(50):
        x=(lo+hi)/2
        if residual(x)>0:lo=x
        else:hi=x
    assert 0<=x<=short and abs(residual(x))<1.e-12
    return x

settings=np.array([.04,.10,.16,.20])
def F(p,n=144):
    *_,val=block(p,n)
    return sqrt(exp(p*p)*val)
coef=Polynomial.fit(settings**2,[F(p) for p in settings],3).convert()
for p in settings:
    assert abs(root(p,coef))<1e-11
    assert abs(root(p,coef,170))<1.e-11
for p in (.03,.20,.27,.28,.4,.9,1.2,3.,8.):
    E,K,N,S0,D,diff=block(p)
    bare=E+p*p*(S0+exp(-p*p)*coef(p*p)**2)
    assert bare-p*p*(N/K).sum()>=E-1e-9
print("A degree-three polynomial inside a nonnegative bare term matches four subcritical settings.")
print("Nine positivity checks on both sides of the proposed speed-one contact.")

# Approximate from below by a polynomial with a small downward correction.
# Here check a finite mesh independently of the theorem for arbitrary precision.
grid=np.linspace(.001,.21,71)
vals=np.array([F(p) for p in grid])
for degree in (2,4,8):
    fit=Chebyshev.fit(grid**2,vals,degree)
    shift=max(fit(grid**2)-vals)+1.e-8
    approx=fit-shift
    assert min(approx(grid**2))>0 and max(approx(grid**2)-vals)<0
    err=max(root(p,approx) for p in grid)
    print("Degree %d. Largest sampled line error %.3e."%(degree,err))
assert err<1e-7
# A smooth patch changes the law before the first contact.
def chi(x):
    if x<=.20:return 1.
    if x>=.25:return 0.
    t=(x-.20)/.05
    a,b=exp(-1/t),exp(-1/(1-t))
    return b/(a+b)
for p in np.linspace(0,.26,27):
    E,K,N,S0,D,diff=block(p)
    e=E+p*p*(S0+chi(p)*diff)
    assert e>=p*p*S0
    if p<=.20:assert abs(e-E-p*p*(N/D).sum())<1.e-11
print("Smooth patch gives exact low interval, with the continuation hypothesis removed.")
