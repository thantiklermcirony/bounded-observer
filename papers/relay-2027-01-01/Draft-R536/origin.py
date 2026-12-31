"""Exact checks of the 3-phase example plus finite linear programmes."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

def circle(x):return [(1+2*x)/3,(1-x)/3,(1-x)/3]
def convolve(a,b):
    return [sum(a[(i-j)%len(a)]*v for j,v in enumerate(b)) for i in range(len(a))]

def lp(a,b):
    A=np.array([np.roll(np.array(b,float),j) for j in range(len(a))]).T
    result=linprog(-np.ones(len(a)),A_ub=A,b_ub=np.array(a,float),method='highs')
    assert result.success
    return -result.fun

def check(r,k):
    a=circle(r)
    t=F(2,3)**k
    b=circle(t)
    p=min(1,(1+2*r)/(1-t),(1-r)/(1-t))
    assert p>0
    residual=circle(max(-F(1,2),min(F(1),r/t)))
    mass=convolve(b,residual)
    fail=[x-p*y for x,y in zip(a,mass)]
    assert min(fail)>=0 and sum(fail)==1-p
    assert abs(lp(a,b)-float(p))<1e-8
    return p
assert check(-F(1,4),2)==F(9,10)
assert check(-F(1,4),3)==F(27,38)
for k in range(1,6):
    print('Records',k,'negative source',check(-F(1,4),k),'positive source',check(F(1,4),k))
for s in range(-10,21):
    for k in (1,2,3,4,5,8,16,32):
        if s not in (-10,20):check(F(s,20),k)
print("232 exact residuals matched independent linear optimization within 1e-8.")
# Arbitrary finite cyclic distributions. Every mixture has smallest atom
# at least min(b), and a uniform residual always attains n*min(a).
rng=np.random.default_rng(28536)
for n in range(3,10):
    for test in range(8):
        a,b=rng.random((2,n));a/=a.sum();b/=b.sum()
        data=[]
        for k in [1,2,4,8,16,32,64,128]:
            value=lp(a,b)
            assert n*min(a)-2e-7<=value<=min(1,min(a)/min(b))+2e-7
            if data: assert value<=data[-1]+2e-7
            data.append(value)
            b=np.array(convolve(b,b));b/=sum(b)
        assert abs(data[-1]-n*min(a))<2e-7
print("56 further finite cyclic pairs. Monotone success and uniform-floor limit checked.")
