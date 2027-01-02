"""Upper certificate for x^2 K2(x) at x=6*1.068321/sqrt(10). No floats."""
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Enable assertions')

# f(t)=2t exp(-t-a/t), a=x^2/4>1. Use 500000 equal panels from 0 to 30.
# At midpoint t=3*i/100000 the exponential is <= (1+y/2^32)^(-2^32)
# where y=t+a/t. Round the reciprocal and every squaring upward.
def upper():
    Q=1<<96
    total=0
    for i in range(1,10**6,2):
        b=10**8*i*(1<<32)
        den=b+3*(1000*i*i+1068321**2)
        v=(Q*b+den-1)//den
        for _ in range(32):
            v=(v*v+Q-1)>>96
        total+=i*v
    print('Upward rounded weighted sum',total)
    return F(36*total,10**10*Q)
assert F(9,10)*F(1068321,10**6)**2>1
# f''=2(t-2-2a/t+a^2/t^3) exp(-t-a/t).
# |f''| <= 2(2+3/e+27/(a*e^3)) <10, since e>2.7.
e=F(27,10)
assert 2*(2+3/e+27/e**3)<10
# The tail is at most 2*31*exp(-30). 
assert 62/e**30<F(1,10**10)
err=F(30*10,24)*F(6,10**5)**2
bound=upper()+err+F(1,10**10)
print('Certified upper bound rounded up to units of 10^-10',-(-bound*10**10//1))
assert bound<F(99999995,10**8)
print('The limiting bracket is strictly negative at R / 2^L = 1.068321.')
