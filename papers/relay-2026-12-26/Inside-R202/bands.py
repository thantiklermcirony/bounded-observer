"""Exact finite-band model and two-sided test in dimensionless units."""
import numpy as np
import math
from fractions import Fraction as F

def band(x,a=1.,g=1.,l=1.):
    r=math.sqrt(abs(x))
    old=g/math.pi*math.log((4-x)/(4+x))
    root=(r-2/math.pi*r*math.atan(r/2)) if x<=0 else (2/math.pi*r*math.atanh(r/2)-1j*r)
    D=a-x-1j*g-old+l*root
    G=1/D
    W=G.imag
    other=g*abs(G)**2
    extra=l*math.sqrt(max(x,0))*abs(G)**2
    assert abs(other+extra-W)<1e-13
    return W,other,extra

print("At a=g=l=1. Energy, total, old loss, new loss")
for x in [-.01,-.0001,0,.0001,.01]:
    print(f"{x:9.5f}",*(f"{s:.9f}" for s in band(x)))

print("r        below contrast      above contrast    vector length")
for h in [1,2,3,4,5]:
    r=10**(-h)
    left,right=[(band(sign*4*r*r)[0]-band(sign*r*r)[0])/r for sign in [-1,1]]
    print(f"{r:.5f}     {left: .8f}        {right: .8f}      {math.hypot(left,right):.8f}")
assert abs(left+.5)<.0001 and abs(right)<.0001

# Check the small-r deterministic bounds. See Bands.md for the analytic estimates.
N=0
for a in np.arange(-2.,2.01,.125):
 for g in [.5,1.,1.5]:
  for l in [.5,1.,2.]:
   G0=1/(a-1j*g)
   C=l*G0**2
   for r in [.0001,.001,.002,.005,.01]:
    K=1+2*g/(math.pi*3)+4*l/(3*math.pi)
    A=abs(G0)
    q=l+2*r*K
    assert 2*r*A*q<1
    M=A*A*K+A**3*q*q/(1-2*r*A*q)
    contrast=[]
    for sign,want in ((-1,-C.imag),(1,C.real)):
        near=band(sign*r*r,a,g,l)[0]
        far=band(sign*4*r*r,a,g,l)[0]
        assert abs(near-G0.imag-r*want)<=M*r*r+1e-12
        y=(far-near)/r
        assert abs(y-want)<=5*M*r+1e-11
        contrast.append(y)
    assert abs(math.hypot(*contrast)-abs(C))<=math.sqrt(2)*5*M*r+1e-10
    N+=1
print(N,"parameter sets checked with the analytic remainder")
# Rational margins for the unit example. K<=2, ||G0||<=1, ell=1.
r=F(1,1000)
eta=F(1,10**6)
q=1+4*r
M=2+q*q/(1-2*r*q)
assert M<4
assert 5*4*r+2*eta/r==F(22,1000)
assert F(1,2)**2>2*F(35,100)**2
assert F(35,100)-F(22,1000)>F(32,100)
assert 3*10*r+2*eta/r==F(32,1000)
print("Unit model. Some absolute observed contrast >0.32. Smooth slope <=10 implies both <=0.032.")
