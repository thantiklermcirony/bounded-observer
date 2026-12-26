"""Four-reading conditional test of a moving onset. Rational bounds and numerical examples."""
from fractions import Fraction as F
from math import prod, sqrt
import numpy as np

u = [F(1,10),F(2,5),F(4,5),F(5,4)]
t = u[-1]
# interpolate u*rho for Laurent powers -1,0,1
w = [x/t*prod((t-y)/(x-y) for y in u[:3] if y!=x) for x in u[:3]]
for j in (-1,0,1):
    assert sum(a*x**j for a,x in zip(w,u))==t**j
lo,hi = F(49,50), F(51,50)
assert hi**3*u[2]<1
assert lo**3*t-1>F(42,100)**2
cost = 1+sum(map(abs,w))
print("exp(2r)",*(str(v) for v in u))
print("weights",*(str(v) for v in w))
print("error factor",cost)
print("strict distance bound",F(42,100)/cost,"=",format(float(F(42,100)/cost),".8f"))
# One square-root channel plus a positive, smooth quadratically weighted continuum.
def residual(y):
    return y[-1]-sum(float(a)*b for a,b in zip(w,y))
us=np.array(list(map(float,u)))
errors=[]
for s in np.linspace(.98,1.02,501):
    E=np.sqrt(s)*(np.sqrt(us)+1/np.sqrt(us))/2
    k=np.sqrt(s)*(np.sqrt(us)-1/np.sqrt(us))/2
    assert np.max(abs(E**2-k**2-s))<1e-13
    # At b=1/3 the positive threshold satisfies E+k=(E-k)^(-1/2).
    g=np.sqrt(np.maximum(0,s**3*us-1))
    assert np.array_equal(g>0,(E+k)>(E-k)**(-.5))
    bg=2+s+.2*k*k
    assert abs(residual(bg))<1e-12
    assert abs(residual(bg+sqrt(max(0,s-1))))<1e-12
    errors.append(residual(bg+g))
    # Nonnegative channels can cancel the entire cusp of the sum.
    assert np.min(bg-g)>0 and abs(residual((bg-g)+g))<1e-12
    # An angular analytic polynomial of higher degree can foil the finite test.
    if s==1:
        assert abs(residual(bg+k**4))>1e-3
print("501 slices. Moving residual range %.7f to %.7f"%(min(errors),max(errors)))
assert min(errors)>.42
print("Stationary onset and hidden cancellation pass. Higher degree confounds four samples.")
