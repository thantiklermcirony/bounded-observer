"""Checks of the trace-nonincreasing implementation on real two-mode moments."""
from fractions import Fraction as Q
from itertools import product
from math import prod
if not __debug__:raise RuntimeError("Enable assertions.")
d,r=Q(9,20),Q(3,5)
def raw(a,b,c,s,q):
    p=a+b+2*s*c
    return (a+p+2*s*q*(c+s*a),d*d*p,d*(s*p+q*(c+s*a)))
def filtered(a,b,c,s,q):
    # K+ and K- are the two signed shear sequences.
    def channel(z):
        h=1+z
        i=s*z
        j=d*z*s
        k=d*z
        return (h*h*a+i*i*b+2*h*i*c,j*j*a+k*k*b+2*j*k*c,h*j*a+i*k*b+(h*k+i*j)*c)
    U,V=channel(1),channel(-1)
    A,B,C=[((1+q)*x+(1-q)*y)/2 for x,y in zip(U,V)]
    w=A+B
    vacuum=(1+(1-r*r)*w)/7
    p=(1+w)/7
    assert 0<p<=1 and vacuum+r*r*w/7==p
    assert vacuum>=0 and A*B>=C*C and (A,B,C)==raw(a,b,c,s,q)
    return p,(r*r*A/(7*p),r*r*B/(7*p),r*r*C/(7*p))
l=2+1+d*d
f=lambda t:r*r*l*t/(1+l*t)
err=(f(Q(1,2))-(f(0)+f(1))/2)/2
print('single-copy maximum error lower bound',err,float(err))
assert err>Q(4,100)
n=0
for q,s,a,b,c in product((Q(0),Q(1,2),Q(1)),(1,-1),range(9),range(9),range(-8,9)):
    if a+b>8 or c*c>a*b:continue
    p,Z=filtered(Q(a,8),Q(b,8),Q(c,8),s,q)
    assert Z[0]+Z[1]<=r*r
    n+=1
print(n,'exact instrument checks')
print('upper bound on retaining every step from 30 trials in sequence',float(Q(43,75)**29))
for tsign in (1,-1):
    # Exact rational at all 30 cycles.
    Z=(Q(1,5),Q(1,5),Q(0))
    prob=1
    for i in range(30):
        p,Z=filtered(*Z,tsign**i,Q(1,2))
        prob*=p
    print('schedule',tsign,'conditional activity',float(Z[0]+Z[1]),'probability of all 30 successes',float(prob))
    assert prob<=Q(43,75)**29
