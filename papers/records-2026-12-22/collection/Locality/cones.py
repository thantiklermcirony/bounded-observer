"""Sensitivity to inaccessible input blocks on a path."""
from math import tanh
from scipy.stats import binom

def bounds(n,A,d,eps):
    best,where=0,None
    tv,bt=0,None
    capacity=0
    # even n and b keep the unmodified inputs balanced.
    for b in range(2,n-d,2):
        nc=n-b-d
        c=nc/n
        signal=tanh(A*b/n)
        # Without loss, a half vote on a tie.
        majority=binom.sf(nc//2,nc,(1+signal)/2)
        if nc%2==0:majority+=.5*binom.pmf(nc//2,nc,(1+signal)/2)
        if majority-.5>tv:tv,bt=majority-.5,b
        v=max(0,signal-eps)
        capacity=max(capacity,signal-(1-c))
        gap=c*v*v/(1-c)
        if gap>best:best,where=gap,b
    return best,where,tv,bt,capacity

if __name__=='__main__':
    print('N=450, A=1.05, mean tolerance .01')
    print('depth, discrepancy floor, input size, full law TV floor, input size, capacity mean error floor')
    for d in [0,1,10,20,50,100,200,225,300,350,400,425,440,447]:
        g,b,t,j,m=bounds(450,1.05,d,.01)
        print(d,'%.9f'%g,b,'%.9f'%t,j,'%.9f'%m)
    # Independent distributions achieving equality for the aggregate two-region problem.
    for c in [.01,.2,.7,.95]:
        for scale in [.1,.5,1.]:
            mu=(1-c)*scale
            var=1-(1-c)*scale**2
            assert abs(1-mu*mu-var-c*mu**2/(1-c))<1e-14
    # Fast, fixed-retry implementation, including a fair fallback if the cap is reached.
    from math import exp, ceil, log1p, log
    for tol in (.01,1.e-6,1.e-10):
        success=exp(-1.05)
        r=ceil(log(tol/450)/log1p(-success))
        assert 450*(1-success)**r<=tol<450*(1-success)**(r-1)
        print('TV tolerance, retries, comparisons',tol,r,450*450*r)
