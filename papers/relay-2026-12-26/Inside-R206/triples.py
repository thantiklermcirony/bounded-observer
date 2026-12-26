"""Checks of fixed-number comparisons in one space dimension."""
from math import cosh,sinh,log,sqrt,atan,atanh,acosh,asinh,sin
from cmath import exp
import random
rng=random.Random(2063)

def L(x,y):
    return cosh(x)+cosh(y)+cosh(x+y)
def F(f,x,y):
    return f(x)+f(y)+f(x+y)
def symmetric_z(x):
    return 2*asinh(sinh(x/2)*sqrt(1+2*cosh(x/2)**2))
def com(x,y):
    u=[-x,0,y]
    t=atanh(sum(map(sinh,u))/sum(map(cosh,u)))
    v=[r-t for r in u]
    assert abs(sum(map(sinh,v)))<1e-9
    return sum(map(cosh,v))
def gap(Lval,y):
    return acosh((Lval-cosh(y))/(2*cosh(y/2)))-y/2
def phase(a,r):
    return 4*atan(sinh(r)/a)
def score(a,x):
    f=lambda t:phase(a,t)
    return abs(sin((F(f,x,x)-F(f,symmetric_z(x),0))/2))
for _ in range(1500):
    x=rng.uniform(.04,3.5)
    z=symmetric_z(x)
    y=rng.uniform(.01,.9)*x
    v=gap(L(x,x),y)
    assert abs(L(x,x)-L(0,z))<1e-8
    assert abs(com(x,x)-com(v,y))<1e-9
    assert abs(com(x,x)**2-3-2*L(x,x))<1e-8
    for f in [lambda r:1.,cosh,lambda r:log(cosh(r/2))]:
        assert abs(F(f,x,x)-F(f,v,y))<1e-8
    t=rng.uniform(.02,150)
    f=lambda r:phase(t,r)
    z1,z2=exp(1j*F(f,x,x)),exp(1j*F(f,v,y))
    assert abs(1-abs((z1+z2)/2)**2-sin((F(f,x,x)-F(f,v,y))/2)**2)<1e-12
print("1500 matched triples passed invariant mass, momentum, phase and decision tests.")
# Rational obstruction, exact integer calculation for odd powers.
for n in range(1,300,2):assert (2+2**n)**2!=4*3**n
print("First 150 odd orders checked in integers.")
for a in (.02,.5,1.,10.,100.,1e4):
    x=1.e-7
    ratio=score(a,x)*a/x
    assert abs(ratio-(8-4*sqrt(3)))<1.e-8
    print("A=%8.2f  score at x=0.1 %.9f   small-gap scaled score %.9f"%(a,score(a,.1),ratio))

# Numerical quadrature over common totals and interior branch widths.
for a in (.5,1.,10.,100.):
    f=lambda r:phase(a,r)
    x=.15
    for w in (1.e-3,1.e-5,1.e-7):
        D=0.
        for j in range(-8,9):
            t=L(x,x)+j*w/8
            z1=z2=0j
            for i in range(-5,6):
                ya=x+w*i/5
                yb=2*w+w*i/5
                z1+=exp(1j*F(f,gap(t,ya),ya))/11
                z2+=exp(1j*F(f,gap(t,yb),yb))/11
            D+=sqrt(max(0,1-abs((z1+z2)/2)**2))/17
        assert abs(D-score(a,x))<100*w
    print("A=%5.1f  narrow three-particle score %.8f  limit %.8f"%(a,D,score(a,x)))
