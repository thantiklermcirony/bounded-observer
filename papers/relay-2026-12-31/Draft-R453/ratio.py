"""Bound the ratios for the lab-only counterexample with exact fractions."""
from fractions import Fraction as F
from math import factorial

def real_ratio_integral(k,im,last=34):
    # I_k(z) = integral_0^1 k(1-s)^(k-1) exp(z*s) ds.
    # Each Taylor coefficient is k!/(k+n)! times z^n.
    a,b=1,0
    value=F(0)
    for n in range(last+1):
        value+=F(factorial(k)*a,factorial(n+k))
        a,b=a-im*b,im*a+b
    assert 1+im**2<=16
    first=F(factorial(k)*4**(last+1),factorial(k+last+1))
    tail=first/(1-F(4,k+last+2))
    return value,tail

for k in (1,2):
    c,h=real_ratio_integral(k,0)
    d,j=real_ratio_integral(k,3)
    center=(17*c+15*d)/32
    error=(17*h+15*j)/32
    low,high=center-error,center+error
    assert 0<low<=high<1
    scale=10**10
    print(k,"bounds in units of 1e-10:",int(low*scale),int(high*scale)+1)
print("Both upper bounds strictly below 1 by exact rational arithmetic.")
