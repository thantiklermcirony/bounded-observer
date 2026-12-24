"""Exact checks on the comparison sources and the second bit."""
from fractions import Fraction as F
from math import sqrt
import sympy as s
y,V,D,q=s.symbols('y V D q',positive=True)
x=D/(V**2*q)
rho=q*(x-x**2)
p=q*(x-3*x**2)
assert s.simplify(s.diff(V*rho,V)+p)==0
x=1/(1+y**2)
rho=q*(x-x**2)
p=q*(x-3*x**2)
H=2*y*s.sqrt(q)/(3*(1+y**2))
assert s.simplify(9*H**2/4-rho)==0
assert s.simplify(2*s.sqrt(q)*s.diff(H,y)+s.Rational(2,3)*(rho+p))==0
K=q*(y**2-1)/(1+y**2)**2
U=q/(1+y**2)**2
assert s.simplify(K+U-rho)==0 and s.simplify(K-U-p)==0
print('Conservation, both Einstein equations and scalar reconstruction verified symbolically')
v,w=s.symbols('v w',real=True)
ratio=(1+(w-v)**2)*(1+(w+v)**2)/(1+w*w)**2
assert s.simplify(ratio-1-v**2*(v**2+2-2*w**2)/(1+w*w)**2)==0
assert 1+6/F(13,4)**2>F(156,100)>F(115,100)**3
multiplier=F(1003,997)**2
assert multiplier<F(1013,1000) and F(115,100)/multiplier>F(102,100)
for a,b in [(0,2),(1.5,2),(3,2),(3,1.9)]:
    z0,z1,z2=[sqrt(1+(a+i*b)**2) for i in (-1,0,1)]
    Q=((z0+z2)/(2*z1))**2
    assert Q>1.03
    print('w %.1f step %.1f, Q %.8f, energy-condition ratio %.8f'%(a,b,Q,(z0*z2/z1**2)**(2/3)))
print('PASS')
