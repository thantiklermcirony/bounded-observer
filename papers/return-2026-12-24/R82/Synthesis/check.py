"""Eight histories from independent signs. Check expected calibrated score exactly."""
import sympy as s
from itertools import product
from math import log,ceil
from fractions import Fraction as Q

X,Y,Z=s.symbols("X Y Z",positive=True)
h,k,l=s.symbols("h k l",real=True)
w=total=0
for a,b,c in product([-1,1],repeat=3):
    weight=(1+a*h)*(1+b*k)*(1+c*l)/8
    total+=weight
    x,y,z=a*X,b*Y,c*Z
    w+=weight*((z-x-y)**2+2*Z**2*(X*Y-x*y))
score=(l*Z-h*X-k*Y)**2+X*X*(1-h*h)+Y*Y*(1-k*k)+Z*Z*(1-l*l)+2*Z*Z*X*Y*(1-h*k)
assert s.expand(total-1)==0 and s.expand(w-score)==0
assert s.expand(score.subs({h:1,k:1,l:1})-(Z-X-Y)**2)==0
assert s.expand(score.subs({h:-1,k:-1,l:-1})-(Z-X-Y)**2)==0
print('PASS all eight sign histories give the expected score')
D=(1+X**2)*(1+Y**2)*(1+Z**2)
mean=s.Rational(1,4)+3*(score+Z**2*(X-Y)**2)/(8*D)
for m in [0,1]:
    p=mean.subs({X:s.Rational(3,2),Y:s.Rational(3,2),Z:3,h:m,k:m,l:m})
    assert p==(s.Rational(1,4) if m else s.Rational(1493,3380))
    print('h = k = l =',m,'direct',p,'probes',(p-s.Rational(1,4))*16/81+s.Rational(1,4))
for name,gain in [('direct',Q(1)),('probe',Q(16,81))]:
    gap=(Q(1493,3380)-Q(1,4))*gain
    for budget in [0,0.005]:
        n=ceil(log(100)/(2*(float(gap)/2-budget)**2))
        print(name,'midpoint %.8f, error budget %.3f, sufficient launches %d'%(0.25+float(gap)/2,budget,n))
