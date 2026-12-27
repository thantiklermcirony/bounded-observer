"""Validation for a locked pilot direction, with every raw opportunity counted.
Three randomized local sign settings on the middle event. Synthetic data only.
"""
from math import sqrt
from scipy.stats import beta
from fractions import Fraction as F
def bounds(N,lower,middle,plus,alpha=.05):
    assert 0<alpha<1 and 0<=lower<=N-middle and 0<=plus<=middle<=N
    delta=alpha/3
    lo=lambda n,x:0. if x==0 else beta.ppf(delta,x,n-x+1)
    up=lambda n,x:1. if x==n else beta.isf(delta,x+1,n-x)
    r=lo(N,middle)
    p=lo(middle,plus)
    ell=up(N,lower)
    x=min(ell,(1-r)/2)
    k=r*max(0.,(3*p-2)/2)
    cost=sqrt(max(0,x*(1-r-x)))
    return k,cost,k-cost

def main():
    print("Illustrative N, lower, middle, positive signs, lower cost, upper allowance, margin")
    for n,u,m,h in [(100,0,13,13),(1000,0,125,125),(10000,0,1250,1250),
                    (10000,70,1250,1250),(10000,0,1250,1000),
                    (1000000,0,1625,1625),(10000000,0,16250,16250),
                    (100000000,0,162500,144354)]:
        k,q,z=bounds(n,u,m,h)
        print(n,u,m,h,*[f'{x:.9f}' for x in (k,q,z)])
    assert bounds(10000,0,1250,1250)[2]>0
    assert bounds(10000,70,1250,1250)[2]<0
    assert bounds(1000000,0,1625,1625)[2]<0
    assert bounds(10000000,0,16250,16250)[2]>0
    assert bounds(100,100,0,0)[2]==-.5
    assert bounds(100,0,0,0)[2]<0
    for h in range(41):
        r=F(h,40)
        for l in range(41):
            x=min(F(l,40),(1-r)/2)
            assert all(F(i,40)*(1-r-F(i,40))<=x*(1-r-x) for i in range(l+1))
    print("1681 numerator and denominator boundary grids checked exactly.")
if __name__=='__main__':main()
