"""Minimax zero-click cost. Values are mathematical design budgets, not measurements."""
from math import asin,cos,sin,pi,log,log1p,sqrt,ceil,expm1
import numpy as np
def eps(n):return -expm1(log(.01)/n)
def old(e):
    r=e**.25
    return (2/pi)*(asin(r)+r*sqrt(1-r*r))
def budget(t,f):
    a,b=0.,1.
    for _ in range(110):
        e=(a+b)/2
        if f(e)>t:b=e
        else:a=e
    n=ceil(log(.01)/log1p(-a))
    assert f(eps(n))<=t<f(eps(n-1))
    return n
def main():
    print('one-sided error .01 | all attempts retained | fresh settings | ideal fixed walk')
    print('trials   direct bound     best old bound   half angle excluded (deg)')
    for n in [10,53,100,459,1000,10000,1000000]:
        e=eps(n)
        print('%7d    %.10f     %.10f       %.8f'%(n,e,old(e),180/pi*asin(e**.25)))
    print('goal    direct      old      ratio')
    for t in [.25,.1,.084,.05,.02,.01,.005]:
        a,b=budget(t,lambda x:x),budget(t,old)
        print('%.3f   %5d   %13d   %.3f'%(t,a,b,b/a))
    # Independent midpoint quadrature, densities are relative to uniform angle.
    y=(np.arange(1<<18)+.5)*2*pi/(1<<18)
    w=np.sin(y)**2
    for n in [53,459,10000,10**6]:
        e=eps(n);a=sqrt(e);q=np.minimum(1,a/w)
        density=np.where(w>a,1/w,0.)
        density/=density.mean()
        assert abs(q.mean()-old(e))<2e-9
        assert abs(((w*q)**2*density).mean()-e)<2e-14
    print('Continuous saddle-point quadrature matched 4 budgets')
    # Finite angle bound and matched policy. No interpolation.
    rng=np.random.default_rng(581)
    for n in [10,53,459,10**4]:
        e=eps(n); a=sqrt(e)
        y=rng.uniform(-pi,pi,128);w=np.sin(y)**2
        nu=rng.dirichlet(np.ones(len(w)));mask=w>a
        mu=nu*mask/w;mu/=sum(mu)
        profile=np.minimum(1,a/w)
        assert abs(mu@(w*profile)**2-e)<1e-14
        for _ in range(256):
            q=rng.random(len(w))
            q*=min(1,sqrt(e/(mu@(w*q)**2)))
            assert nu@q <= nu@profile+1e-12
    print('1024 finite-design comparisons passed')
    # An explicit Laurent SU(2) check via a simple spectral factor.
    # q_0=sin²(2y), a=cos(4y), b=sin(4y).
    for y in np.arange(256)*2*pi/256:
        a,b=cos(4*y),sin(4*y);D=np.array([[a,-b],[b,a]])
        assert np.linalg.norm(D.T@D-np.eye(2))<1e-13
        q=.5-.25*np.trace(D)
        assert abs(q-sin(2*y)**2)<1e-14
    print('256 explicit Laurent walk trials passed')
if __name__=='__main__':main()
