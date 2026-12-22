"""Finite interpolation obstruction and a bounded oscillator calibration."""
from math import pi,cos,log,exp,acosh,cosh,sqrt,e,erf
def lower(kappa,B,L,a,X,N):
    assert X>max(L,a) and N>=2
    y=acosh(X/a)*(N-1)
    logT=y+log(1+exp(-2*y))-log(2)
    logrem=log(B)+N/2*log(8*e*kappa/N)+sum(log(X-a*cos(pi*j/(N-1))) for j in range(N))
    if logrem>=log(X-L):return 0.
    return (X-L-exp(logrem))*exp(-logT)
# Coherent amplitude x/sqrt(2), so position mean x, vacuum variance 1/2.
# The bounded pointer is sign(position)*sqrt(pi)/2 and has unit slope at zero.
kappa=.5
B=L=sqrt(pi)/2
for a in [.25,.5,.75]:
    eps,X,N=max((lower(kappa,B,L,a,z/100,n),z/100,n)
                for z in range(89,126) for n in range(2,90))
    demo=a-B*erf(a)
    assert 0<eps<demo
    print("a %.2f  X %.2f  N %d   positive lower %.9e   actual bias %.9f"%(a,X,N,eps,demo))
print("unit slope at the origin %.12f"%(B*2/sqrt(pi)))
# A bounded function can have exactly unit slope at a point. A smooth
# classical clipping response can agree on an interval, violating analyticity.
