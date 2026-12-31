"""R467. Absolute predictions for the finite Fourier identity test."""
from fractions import Fraction as Q
from math import comb,factorial

l=Q(1414213562373,10**12)
u=l+Q(1,10**12)
assert l*l<2<u*u
assert Q(7,10)<l/2
def enclose(a,b):
    # sin^2(sqrt(x)) for a<=x<=b. From j=2 the terms decrease for b<=4.
    assert 0<=a<=b<=4
    low=high=Q(0)
    for j in range(1,16):
        c=Q((-1)**(j+1)*4**j,2*factorial(2*j))
        if j<=14:low+=c*(a if c>0 else b)**j
        high+=c*(b if c>0 else a)**j
    return low,high

pl=enclose(2-u,2-l)[0]
pu=enclose(2+l,2+u)[1]
pp=enclose(Q(4),Q(4))[0]
assert (10*pl+10*(1-pu)+7*pp)/27>Q(4198,10000)

def tail(p):
    a,b=p.numerator,p.denominator
    n=2500
    return Q(sum(comb(n,k)*a**k*(b-a)**(n-k) for k in range(988,n+1)),b**n)
x,y=tail(Q(10,27)),tail(Q(4198,10000))
print("2500 launches, 988 successes required. No prior acoustic measurement.")
print("Exact rational comparisons. Rounded upper false alarm %.9f and lower power %.9f."%
      (float(x),float(y)))
assert x<Q(1,100) and y>Q(99,100)
