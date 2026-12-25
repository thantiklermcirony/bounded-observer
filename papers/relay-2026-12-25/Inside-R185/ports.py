"""Uniform rational estimates for Ports.md, using Return and Order hypotheses."""
from fractions import Fraction as F
from math import prod

lam=165325
pi=F(22,7)  # strict upper bound
w=F(1,10)
assert 2*pi/(lam*w)<F(1,2500)
assert 2*pi**2/(lam*w**2)<F(1,50)
assert 4*pi**3/(lam*w**3)<1
assert 2*pi/20000<F('0.000315')
a=F(3,4)
assert F(2*1531441,727272)<F(9,2)
assert 17/a**2+9/a**3<60 and 17+18<60
assert 34/a**3+27/a**4<200 and 34+54<200
assert F(60,8)+F(1,50)<8 and F(200,8)+F(60**2,256)+1<41
assert F(1,4)/a**2+F(41,8)+F(3,4)*4<9
lengths=[F(1,8)]*2+[F(1)]+[F(1,8)]*2
b=F(1,4*lam)
def eps(length):
    D=9*length/(4*lam)
    assert D<1
    return (b+(D+b)*(1+b)/(1-D))/2
delta=prod(1+2*eps(i) for i in lengths)-1
assert 0<delta<F('0.00004')
x=F('0.2821')
win=1-x*x/4+x**4/48-x**6/1440
assert win>F('0.9802')
assert win-4*delta>F('0.98') and win-2*(delta+delta**2)>F('0.98')
print("Five-interval transfer error below 0.00004.")
print("Taking reflection as loss, transmitted win rate exceeds 0.98.")
print("Positive-current polar reading also exceeds 0.98.")
print("PASS")
