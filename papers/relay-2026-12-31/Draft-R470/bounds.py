"""Rational arithmetic for operator tolerances and two-visit decision."""
from fractions import Fraction as F
from math import comb
n=3
e=F(1,10000)
g=F(7,100)
q=F(1,2*n-1)
b=e/(g-3*e)
a=2*n*q*b
v=2*e+b*b+a*(2*q+a)
D=(v+(n-1)*e/2)/q**2
assert D<F(25,1000)
assert a+2*n*(a+b)<F(21,1000)
assert q**2*(1-D)>F(197,1000)**2
print("D %.10f error %.10f squared margin %.10f"%(D,a+2*n*(a+b),q**2*(1-D)))
def cdf(n,k,p):
    x,y=p.numerator,p.denominator-p.numerator
    term=y**n
    a=term
    for j in range(1,k+1):
        term,r=divmod(term*(n-j+1)*x,j*y)
        assert not r
        a+=term
    assert term==comb(n,k)*x**k*y**(n-k)
    return F(a,(x+y)**n)
N=12000
tau=F(3,10000)
false=1-cdf(N,210,F(9,625)+tau)
miss=cdf(N,210,F(13,625)-tau)
assert false<F(583,100000)
assert miss<F(981,100000)
print("N=12000 select commuting at 211 or more double returns")
print("false classification upper bound %.10f   miss upper bound %.10f"%(float(false)+1e-10,float(miss)+1e-10))
print("both exact rational risks below 1 percent")