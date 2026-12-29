"""R398. Rational check of the window bound, plus independent finite quadrature tests."""
import os
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[k]="1"
from fractions import Fraction as F
from math import comb,pi,sinh,exp,acosh,sqrt
from functools import reduce
import numpy as np
from scipy.fft import dct


def finite():
    n=4096
    m=512
    p=73
    c=F(41,40)
    s=F(9,40)
    lam=F(6*m,5)
    eps=F(1,10**6)
    assert 2*p>=lam*s*c*c
    # exp(-lam*s) <= (1+lam*s/k+(lam*s/k)^2/2)^(-k), k=4096
    k=4096
    top=(1+lam*s/k+(lam*s/k)**2/2)**(-k)
    B=F(4**p,comb(2*p,p))
    J=B*F(5,4)**(m-1)*(c**(2*p)*top+2*s**(2*p))
    r=2*n-m-2*p+1
    assert r>0
    # Taylor remainder <= (e*z/r)^r <= (.9)^r for z <= 4 lambda.
    assert 11*lam/r<F(9,10)
    single=J+2*F(9,10)**r
    # Uniform part costs sqrt(eps); sqrt(2m) = 32.
    miss=(F(1,1000)+32*1000*single)**2
    print("Finite 4096-level chain, 512 transitions. WT budget =",float(2*lam))
    print("Rational upper bound for miss, rounded %.10g"%float(miss))
    assert miss<F(1,100000)
    return n,m,p,float(lam),float(eps)


def example(n,m,p,z,eps):
    theta=(np.arange(n)+.5)*pi/n
    points=np.cos(theta)
    w=np.sin(theta)**(2*p)
    w/=sum(w)
    weights=(1-eps)*w+eps/n
    # Cosine coefficients for gram and sampled right hand sides.
    a=dct(weights,type=2)*.5
    j=np.arange(m)
    assert 2*m<n
    G=(a[abs(j[:,None]-j[None,:])]+a[j[:,None]+j[None,:]])/2
    scale=np.full(m,sqrt(2));scale[0]=1
    G*=scale[:,None]*scale[None,:]
    assert min(np.linalg.eigvalsh(G))>eps*(1-1.e-6)
    moments=[]
    for t in np.linspace(1.,4.,31):
        moments.append(dct(weights*np.exp(-1j*z*t*points),type=2)[:m]*.5*scale)
    B=np.array(moments).T
    miss=(B.conj()*np.linalg.solve(G,B)).sum(axis=0).real
    assert min(miss)>-1.e-8 and max(miss)<1+1.e-8
    return min(miss),max(miss)


def direct():
    # Construct one smaller tridiagonal chain as a cross check.
    n,m,p,z,eps=160,16,5,20.,.01
    theta=(np.arange(n)+.5)*pi/n
    x=np.cos(theta)
    w=np.sin(theta)**(2*p)
    w=(1-eps)*w/sum(w)+eps/n
    a=np.cos(np.outer(theta,np.arange(n)))
    Q,_=np.linalg.qr(np.sqrt(w)[:,None]*a)
    h=Q.T@(x[:,None]*Q)
    assert np.max(abs(np.triu(h,2)))<1.e-10
    eig,V=np.linalg.eigh(h)
    miss=[]
    for t in np.linspace(1.,4.,31):
        miss.append(np.linalg.norm((V[:m]*np.exp(-1j*t*z*eig))@V[0])**2)
    np.testing.assert_allclose([min(miss),max(miss)],example(n,m,p,z,eps),atol=2.e-10)
    print("160-level direct tridiagonal replay agrees with projection at extrema.")


if __name__=="__main__":
    params=finite()
    a,b=example(*params)
    print("31 sampled times: largest miss %.10g"%b)
    assert b<1.e-5
    direct()
    print("m=512, first-arrival upper bound below threshold")
    for v in [.65,.75,.85,.9,.95]:
        u=acosh(1/v)
        prob=min(1.,(2*exp(-512*(u-v*sinh(u)))/(1-exp(-u)))**2)
        print("%.2f %.8g"%(v,prob))
