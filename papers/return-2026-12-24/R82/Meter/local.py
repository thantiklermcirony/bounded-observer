"""Local pair measurements and late comparison, no shared axis."""
from itertools import product
import sympy as s
t,u=s.symbols("t u",real=True)
def singlet(a,b):
    P=s.zeros(16)
    for j,row in enumerate(product([0,1],repeat=4)):
        v=list(row)
        v[a],v[b]=v[b],v[a]
        P[8*v[0]+4*v[1]+2*v[2]+v[3],j]=1
    return (s.eye(16)-P)/2
I=s.eye(16)
L,R=singlet(0,2),singlet(1,3)
A,B=singlet(0,1),singlet(2,3)
rho=(t*A+(1-t)*(I-A)/3)*(u*B+(1-u)*(I-B)/3)
assert s.expand(s.trace(rho)-1)==0
assert all(s.expand(s.trace(rho*p)-s.Rational(1,4))==0 for p in [L,R])
p=s.expand(s.trace(rho*L*R))
assert s.expand(p-s.Rational(1,16)-(t-s.Rational(1,4))*(u-s.Rational(1,4))/3)==0
assert s.expand(p.subs(u,1)-t/4)==0
# With a singlet resource the resulting two-qubit effect is Pi_singlet/4
v=s.Matrix([0,1,-1,0])/s.sqrt(2)
J=s.kronecker_product(s.eye(4),v)
assert (J.H*L*R*J-v*v.H/4)==s.zeros(4)
print('PASS exact 16x16 local readout, both arms individually 1/4')
print('singlet probability     independent twin coincidences     reference coincidences')
for x in [s.Rational(1,4),s.Rational(1493,3380),s.Rational(973,3380)]:
    print(x,'   ',p.subs({t:x,u:x}),'   ',p.subs({t:x,u:1}))
