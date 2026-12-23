"""Rational bounds on finite composition gap, drive and inference budgets."""
from fractions import Fraction as F
from math import exp,log
if not __debug__:
    raise RuntimeError('Enable assertions')

N=10**24
m=5*10**11
a=F(m,N)
beta=1-F(3,N)
delta=F(1,10**19)
pi_hi=F(22,7)
sqrt2_hi=F(1415,1000)
assert 4*m**2==N
assert 2*sqrt2_hi**(-2)<1
eps=F(1,10**11)
assert 12*a-2*beta*a>0
assert 12*a+19*a/N+2*beta*a+2*a*a <=17*a<2*eps
# 1 <= h_j/(1+z) <= 1+eps. Gap integrand vs z²/(1+z)^3.
r=F(1,10**10)
assert (beta-a)**2/(1+eps)**3>1-r
assert (beta+a)**2<1+r
# log(4/3)=2*atanh(1/7)
q=F(1,7)
n=14
low=2*sum(q**(2*i+1)/(2*i+1) for i in range(n))
high=low+2*q**(2*n+1)/((2*n+1)*(1-q*q))
gapLo=(low-F(17,72))*(1-r)
gapHi=(high-F(17,72))*(1+r)
tanLo=2*low/(1+eps)
tanHi=2*high
rootLo=tanLo-gapHi
rootHi=tanHi-gapLo
assert gapLo-gapHi**3/24>F(515,10000)
for label,x,y in [('root',rootLo,rootHi),('tangent',tanLo,tanHi),('gap',gapLo,gapHi)]:
    assert y-x<F(3,10**11) and x>0
    B=10**13
    print(label,"in [0.%013d, 0.%013d]"%(int(x*B),int(y*B)+1),"(outward)")
t=F(232,1000)
ew=1500*(t*17*a/2+pi_hi/(3*N))+t*4*10**6/(24*N)
er=408*m*delta+pi_hi**2/(12*N*delta)
et=408*m*delta+17*pi_hi*a
assert ew<F(149,10**11) and er+ew<F(29,10**6) and et<F(29,10**6)
prod=4*sqrt2_hi*max(ew+er,et)
tol=prod+2*sqrt2_hi*F(6,1000)
assert prod<F(165,10**6) and tol<F(172,10000) and 2*tol<gapLo-gapHi**3/24
# Exponential lower polynomial for exp(7.2)
term=ex=F(1)
for j in range(1,26):
    term*=F(36,5*j)
    ex+=term
assert 8/ex<F(6,1000)
print("Wave vector bound %.12g, total %.12g, product %.12g"%(ew,ew+er,prod))
print("Two-model radius %.9g, tail %.9g"%(tol,8/ex))
