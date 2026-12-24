"""Sign calibration, kinetic balances, response orders and controls."""
from fractions import Fraction as F
from math import sin,pi
import sympy as sy
T,K,H,H0,p,v,b,U,q,P,R=sy.symbols('T K H H0 p v b U q P R',positive=True)
h1,h2,h3=sy.symbols('H_phi H_X H_w')
damp=R/T
p1=-damp*p-U*v*v/2-h1/2
v1=(p-damp)*v-h2/(2*U)
b1=-damp*b-h3/2
E=p*p+v*v*U+b*b+H
E1=2*p*p1+2*U*v*v1-p*U*v*v+2*b*b1+h1*p+h2*v+h3*b
assert sy.simplify(E1+2*damp*(E-H))==0
P1=-T*h3/2
assert sy.simplify((2*T*R*(E-H0)+T*T*E1+4*R*P1).subs(h3,H-H0))==0
u=sy.symbols('u',real=True)
F0=10*u**3-15*u**4+6*u**5
assert sy.integrate(sy.diff(F0,u)**2,(u,0,1))==sy.Rational(10,7)
print("Wave-map kinetic energy, variable-area constraint and seed cost passed")
# Independent leading coefficients for a smooth onset f = c t^3 + ...
# x'' starts at -4c t^3; difference x'' at -24c t^3 * (-c t^5/5).
dx=-F(4,20)
dx_gap=-24*dx/(9*10)
dg_gap=2*dx_gap+6*dx*dx
assert (dx_gap,dg_gap)==(F(4,75),F(26,75))
dP=-2*dg_gap/14
dw=dP/(4*15)
assert dP==-F(26,525) and -3*dw==F(13,5250)
print("First difference coefficients after dividing by drive cubed:",dP,-3*dw)
# Compare to the full ODE recurrence with exact rational coefficients.
from pathlib import Path
import runpy
q=runpy.run_path(str(Path(__file__).with_name('check.py')))
graph=q['field'].__globals__
graph.update(asbox=F,zero=F(0),one=F(1),inverse=lambda z:1/z)
jet=q['field']('early',F(3,10))
plus,minus=(jet(q['initial'](sign),15) for sign in (1,-1))
def diff(k,j):return plus[k][j]-minus[k][j]
c=F(3,10)/F(3,20)**3
assert all(diff(3,j)==0 for j in range(1,10))
assert diff(3,10)==dx_gap*c**2
assert all(diff(6,j)==0 for j in range(14))
assert 4*diff(6,14)==dP*c**3
assert all(diff(9,j)==0 for j in range(15))
assert diff(9,15)==-3*dw*c**3
print("Full ODE recurrence in exact rationals confirms onset orders 10, 14 and 15")
center=F(254,100)
radius=F(1,10000)
x0,x1=F("1.40"),F("1.44")
assert center-radius>F("2.5")
assert 1+center-radius+x0>=F("4.9399")>F("4.9")
assert 1+center+radius+x1<=F("4.9801")<5
assert 2*F("5.15")-1-center+radius-4<3
assert F(3,2)*1000/1500000==F("0.001")
p1,p2=F("0.009206600"),F("0.012291827")
err=F('1e-9')+F(".0123")*radius/F("4.9399")
prob=(F(22,7)*err/(2*(p2-p1)))**2
assert prob<F(2,10**8)
print("Moving spin ideal error bound %.12g"%float(prob))
for truth,ref in enumerate((p1,p2)):
    for i in range(101):
        x=x0+(x1-x0)*i/100
        for dx in (-radius,0,radius):
            for dq in (-F('1e-9'),F('1e-9')):
                read=(ref+dq)*(x+1+center)/(x+1+center+dx)
                assert abs(read-ref)<=err
                miss=sin(pi*float((read-p1)/(p2-p1)-truth)/2)**2
                assert miss<=float(prob)
print("1212 contact, ray offset and sign endpoint controls passed")
for name,high,low,r in [('duration',F('1.49332091282'),F('1.49290518539'),F('7e-8')),
                       ('carrier',p2,p1,err)]:
    critical=(high-low-2*r)/(high+low)
    assert (1-critical)*(high-r)==(1+critical)*(low+r)
    fit=(high-low)/(high+low)
    print("%s: guaranteed disjoint below %.12g, central readings alias at %.12g"%(name,float(critical),float(fit)))
    for k in range(101):
        d=critical*k/100
        assert (1-d)*(high-r)>=(1+d)*(low+r)
        if k<80:assert 2*(r+d*high)<=high-low
print("PASS")
