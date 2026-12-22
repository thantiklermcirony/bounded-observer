"""Hyperbolic rod metric and direct construction of coupled Einstein initial data.
a=w=1. b is sqrt(-target sectional curvature), s=g.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from math import factorial
nodes,weights=leggauss(96)
nodes=(nodes+1)/2
weights=weights/2

def chart(z):
    # W(f)/f^3 and S(f)/f. Stable as f tends to zero.
    v=np.asarray(z,dtype=float)
    u=v**2
    t=0*u
    for i in reversed(range(11)):
        t=t*u+float(2**(2*i+1)/factorial(2*i+3))
    safe=np.where(abs(v)<1,1.,v)
    t=np.where(abs(v)<1,t,(np.sinh(2*safe)-2*safe)/(4*safe**3))
    S=np.sinh(v)/np.where(v!=0,v,1)
    S=np.where(v==0,1.,S)
    return S,t

def metric(x,b,s):
    x=np.asarray(x,dtype=float)
    h,c=chart(b*x)
    S=x*h
    D=x*c/h**2
    C=np.cosh(b*x)
    P=s*D
    q=np.sqrt(abs(P))
    for _ in range(14):
        tm=q*(3+q*(3+q))
        q-=((1+q)*tm-P**2)/(3+4*tm)
    tm=q*(3+q*(3+q))
    U=1+q
    assert np.max(abs(U*tm-P**2)/(1+P**2))<1e-13
    delta=tm/(3+4*tm)*(h**3/c-2*C)
    p=np.sqrt(1+tm)*(C+delta)
    pm=tm+(1+tm)*((b*S)**2+delta*(2*C+delta))
    r=S*np.sqrt(U)
    rho=0.5+U**2+0.5/U
    return r,U,p,pm,rho,D

def embedding(x,b,s):
    r,U,p,pm,rho,D=metric(x,b,s)
    R,Y,P,_,E,_=metric(x[...,None]*nodes,b,s)
    M=x*np.sum(weights*(R/r[...,None])**2*E*P/Y,axis=-1)/r
    v=np.sqrt(pm/r**2+M)
    return r,U,p,M,rho,v

def initial(n,b,s,sign):
    x=np.arange(n+1,dtype=float)/n
    dx=1/n
    v=np.zeros_like(x)
    v[0]=sign*np.sqrt(2/3+5*s**2/27+b*b)
    r,U,p,_,_,V=embedding(x[1:],b,s)
    v[1:]=sign*V
    A=0*x
    B=0*x
    A[1:]=-np.log(U)
    B[1:]=np.log(r/x[1:])
    # Derivative of v in f coordinates. Include two extra exterior points.
    _,_,_,_,_,ghost=embedding(np.array([1+dx,1+2*dx]),b,s)
    t=np.r_[v[2:0:-1],v,sign*ghost]
    dv=(8*(t[3:-1]-t[1:-3])-(t[4:]-t[:-4]))*(n/12)
    k=v.copy()
    k[1:]+=r*U*dv[1:]/p
    return np.array([A,B,k,v,np.ones_like(x),0*x])

def check(b,s):
    x=np.linspace(0.05,1.5,201)
    h=0.0004
    def deriv(fun):
        return (fun(x-2*h)-8*fun(x-h)+8*fun(x+h)-fun(x+2*h))/(12*h)
    r,U,p,M,E,v=embedding(x,b,s)
    dr,_,dp,_,_,dv=deriv(lambda z:np.array(embedding(z,b,s)))
    k=v+r*dv*U/p
    ham=(1-p**2-2*r*U*dp)/r**2+v**2+2*k*v-E
    assert np.max(abs(ham))<1e-8 and np.max(abs(dr*U-p))<1e-8
    # Unshifted B=0. Directly integrate flux and prove its source by differentiation.
    def potential(z):return s*z**3*chart(b*z)[1]
    assert np.max(abs(deriv(potential)*U/r**2-s))<2e-8
    # Solve marginal sphere with mu/r=1.
    def compact(f):
        R,_,_,m,_,_=embedding(np.array([f]),b,s)
        return R[0]**2*m[0]-1
    F=brentq(compact,1e-4,2.)
    R,Y,P,m,e,V=embedding(np.array([F]),b,s)
    assert abs(P[0]-V[0]*R[0])<1e-9
    return F,R[0]

if __name__=='__main__':
    for b,s in ((0,0),(0,1),(0,4),(0.25,1),(1,1),(1,2)):
        f,r=check(b,s)
        print("b=%4g s=%d    first marginal f=%.7f  r=%.7f"%(b,s,f,r))
    # Check saturation and extrinsic curvature on the complete end.
    for b in (0.25,1.):
        s=1.
        limit=brentq(lambda U:U**4-U-(s/(2*b))**2,1.,10.)
        density=0.5+limit**2+0.5/limit
        v0=np.sqrt((b*limit)**2+density/3)
        f=np.array([1.,2.,4.,8.,16.,24.])/b
        r,U,p,M,E,v=embedding(f,b,s)
        assert abs(E[-1]-density)<1e-10 and abs(v[-1]-v0)<1e-10
        assert abs(p[-1]/r[-1]-b*limit)<1e-10
        assert abs(M[-1]-density/3)<1e-10
        print("b=%g    limiting density %.7f  |v| %.7f  curvature %.7f"%(b,density,v0,-(b*limit)**2))
    cap=2.2
    Uc=brentq(lambda U:0.5+U**2+0.5/U-cap,1.,3.)
    bmin=1/(2*np.sqrt(Uc**4-Uc))
    for b in (0.,bmin/2,bmin,2*bmin):
        x=np.linspace(.01,50,501)
        rho=metric(x,b,1)[4]
        assert bool(np.max(rho)>cap+1e-10)==bool(b<bmin)
    print("At cap 2.2 and unit source the hyperbolic threshold is b=%.8f."%bmin)
