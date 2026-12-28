"""R315. Exact probability sums and floating point phase tests. Standard library."""
from cmath import exp
from fractions import Fraction as F
from math import comb, floor, pi, sin

assert __debug__
def sample(p,T,D,n):
    x=2j*T*D
    held=1-p+p*exp(x)
    target=exp(x*float(p))
    fresh=(1-p+p*exp(x/n))**n
    f=p*n-floor(p*n)
    mixed=exp(x*floor(p*n)/n)*(1-f+f*exp(x/n))
    assert abs(abs(held)**2-(1-4*p*(1-p)*sin(T*D)**2))<2e-13
    if n<=12:
        weights=[comb(n,j)*p**j*(1-p)**(n-j) for j in range(n+1)]
        assert sum(weights)==1
        assert sum(weights[j]*(F(j,n)-p)**2 for j in range(n+1))==p*(1-p)/n
        assert abs(sum(weights[j]*exp(x*j/n) for j in range(n+1))-fresh)<2e-14
    errors=[abs(z-target)/2 for z in (held,fresh,mixed)]
    assert errors[0]<=float(p*(1-p))*(D*T)**2+1e-12
    assert errors[1]<=float(p*(1-p))*(D*T)**2/n+1e-12
    assert errors[2]<=float(f*(1-f))*(D*T/n)**2+1e-12
    return errors

for j in range(17):
    for k in [1,2,3,5,8,11,16,25,128,256]:
        for T in [0.01,1,pi]:
            sample(F(j,16),T,1,k)
print("510 checks of phase errors and variance bounds.")
print("p=3/8, T=1, rate difference one. Slots, held, fresh, balanced")
for n in [1,3,7,8,15,31,63,127]:
    print(n,*("%.8f"%a for a in sample(F(3,8),1.,1.,n)))
for T in [pi/3,pi/2,pi]:
    z=sum(exp(1j*sign*T) for sign in [-1,1])/2
    err=abs(1-z)/2
    assert abs(err-sin(T/2)**2)<1e-14
    print("One intervening flip, T=%.5f, balanced error %.6f"%(T,err))
