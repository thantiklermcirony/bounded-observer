"""Critical gain, mode counting, and time asymptotics. Dimensionless examples."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.integrate import quad
from scipy.special import ellipe
from math import pi, cosh, cos

def modes(T,n):
    # Window truncated. Coordinates are x=X/T, w=3Y/T.
    x=(-.5+2*(np.arange(n)+.5)/n)[:,None]
    w=x.T
    X=T*x
    Y=T*w/3
    r=T*(x+w-1)/4
    L=lambda x: np.logaddexp(x,-x)-np.log(2.)
    logD=L(X+Y-r)-L(X)-L(Y)-L(r)
    arg=-np.expm1(-2*L(r)-logD)
    K=np.exp(.5*logD)*ellipe(np.clip(arg,0,1))/(4*pi)
    K*= (w>=3*x-3)&(w<=3*x+1)
    return np.linalg.svd(K*2/n,compute_uv=False)**2*T**2

def counts(a):
    # u=2 arctan(t / scale), followed by evenness
    scale=1+2*a[0]
    def psi(t):
        s=(t/scale)**2
        f=np.log1p(4*a*(1+a)*s/(1+s)).sum()
        return np.exp(-f)/(1+s)
    q=2/pi/scale*quad(psi,0,np.inf,epsabs=1.e-11)[0]
    best=np.exp(-np.log1p(2*a).sum())
    return 2*a.sum(),q,best

def constant():
    return 8*pi*quad(lambda x:x/(cosh(x)+cos(x)),0,60,epsabs=1.e-13)[0]

if __name__=='__main__':
    C=constant()
    j=2*np.arange(2000)+1.
    c=1/(pi**4*j**2)
    check=quad(lambda t:np.exp(-np.log1p((t*c)**2).sum()),0,np.inf)[0]/pi
    assert abs(C-check)<1.e-6
    print('C %.7f  product integral %.7f  C/(4pi^2) %.7f'%(C,check,C/(4*pi**2)))
    a=np.array([.5,.25])
    p=np.arange(80)
    single=[(m/(1+m))**p/(1+m) for m in a]
    mass=np.convolve(*single)
    _,q,best=counts(a)
    assert abs(mass@mass-q)<1.e-13
    assert abs(np.prod([v@v for v in single])-best)<1.e-13
    _,q1,best1=counts(a[:1])
    assert abs(q1-best1)<1.e-13 and best<q
    print('independent example  %.7f   %.7f'%(q,best))
    print('T    grid    pairs/T^2   first share   T^2 tie    pairs*tie    all-tie')
    for t in [24,48,96,192,384]:
        for n in (384,768):
            a=modes(t,n)
            m,q,best=counts(a)
            print('%3d  %4d     %.6f     %.6f     %8.4f    %.6f     %.3e'%
                  (t,n,m/t**2,2*a[0]/m,t*t*q,m*q,best))
            assert 0<best<q<1 and q<=1/(1+2*a[0])+1.e-10
    assert abs(m/t**2-1/(4*pi**2))<.001
    assert abs(q*t*t-C)<2
    print('Asymptotic targets %.6f     %.6f     %8.4f    %.6f'%(1/(4*pi**2),8/pi**2,C,C/(4*pi**2)))
