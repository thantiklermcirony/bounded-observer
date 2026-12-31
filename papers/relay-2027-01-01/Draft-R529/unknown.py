"""Unknown stationary reference prior. Tests of simple score expectations.
The reported powers are exact sums up to floating-point error, conditional
on independently repeated ideal fair-source trials. No data were collected.
"""
from math import sqrt,log,floor
from scipy.stats import binom
import numpy as np
s=6-3*sqrt(3)
g=6+3*sqrt(3)-6*sqrt(2)
tests=[(0.,s+g,1/12),(g,s,1/15),(0.,2.,.06)]
assert s+g>2
for c,d,l in tests:
    assert min(1+l*(c-12),1+l*(d-12))>=0

def power(n):
    k=np.arange(n+1)
    caps=[]
    for c,d,l in tests:
        logbase=(n-k)*log(1+l*c)+k*log(1+l*d)
        cost=log(1+l*d)-log(1+l*(d-12))
        cand=np.floor((logbase-log(100))/cost)
        assert np.all(logbase-cost*cand>=log(100)-1e-12)
        assert np.all(logbase-cost*(cand+1)<log(100)+1e-12)
        caps.append(cand)
    def prob(cut):
        return np.dot(binom.pmf(k,n,.5),binom.cdf(cut,k,s/12))
    return prob(np.min(caps[:2],axis=0)),prob(np.min(caps[1:],axis=0))
def direct(n):
    ans=[0.,0.]
    for k in range(n+1):
        pk=binom.pmf(k,n,.5)
        for j in range(k+1):
            p=pk*binom.pmf(j,k,s/12)
            vals=[(1+l*c)**(n-k)*(1+l*d)**(k-j)*(1+l*(d-12))**j for c,d,l in tests]
            for idx in (0,1):
                if min(vals[idx:idx+2])>=100:
                    ans[idx]+=p
    return ans
if __name__=='__main__':
    for n in [25,50,100]:
        assert np.max(np.abs(np.asarray(direct(n))-power(n)))<1e-12
    print('Independent enumeration at n = 25, 50, 100 passed.')
    print('Trial count, power against blindness, power against blindness OR classical, alpha .01')
    for n in (96,120,144,160,180,200,300,400,500,600,700):
        print(f'{n:3d}',*(f'{x:.9f}' for x in power(n)))
