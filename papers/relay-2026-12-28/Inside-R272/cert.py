"""Simultaneous 95 percent rank certificate per scan. Constants fixed by the analysis in Certificate.md."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
from math import log,sqrt,pi
from fit import design,links
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

def certificate(phat,zhat,M,alpha=.05,gap=.2,weight=.02):
    L=phat.shape[1]+1
    assert phat.shape==zhat.shape==(2,L-1)
    error=sqrt(log(16*(L-1)/alpha)/(2*M))
    zlo=zhat-error
    if zlo.min()<=0:return 0,None,float('inf'),0.
    c=(phat-.5)/zhat
    rad=error*(1+abs(c))/zlo
    q=np.sum((1+(abs(c)+rad)**2)/(4*zlo**2))
    linear=sqrt(q*log(8*L/alpha)/M)
    remainder=np.sum(error*rad/zlo)/2
    bound=linear+remainder
    w=np.linalg.svd(sliding_window_view(np.r_[1.,c.mean(axis=0)],L//2),compute_uv=False)
    low=int(sum(w>bound))
    m=(L//2+1)//2
    floor=weight*(m-pi**4/(3*m*gap**2))
    high=None
    if floor>bound:
        high=int(sum(w>=floor-bound))
    return low,high,bound,floor

def sample(C,B,M,rng):
    p=.5+C/(1+B)
    z=1/(1+B)
    return rng.binomial(M,p)/M,rng.binomial(M,z)/M

def main():
    H=np.diag(-1/links,1)+np.diag(-1/links,-1)
    e,u=np.linalg.eigh(H)
    gap=min(1.62*min(np.diff(e)),2*pi-1.62*(max(e)-min(e)))
    assert gap>.2 and min(u[0]**2)>.02
    print('Simulation truth only. Min angular separation and weight',f'{gap:.6f}',f'{min(u[0]**2):.6f}')
    print('Every alternative for the upper bound must have gap >= .20 and weight >= .02.')
    print('L M  first lower  upper  perturbation  singular floor  of 100 lower=18, both=18, failures')
    for L in [80,120,240]:
        C,B,f=design(1.62,L,.61)
        truth=np.r_[1.,C.mean(axis=0)]
        for M in [1000,10000,100000,1000000]:
            rng=np.random.default_rng(26158+M+L)
            lo=exact=failures=0
            for j in range(100):
                p,z=sample(C,B,M,rng)
                a,b,h,w=certificate(p,z,M)
                if j==0:row=(a,b,f'{h:.6f}',f'{w:.6f}')
                lo+=a==18
                exact+=a==18==b
                failures+=a>18 or (b is not None and b<18)
                if j<3:
                    drift=np.r_[1.,((p-.5)/z).mean(axis=0)]-truth
                    obs=np.linalg.norm(sliding_window_view(drift,L//2),ord=2)
                    cap=max(abs(np.fft.fft(drift)))
                    assert obs<=cap+1e-10
            print(L,M,*row,lo,exact,failures)

    # Different path sizes without assuming spectral separation for the lower bound.
    rng=np.random.default_rng(980272)
    for L in [80,240]:
        returned=[]
        for _ in range(200):
            l=rng.uniform(1,1.3,size=rng.integers(7,20))
            C,B,f=design(1.48,L,rng.uniform(.3,1.3),l)
            p,z=sample(C,B,100000,rng)
            a,_,_,_=certificate(p,z,100000)
            returned.append(len(l)+1-a)
        print('Random paths L',L,'of 200 lower exact, overclaim',returned.count(0),sum(x<0 for x in returned))
if __name__=='__main__':main()
