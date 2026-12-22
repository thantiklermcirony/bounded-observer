"""Test a common energy-dependent change of length at fixed rest-mass calibration."""
import numpy as np
from scipy.special import digamma,loggamma
from scipy.optimize import brentq
from functools import lru_cache
from analyze import results
from simulate import plan

def solve(N,ell,lam,start=None):
    j=np.arange(1,(N+1)//2)
    assert N%2
    x=np.arcsinh(2*np.pi*j/ell) if start is None else start.copy()
    for _ in range(28):
        s=np.r_[-x[::-1],0.,x]
        diff=x[:,None]-s[None,:]
        t=1j*diff/(2*np.pi)
        f=4*(loggamma(1+t)-loggamma(.5+t)).imag+lam*np.sinh(diff)
        err=ell*np.sinh(x)+f.sum(1)-2*np.pi*j
        if max(abs(err))<2.e-10:
            return x,np.cosh(s).sum()
        d=2/np.pi*(digamma(1+t)-digamma(.5+t)).real+lam*np.cosh(diff)
        A=np.diag(ell*np.cosh(x)+d.sum(1))+d[:,N//2-1::-1]-d[:,N//2+1:]
        x-=np.linalg.solve(A,err)
    raise ValueError('No convergence')
@lru_cache(maxsize=150)
def initial(q,L):
    return solve(q,L,0)[0]
def change(q,L,lam):
    def energy(n):
        return solve(n,L,lam,initial(n,L))[1]
    return (energy(q+1)-energy(q-1))/2
def fitted(q,L,mu):
    if change(q,L,0)<mu:return None
    hi=.0002
    while change(q,L,hi)>mu:
        hi*=2
        assert hi<.2
    return brentq(lambda z:change(q,L,z)-mu,0,hi,xtol=1e-12)
def run():
    primary=list(results())[:12]
    print("M Q inferred_lambda shift_at_Q128_fit measured residual at_same_size")
    xis={m:xi for m,t,f,xi,*_ in plan()}
    for i in range(0,12,3):
        M=primary[i][0]
        ell=M/xis[M]
        lam=fitted(128,ell,primary[i+2][3])
        for row in primary[i:i+3]:
            m,t,q,y=row[:4]
            assert abs(change(q,ell,0)-row[-2])<1.e-6
            pred=change(q,ell,lam)
            effective=fitted(q,ell,y)
            print(m,q,format(effective,'.8g') if effective is not None else 'none',
                  *(format(v,'.6f') for v in [pred,y,pred-y]))
        if i==0:best=lam
    print("M Q observed predicted_from_377_Q128 residual")
    for row in primary[3:]:
        m,t,q,y=row[:4]
        z=change(q,m/xis[m],best)
        print(m,q,*(format(v,'.6f') for v in [y,z,z-y]))
if __name__=='__main__':run()
