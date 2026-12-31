"""Compare the exact schedules with two analytic inequalities and a grid."""
from schedule import solve,target
from math import sqrt,log1p
import itertools
import numpy as np
K=1.25
def envelope(n,r):
    a=(1-r*r)/n
    b=r*r/a
    low=0.;hi=0.
    for k in range(1,n+1):
        u=b+k
        low+=sqrt(a)* (sqrt(1-K/u) if u>=2*K else sqrt(u/5))
        hi+=1/(u+2*K)
    return low,sqrt(a)*(n-K*hi/2)
def error(n,r,s):
    a=(1-r*r)/n
    b=r*r/a
    return (s*s-n*(1-r*r)+K*(1-r*r)*log1p(n/(1+b)))*(1+b)/(1-r*r)
count=0;errs=[]
for n in (1,2,3,5,10,20,40,80,160):
    for r in (0,.01,.2,.5,.85,.99,.5/sqrt(n)):
        lo,hi=envelope(n,r)
        w,total,plan=target(n,r)
        assert lo<=total+1e-10 and total<=hi+1e-10 and w>=r-1e-12
        errs.append(error(n,r,total));count+=1
print(count,'optimized schedules bracketed by uniform spending and deficit bounds.')
print('Largest absolute scaled error in the asymptotic expression on this grid %.7f'%max(map(abs,errs)))
m=0
for n in (1,2,3,4):
    horizon=solve(n)[1]
    xs=np.array(list(itertools.product(np.linspace(0,.4,13),repeat=n)))
    weights=np.cumprod(np.sqrt(1-xs),axis=1)
    pay=(np.sqrt(xs*(1-K*xs))*np.column_stack((np.ones(len(xs)),weights[:,:-1]))).sum(axis=1)
    assert max(pay)<=horizon+1e-12
    for r in (.3,.6,.9,1.):
        assert max(pay[weights[:,-1]>=r])<=target(n,r)[1]+1e-10
    m+=len(xs)
print(m,'grid schedules checked against optimum and four final constraints.')
