"""Rational comparisons for the full eight-state spectral witness."""
from math import comb
from fractions import Fraction as F
from itertools import product
import numpy as np
h=F(115,1000)
r2=1+h*h*(1+h)+h**4/8
assert r2<1+F(113,100)*h*h
assert (9*(r2-1)/2)**2<(25-r2)*F(14,1000)**2
assert 2*14**2<20**2
assert h-h**3/6>h*h+F(20,1000)+F(8,100)
assert F(1414,1000)-9*h-F(14,1000)**2>3*h
S={n for n in product(range(-9,10),repeat=3) if sum(map(abs,n))<=9}
assert len(S)==1159==len({tuple(j%19 for j in n) for n in S})
delta=F(8,100)
cap=(1-delta**2/(16*len(S)))**2
M=625
assert 4*cap*(1-cap)>F(1,M*M)
eps=F(5,10000)
bad=(F(3,4)+eps)**17
good=(1-eps)**17
assert bad<F(1,100) and good>F(99,100)
print("radius %.3f   squared norm bound %.9f   support %d"%(h,r2,len(S)))
print("operator tolerance %.2f   wrong-device overlap squared <= %.13f"%(delta,float(cap)+1.e-13))
print("amplified false declaration < %.9f   power > %.9f"%(float(bad)+1.e-9,float(good)-1.e-9))
print("calls worst",17*(2*M-1),"mean",17*M,"with no early exit")
# Independent two-dimensional rotations, including the high-error region.
for theta in np.r_[np.linspace(np.arccos(np.sqrt(float(cap))),np.pi/2,1201),np.pi/2-1.e-10]:
    y=np.mean(np.sin((2*np.arange(M)+1)*theta)**2)
    assert y>=.25-1.e-10
    if abs(np.sin(2*theta))>.00001:
        assert abs(y-(.5-np.sin(4*M*theta)/(4*M*np.sin(2*theta))))<1.e-10
print("1202 independent rotation sums above 1/4")
