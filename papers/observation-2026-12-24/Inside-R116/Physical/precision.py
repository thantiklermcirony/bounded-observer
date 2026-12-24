"""Exact rational purity identity and numerical independent checks."""
from fractions import Fraction as F
from math import cos, pi, sqrt, sin, ceil, log, exp, acosh
import random
rng=random.Random(116)
def check(k,r,t,x):
    W=k*(1+r*r)+(1+r)**2
    q=1+r*r
    assert sum(x)+(1+r)*t==1
    Q=q*t**2+sum(v*v for v in x)
    assert W*(W*Q-q)==q*(W*t-1-r)**2+sum((W*v-q)**2 for v in x)
    assert W*Q>=q
    return W*Q==q
for k in range(17):
    for _ in range(40):
        w=sorted(rng.randint(1,300) for _ in range(k+2))
        t=F(w[0],sum(w));r=F(w[-1],w[0])
        check(k,r,t,[F(v,sum(w)) for v in w[1:-1]])
        q=1+r*r;W=k*q+(1+r)**2
        assert 1+r<=q<=r*(1+r)
        assert check(k,r,(1+r)/W,[q/W]*k)
print("680 sharp examples and 680 rational competitors checked, d = 2 to 18.")
for eta in (1,6,12):
    delta=1-sqrt(1-eta/48); K=pi/2
    p=(1-cos(K*delta))/4
    u=(1-sin(K*delta)/(K*delta))/4
    mid=sum((1-cos((j+.5)*K*delta/4096))/4 for j in range(4096))/4096
    assert abs(mid-u)<1e-10
    n=ceil(log(.05)/log(1-p))
    assert (1-p)**n<=.05<(1-p)**(n-1)
    Q=(1+exp(-6*delta))/(1+exp(-3*delta))**2
    assert abs(acosh(Q/(1-Q))/3-delta)<1e-13
    print("eta=%2d gap %.9f fixed %.9f uniform %.9f N95 %d Q(3) %.9f"%(eta,delta,p,u,n,Q))
for h in (12,90):
    Q=lambda x:(1+exp(-2*h*x))/(1+exp(-h*x))**2
    print("Two-temperature difference for gap",h,"%.12e"%(Q(2)-Q(1)))
print("An apparent zero at large gap can reflect rounding.")
