"""R48. Exact finite sums evaluated in floating point."""
from math import ceil, log, log1p
import numpy as np
from pair import steps, binomial


def any_minus(n,m,d):
    phase=np.r_[0.,np.cumsum(d)]
    # Project m factors on their common plus state at fixed spectator weight.
    u=np.exp(-1j*phase)
    rows=np.lib.stride_tricks.sliding_window_view(u,m+1)
    overlap=binomial(n-m)@(abs(rows@binomial(m))**2)
    return 1-overlap


def run():
    count=0
    print('N     m    any minus      runs for equal-prior error <= 1/4')
    for n in [2,3,4,8,16,32,64,128,256]:
        for lam in [0,.5,.9,1]:
            for zf in [0,.5,.875]:
                L=(1-lam)*(1-zf**3)
                d=steps(n,lam,lo=zf)-4*log(2/(1+zf))
                p=binomial(n-1)@(np.sin(d/2)**2)
                joint=binomial(n-2)@(abs(1-2*np.exp(-1j*d[:-1])+np.exp(-1j*(d[:-1]+d[1:])))**2)/16
                assert L**2/(3240*n)<=p<=L**2/(64*n)+1e-25
                assert joint<=3*L**2/(64*n*n)+1e-25
                assert abs(any_minus(n,1,d)-p)<1e-13
                assert abs(any_minus(n,2,d)-(2*p-joint))<1e-13
                for m in sorted(set([1,2,n//2,n])):
                    prob=any_minus(n,m,d)
                    count+=1
                    if not L:
                        assert abs(prob)<1e-13
                        continue
                    t=m*L*L/n
                    assert t/656100<=prob<=t/64
                    runs=ceil(-log(2)/log1p(-prob))
                    assert 16/t<=runs<=ceil(656100*log(2)/t)
                    if n in (2,16,64,256) and lam==0 and zf==.5:
                        print(f"{n:3d} {m:5d}   {prob:.10f}   {runs:7d}")
    print(count,'checks. Table for lambda = 0, z_f = 1/2. No dark counts.')


if __name__=='__main__':
    run()
