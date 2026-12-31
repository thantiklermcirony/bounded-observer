"""Rational checks for the coarse bright-count test in the width-128 example."""
from fractions import Fraction as F
from math import comb


def arctan(x, n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))


def bracket():
    # Machin's identity. tan(4 atan(1/5)) = 120/119.
    t = F(5,12)
    u = 2*t/(1-t*t)
    assert (u-F(1,239))/(1+u/239) == 1
    lo = 16*arctan(F(1,5),8)-4*arctan(F(1,239),3)
    hi = 16*arctan(F(1,5),9)-4*arctan(F(1,239),2)
    x,y = lo/64,hi/64
    assert 0<x<y<F(1,10)
    a,b = F(1203818,10**9),F(1203819,10**9)
    assert a < (x-x**3/6+x**5/120-x**7/5040)**2/2
    assert (y-y**3/6+y**5/120)**2/2 < b
    return a,b


def pieces(p,n):
    x,y = p.numerator,p.denominator
    den = y**n
    v = [comb(n,k)*x**k*(y-x)**(n-k) for k in range(5)]
    return sum(v),v[-1],den


def check(n,p,q,r):
    a,b,d = pieces(p,n)
    e,f,g = pieces(q,n)
    null = F((d-a)*r.denominator+b*r.numerator,d*r.denominator)
    miss = F(e*r.denominator-f*r.numerator,g*r.denominator)
    print("n=%d  tie=%.9f  false alarm=%.10f  missed=%.10f"%(
        n,float(r),float(null),float(miss)))
    return null,miss


if __name__=="__main__":
    lo,hi = bracket()
    print("0.001203818 < worst bright probability < 0.001203819")
    assert (1-lo)**3824 < F(1,100) < (1-hi)**3823
    print("3824 independent trials suffice in the ideal one-click test")
    p = F(1,10000)
    # A more separable pair of simple hypotheses for the lower bound.
    a,b,d = pieces(p,10100)
    r = F(100*a-99*d,100*b)
    assert 0<r<1
    x,y = check(10100,p,hi-p,r)
    assert x==F(1,100)<y
    # A less separable pair, and a convenient implementable tie probability.
    x,y = check(10101,p,lo-p,F(3916,10000))
    assert max(x,y)<F(1,100)
    x,y = check(12000,p,lo-p,F(0))
    assert max(x,y)<F(1,100)
    print("integer comparisons passed before rounding")
