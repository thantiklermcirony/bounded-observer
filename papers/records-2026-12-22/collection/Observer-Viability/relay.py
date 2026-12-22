"""Exact checks for the relay selection test. Standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import exp,log,pi
states=list(product(range(3),range(2),range(2),range(2)))
def step(s,cut=False):
    z,m,r,l=s
    b=int(z==2)
    m^=b
    r^=m
    if cut: r=0
    l^=r
    l^=b
    r^=m
    m^=b
    return ((0,2,1)[z],m,r,l)
assert len(set(map(step,states)))==24
for z in range(3):
    t=step((z,0,0,0))
    assert t[1:]==(0,0,0) and step(t)==(z,0,0,0)
    assert step((z,0,0,0),True)[-1]==int(z==2)
print("Reversible 24-state device. Safe on every source. Forced blank fails for symbol 2.")
# z(t) denotes the squared areal radius in units of R^2.
a=-Q(1,5)
b=-(Q(3,8)*a*a+Q(3,4)*a+Q(9,56))*Q(2,3)
c=-(Q(3,4)*a*b-Q(1,16)*a**3+Q(3,10)*(Q(5,2)*b+Q(15,8)*a*a)+Q(9,56)*Q(7,2)*a+Q(5,48))*Q(2,3)
print("Area coefficients",a,b,c)
assert (a,b,c)==(-Q(1,5),-Q(3,175),-Q(23,7875))
r=Q(3,7)
s=Q(3,2)*a*r
assert 2*s/3==a*r and -Q(4,9)*s*s==b*r
res=Q(8,81)*s**3-r*c
print("Cubic at equality",res)
assert res==Q(134,128625)
print("Failure probability must exceed",round(exp(-3/7)/3,8))
print("If radius one and eta=pi, optical depth",round(6*pi*pi/log(2),6))
