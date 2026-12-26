"""Analytic minimum and inequalities for R195 Floor.md. Synthetic checks."""
from math import sqrt, hypot
from random import Random

rng = Random(195)
eps = 1e-10

def square(a,p):
    return hypot(a,max(map(abs,p)))

def floor(a,p):
    b = abs(a)/(2*sqrt(3))
    q = min(b,max(-b,p))
    return hypot(a,2*q)+abs(p-q)

def minimum(a,p):
    lo,hi = -abs(p),abs(p)
    def f(q):
        return hypot(a,2*q)+abs(p-q)
    for _ in range(110):
        x,y = (2*lo+hi)/3,(lo+2*hi)/3
        if f(x)<f(y):
            hi = y
        else:
            lo = x
    return f((lo+hi)/2)

for _ in range(1200):
    a,b = rng.randint(-6,6),rng.randint(-6,6)
    p,k,x,y = (rng.uniform(-50,50) for i in range(4))
    assert square(a+b,(p+k,x+y)) <= square(a,(p,x))+square(b,(k,y))+eps
    assert abs(floor(a,p)-minimum(a,p))<eps
    assert floor(a+b,p+k)<=floor(a,p)+floor(b,k)+eps
    assert floor(a,p)-floor(b,p)<=floor(a-b,0)+eps
    if abs(p)>abs(a)/(2*sqrt(3)):
        assert abs(floor(a,p)-abs(p)-abs(a)*sqrt(3)/2)<eps
    u = rng.uniform(-1,1)
    assert floor(a,p)-p*u>=-eps
    n = rng.randrange(1,201)
    r = max(abs(p),abs(x))
    assert n*r<=square(a,(n*p,n*x))+eps<=n*r+abs(a)+2*eps
    # Upper slope when a competitor is available at the current n.
    assert square(a,(n*p,n*x))/n-r <= (abs(b)+abs(a-b))/n+eps

lhs = square(0,(1,1))**2 + square(0,(1,-1))**2
rhs = 2*square(0,(1,0))**2 + 2*square(0,(0,1))**2
assert (lhs,rhs)==(2,4)
print("1200 composition, shift, finite cost and independent one-dimensional minimum checks passed.")
print("Square counterexample. Parallelogram law gives 2 versus 4.")
for p in (1,10,100,1000):
    print("Momentum %d. Isolated energy/p %.7f. Composite minimum/p %.7f."%
          (p,hypot(1,2*p)/p,floor(1,p)/p))
for direction in (-1,1):
    reading = 1.01 * direction
    for n in (1000,10000,100000):
        p = n * direction
        assert floor(1,p)-reading*p<=1-.01*n+eps
print("Beyond the interval, repeated neutral packets drive either reading below every fixed bound.")
