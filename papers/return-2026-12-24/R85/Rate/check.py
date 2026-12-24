"""Exact single-pole tradeoff, Gram identity, and optimizer."""
from fractions import Fraction as Q
from math import sqrt,log,tanh
a,b,A,B=map(Q,[1,'25/4','2/3','5/6'])
D=(B-A)/(b-a)
assert D==Q(2,63) and 4*a*b/(A*B)*D*D==Q(20,441)
def rate(x,y):return y*y/(x+y*y)
assert rate(a,A)==Q(4,13) and rate(b,B)==Q(1,10)
assert rate(b,A)==Q(16,241) and rate(b,-b*A/a)==Q(25,34)
def design(z):
    t=(b+z*a)/(1+z)
    def coeff(x):return A+D*(b-t)*(x-a)/(x-t)
    def m(x):return D*(b-t)*(t-a)/(x-t)**2
    return t,coeff,m
for i in range(1,401):
    z=Q(i,37)
    t,beta,m=design(z)
    assert a<t<b and beta(a)==A and beta(b)==B and beta(0)>0
    assert m(a)==D*z and m(b)==D/z
    assert 2*a*m(a)/A*2*b*m(b)/B==Q(20,441)
    # Positive mixtures of different pole locations plus nonzero mass.
    ts=[t,(a+t)/2,(b+t)/2]
    cs=[Q(1,4),Q(5,2),Q(3,7)]
    d=Q(1,9)
    f=lambda x:5-d*x+sum(c*x/(x-s) for c,s in zip(cs,ts))
    g=lambda x,y:d+sum(c*s/((s-x)*(s-y)) for c,s in zip(cs,ts))
    assert g(a,b)==-(f(b)-f(a))/(b-a)
    assert g(a,b)**2<=g(a,a)*g(b,b)
    assert all(f(x)+x*g(x,x)>=0 for x in (a,b))
print("PASS 400 exact single-pole designs and 400 mixed Gram identities")
t,beta,m=design(sqrt(5))
r=1+2*sqrt(5)/21
assert max(abs(1+2*x*m(x)/beta(x)-r) for x in (a,b))<1e-13
print(f"Sharp t={t:.9f} r={r:.9f}")
for x in (log(2),log(4)):
    print(f"target r={tanh(x)/x:.9f}")
