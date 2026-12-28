"""Standard-library control for four clocks and the mixture inversion."""
from fractions import Fraction as F
from math import isqrt
if not __debug__:raise RuntimeError("Assertions required.")

def root(x):
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    assert a*a==x.numerator and b*b==x.denominator
    return F(a,b)

def rate(K,c,b,n):
    x,y=F(1),F(0)
    for _ in range(n):x,y=x*c-y*b,x*b+y*c
    return K*(1-x)/2

def data(K,settings):
    assert sum(p for p,c,b in settings)==1
    answer=[F(0)]*6
    for p,c,b in settings:
        assert p>=0 and c*c+b*b<=1
        q,r,t=[rate(K,c,b,n) for n in (1,2,3)]
        for j,m in enumerate([q,r,t,q*q,q*r,q**3]):
            answer[j]+=p*m
    return answer

def inverse(v):
    q,r,t,d11,d12,d=v
    i=2*d11-d12
    j=3*q-3*r+t
    return 8*d/(3*i+root(9*i*i-8*d*j))

clock1=[(F(1),F(0),F(1))]
clock2=[(F(1),F(4,7),F(3,7))]
clock3=[(F(4,7),F(1),F(0)),(F(3,7),F(0),F(1))]
K1=F(9,25)
K2=F(21,25)
v1,v2,v3=data(K1,clock1),data(K2,clock2),data(K2,clock3)
for v,k in ((v1,K1),(v2,K2),(v3,K2)):
    assert inverse(v)==k
    print('K',k,'records',*(str(n) for n in v))
assert v1[:2]==v2[:2] and v1[2]!=v2[2] and v1[:3]==v3[:3]
assert v1[3]==F(81,2500) and v3[3]==F(189,2500)
for j in range(1,101):
    law=[(F(j,100),F(2,3),F(1,3)),(F(100-j,100),F(-1,2),F(-1,4))]
    k=F(j,100)
    assert inverse(data(k,law))==k
for n in range(1,129):
    assert rate(K1,F(0),F(1),n)==sum(p*rate(K2,c,b,n) for p,c,b in clock3)
    # Starting either way, an even alternating block cancels. An odd block has real part zero.
    assert K1*(n%2)/2==rate(K1/2,F(-1),F(0),n)
print('100 rational mixtures. 128 counts for the endpoint and alternating examples.')
