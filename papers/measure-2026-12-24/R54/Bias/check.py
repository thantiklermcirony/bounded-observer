"""Exact arithmetic following Wave/check.py --fine. No fitted parameters."""
from fractions import Fraction as F
from math import comb
if not __debug__:
    raise RuntimeError('Enable assertions')
# T = -(r^2) Lap S. Polynomial coefficients in even radial powers.
a=[(-1)**(j+1)*comb(6,j)*2*j*(2*j+1) for j in range(1,7)]
assert sum(F(c,2*i+3) for i,c in enumerate(a))==0
q=[2*j*a[j] for j in range(6)]
b=[(2*j+1)*q[j] for j in range(6)]
scale=F(10**3,12*F(1024,45045)**2)
v1=scale*sum(F(q[i]*q[j],2*i+2*j+1) for i in range(1,6) for j in range(1,6))*50**2
v2=scale*sum(F(b[i]*b[j],2*i+2*j-1) for i in range(1,6) for j in range(1,6))*50**4
assert v1*v2<7100000**4
print('Mean exactly zero. Radial bounds',float(v1),float(v2))
# Area imbalance of the original pulse causing a pi/2 rotation.
assert (F(1,6000)*10**22)*F(3,10**19)==F(1,2)
W=F(59,4000)
assert W*160000/6000*F(3,10**19)*F(22,7)<F('4e-19')
# L1-sensitivity to a common change of temporal pulse, balanced apparatus.
u=F('1e-6')
dr=W*7100000*u/200000
gamma=F('0.02179')
sender=F(1611)
assert 2*gamma**2>F(37962000,200000**2)
assert 2*sender**2>9394*F('23.5')**2
angle=F('.00014')+4*sender*dr
# 1-exp(-g)cos(error) <= g + error^2/2
loss=(gamma+dr)**2+angle**2/4
N=4913
B=F('1.49e-15')
theta=F('7.07e-30')
gate=8*(N*B*(1+2*(sender+1))+theta*N**2)
assert gate<F('2e-7')
print('Displacement and angular errors bounded by',float(dr),float(angle))
print('Four gate allowance',float(gate))
print('Lower success for balanced reader under common pulse error',float(1-loss-gate))
assert 1-loss-gate>F('.99952')
