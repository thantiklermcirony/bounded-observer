"""Exact rational enclosures for the low-momentum test. No input files."""
from fractions import Fraction as F
from math import sqrt

def H(b):
    l=sum(b**(2*i)/(2*i+1) for i in range(32))
    return l,l+b**64/(65*(1-b*b))

J=F("1e-8")
rad=F("1e-6")
eps=F("0.0002")
err=F("0.00011")
cases=[('0.386693','0.23'),('0.740794','0.43'),('0.972218','0.55')]
X=[];Y=[]
for i,(x,z) in enumerate(cases):
    p=F(x)
    b=F(z)
    lo,hi=H(b)
    shift=lambda h:b+((1+b*b)*h-1)/(2*b)
    miss=rad+max(abs(p-shift(lo)),abs(p-shift(hi)))
    assert miss<=F('0.000002') and hi<F('1.13')
    assert miss**2+J*hi<err**2
    xl,xh=(p-rad)**2,(p+rad)**2
    yl,yh=xl/(b+eps)**2,xh/(b-eps)**2
    X.append((xl,xh));Y.append((yl,yh))
    print(f'p={x} +/- 1e-6. Velocity centre {z}, error <= {sqrt(miss**2+J*hi):.9f}.')
    print(f'  Squared momentum [{float(xl):.9f}, {float(xh):.9f}]. Transformed reading [{float(yl):.9f}, {float(yh):.9f}].')
assert X[0][1]<F(".14954") and X[1][0]>F(".54877") and X[2][1]<F(".94522")
assert Y[0][0]>F("2.8217") and Y[1][1]<F("2.9708") and Y[2][0]>F("3.1223")
maxleft=(F('2.9708')-F('2.8217'))/(F('.54877')-F('.14954'))
minright=(F('3.1223')-F('2.9708'))/(F('.94522')-F('.54877'))
assert maxleft<F('.374')<F('.382')<minright
print(f'Line slope would be <= {float(maxleft):.8f} and >= {float(minright):.8f}.')
print('All inequalities certified with rationals. Decimal output rounded for display.')
