"""Numerical stress tests for the nonuniform-mask appendix to R530."""
from fractions import Fraction as F
from math import sqrt
import numpy as np
rng=np.random.default_rng(53044)
def adj(x):return x.conj().swapaxes(-2,-1)
def rand(*x):return rng.normal(size=x)+1j*rng.normal(size=x)
def test(n,d,t):
    H=np.array([[(-1)**((i&j).bit_count()) for j in range(n)] for i in range(n)],float)
    a=rand(n,d,d)
    rho=a@adj(a)
    rho/=np.trace(rho,axis1=1,axis2=2)[:,None,None]
    R=np.einsum('uv,uij->vij',H,rho)/n
    z=np.trace(np.linalg.inv(R[0])@R@R,axis1=1,axis2=2).real
    mat=rand(n*d,d)
    mat=np.linalg.qr(mat)[0].reshape(n,d,d)
    effects=t*(adj(mat)@mat)+(1-t)*np.eye(d)[None]/n
    p=np.einsum('uij,vji->uv',rho,effects).real
    delta=abs(p-1/n).sum()/(2*n)
    prob=p.mean(0)
    tr=np.trace(effects,axis1=1,axis2=2).real
    e,V=np.linalg.eigh(effects)
    root=(V*np.sqrt(np.maximum(e,0))[:,None,:])@adj(V)
    lam=np.linalg.eigvalsh(root@R@root)
    s=abs(lam).sum(1)
    h=abs(lam.sum(1))
    w=np.sqrt(np.maximum(prob*tr*z/2,0))
    assert max(s-w-h/2)<1.e-8
    assert max(s-np.sqrt(np.maximum(tr*z/(2*n),0))-h/2-np.maximum(prob-1/n,0))<1.e-8
    assert s.sum()<=1/n+2*delta+sqrt((d-max(0,1/n-delta))*(d-1)/(2*n))+1.e-8
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for N in [2,4,8,16]:
        for D in [1,2,3,5]:
            for t in [0.,.001,.05,.5,1.]:
                for _ in range(10):test(N,D,t)
    print('800 matrix checks, including uniform, biased and word-dependent masks.')
    N=65536
    D=256
    for delta in (0.,.001,.01,.05):
        e=(1-1/N-2*delta-sqrt((D-max(0,1/N-delta))*(D-1)/(2*N)))/2
        print(f'Mean TV {delta:.3f}, error floor {e:.9f}')
    for allowance in range(6):
        alpha=3**allowance*(1-F(2,3)*(F(1266,100000)-F(2,1000)))**1200
        print(allowance,round(float(alpha),9))
        if allowance==3:assert alpha<F(1,100)
