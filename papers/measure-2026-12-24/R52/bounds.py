"""Elementary rational certificates. Uses pi < 22/7 and sqrt(5)<9/4."""
from math import comb
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=15
def show(x):
    return f'{D(x.numerator)/D(x.denominator):.8E}'
def tail(p,n):
    return sum(comb(128,j)*p**j*(1-p)**(128-j) for j in range(n,129))
if not __debug__: raise RuntimeError("Enable assertions")
eps=F(1,50)
m=F(1,2)
d=1-eps**2-m
gap=2*eps*m/(1+eps**2)
C=eps*m*F(9,4)/gap**3
delta=eps/d+(2+F(11,7))*C/10**6
Dmax=F(52,1000)
assert 0<d and delta<Dmax
print("Max mixer bound C <=", show(C),"  lower-branch amplitude <",show(delta))
# At x=rho/(1-eps^2-2 eps/sqrt(3)), sin theta=1/2.
assert F(87,100)**2>F(3,4)
smin=(1-Dmax**2)/2-F(87,100)*Dmax
smax=F(1,2)+F(87,100)*Dmax
assert smin>0 and smin**2>F(1,5) and smax**2<F(3,10)
print("Early p between",show(smin**2),"and",show(smax**2))
late_amp=eps/4/(m-(1-eps**2)/4)+Dmax
assert late_amp**2<F(53,10_000)
print("Late 1-p below",show(late_amp**2))
for label,f in [
  ("Early p<=.3 arrival at 60",tail(F(3,10),60)),
  ("Early p>=.2 blank at 10",tail(F(4,5),119)),
  ("Late absent return at 10",tail(F(53,10000),11)),
  ("Late absent return at 60",tail(F(53,10000),61))]:
    print(label,show(f))
print("Conservative tail for single-site late 10",show(comb(128,11)*F(53,10000)**11))
# Frozen location x=m/(1-eps^2) puts p=1/2 through a Rabi period on average.
# At x=1/4, q >= rho*(1-.0053) and e>=q.
x=F(1,4)
lower=m*(1-F(53,10_000))
for load in [F(1,4),F(1)]:
    up=(1+x**3)**2+load*x**3*lower
    ref=(1+x**3)**2+load*x**4
    excess=F(18,10000) if load==1 else F(45,100000)
    assert up>ref*(1+excess)**2
    print("At b=4, H uplift above pure radiation exceeds",float(100*excess),"% for lambda",load)
print("All rational inequalities passed.")
