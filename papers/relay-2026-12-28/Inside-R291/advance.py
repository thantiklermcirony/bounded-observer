"""Pre-specified one-sided binomial test for the average advance ceiling."""
from fractions import Fraction as F
from math import comb

def tail(n,t,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(t,n+1)),b**n)

if __name__=='__main__':
    for extra in (F(0),F(1,100)):
        p=F(405364,496125)+extra
        lo,hi=0,1001
        while hi-lo>1:
            j=(lo+hi)//2
            if tail(1000,j,p)<=F(1,1000):hi=j
            else:lo=j
        rate=tail(1000,hi,p)
        assert rate<=F(1,1000)<tail(1000,hi-1,p)
        print("extra",extra,"1000 attempts, reject at >=",hi,
              "size %.9f"%float(rate),"power at 90%% %.9f"%float(tail(1000,hi,F(9,10))))
