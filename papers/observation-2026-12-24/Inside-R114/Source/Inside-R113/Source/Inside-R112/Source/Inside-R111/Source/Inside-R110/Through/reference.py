"""Balanced spin reader. Rational integration, pressure, gain and mismatch tests."""
from fractions import Fraction as F
from math import comb, sin, pi
from itertools import product
import sympy as sy
y=sy.symbols("y")
a,b=F("1.49290518539"),F("1.49332091282")
m=(a+b)/2
d=b-a
r=F("7e-8")
u_max=F("0.2")
v_max=F("0.0002")
h=F(140,3)*m*(y*(1-y))**3
assert sy.integrate(3*h,(y,0,1))==m
assert all(sy.diff(h,y,k).subs(y,t)==0 for k,t in product(range(3),range(2)))
assert F(140,3)*m/64<2 and F(140,3)*m/16<5
gamma=1+u_max+v_max
c=F(22,7)*gamma/(2*10**14*d)
assert 4*5*c<1-2*c
eps=F("1e-8")
cost=F("4.01")*F(".8")*F(".26")+5*c*F(15,8)/eps
assert cost<F(".9")<1-F(".8")*eps-c
assert c<1 and 5*c*F(15,8)/eps<1-c
print("Reference integral",m,"smooth joins, pressure bound %.9f"%float(cost))
def radius(u,v):return u*d/2+(1+u)*r+v*m
def upper(u,v):return min(1,(F(22,7)*radius(u,v)/(2*d))**2)
for u,v in [(F(0),F(0)),(F(".15"),F(0)),(F(".15"),F(".00001")),(u_max,v_max)]:
    R=radius(u,v)
    p=upper(u,v)
    print("Gain %.6g mismatch %.6g bit %.10g majority of eleven %.10g"%
          (float(u),float(v),float(p),min(1,comb(11,6)*float(p)**6)))
    residuals=[]
    for x,ge,ve,e in product((a,b),(-u,u),(-v,v),(-r,r)):
        G=1+ge
        measured=G*(x+e)-(G-ve)*m
        z=measured-(x-m)
        residuals.append(abs(z))
        assert abs(z)<=R and sin(pi*float(z/d)/2)**2<=float(p)
    assert max(residuals)==R
    if u==F(".15"):
        assert p<(F(".0141") if not v else F(".031"))
        assert comb(11,6)*p**6<F("4e-7")
        if not v:assert comb(11,6)*p**6<F("4e-9")
critical=(d-2*r)/(2*m)
assert a+r-(1-critical)*m==b-r-(1+critical)*m==0
assert critical==(b-a-2*r)/(a+b)
print("Mismatch alone sufficient to alias at unit signal gain %.9f ppm"%float(10**6*critical))
print("PASS")
