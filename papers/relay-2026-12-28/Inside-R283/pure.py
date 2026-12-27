"""Upper and lower enclosures of the least distance of two pure batteries.
Floating-point optimization proposes the vector. Only integer and rational
arithmetic enters the certificate. All energies count, including the tails.
"""
from fractions import Fraction as F
from math import isqrt,sqrt,cos,exp
from functools import lru_cache
import numpy as np
from scipy.optimize import least_squares
from walk import best,band,numeric

def approx(m,n):
    if m==1:return np.ones(1)
    K=numeric(m+2*n,n)[n:-n]
    def laws(y):
        q=np.exp(np.r_[y,0.])
        return q,K@q
    def eq(y):
        q,p=laws(y)
        t=np.sqrt(p/q)
        f=t+K.T@(1/t)
        return f[:-1]-f[-1]
    def jac(y):
        q,p=laws(y)
        t=np.sqrt(p/q)
        d=np.diag(t)-K.T/t
        J=-.5*d@(np.eye(m)-K*q/p[:,None])
        return (J[:-1]-J[-1])[:,:-1]
    i=np.arange(1,m+1,dtype=float)
    v=4*np.log(i*(m+1-i)/m)
    ans=least_squares(eq,v[:-1],jac=jac,gtol=1.e-14,ftol=1.e-14,xtol=1.e-14)
    y=ans.x.astype(float)
    for _ in range(3):
        y-=np.linalg.solve(np.array(jac(y),float),np.array(eq(y),float))
    assert np.max(abs(eq(y)))<2.e-12
    q,_=laws(y)
    return q/sum(q)

def below(a):
    D=10**26
    return F(isqrt(a.numerator*D*D//a.denominator),D)

@lru_cache(None)
def certify(L,n):
    m=L-2*n
    x=approx(m,n)
    r=[round(float(t)*10**25) for t in x]
    assert min(r)>0
    q=[F(a,sum(r)) for a in r]
    v=range(m)
    K=[[F(band(n,i-j),4**n) for j in v] for i in v]
    p=[sum(a*b for a,b in zip(row,q)) for row in K]
    lower=sum(below(a*b) for a,b in zip(p,q))
    t=[below(a/b) for a,b in zip(p,q)]
    assert min(t)>0
    upper=max((t[j]+sum(K[i][j]/t[i] for i in v))/2 for j in v)
    assert 0<lower<=upper<1 and upper-lower<F(1,10**13)
    lo=below(1-upper**2)
    hi=below(1-lower**2)+F(1,10**22)
    assert hi-lo<F(1,10**12)
    return lo,hi,q

if __name__=='__main__':
    print('levels outputs minimum TV    pure distance [outward rounded]')
    count=0
    for L in [3,5,8,9,11,15,21,31,41]:
        for n in range(1,(L+1)//2):
            lo,hi,q=certify(L,n)
            tv,*_=best(L,n)
            m=L-2*n
            assert float(tv)+1e-12>=.5*cos(.5)*(1-exp(-n/(4*m*m)))
            assert lo+F(1,10**12)>=tv
            count+=1
            if n in (1,3,(L-1)//2) or (L,n)==(21,5):
                d=10**10
                a=int(d*lo)
                b=int(d*hi)+1
                print(L,n,f'{float(tv):.9f}',f'[{a/d:.10f}, {b/d:.10f}]')
    print(count,'pairs certified to absolute width below 1e-12 before printing.')
