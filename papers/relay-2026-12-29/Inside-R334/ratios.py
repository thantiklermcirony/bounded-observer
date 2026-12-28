"""R334. Exact tests in squared lengths and half-angle squares."""
from fractions import Fraction as F
from itertools import product

def residual(t,D):
    ucos=((1+t*t)*D(t)-D(t*t))/(2*t*D(t))
    x2=1/(4*D(t))
    y2=t*t*x2
    xy=t*x2
    e=(1+ucos)/2-x2-xy-y2
    k=lambda s:(D(s)-s)/(s-1)**2
    assert e==(t*t-1)**2*(k(t)-k(t*t))/(4*t*D(t))
    return e

count=0
for j,t in product(range(33),[1+F(1,10**7),F(5,4),F(3,2),F(2),F(3),F(512),F(2**96)]):
    I=F(j,32)
    k=1/(2*(1+I))
    D=lambda x:x+k*(x-1)**2
    x2=1/(4*D(t))
    y2=t*t*x2
    xy=t*x2
    assert (1-4*xy)/(4*(y2+x2-2*xy))==k
    assert (2*(x2+y2)-1)/(1-4*xy)==I
    assert (x2+xy+y2>F(3,4))==(I>F(1,2))
    assert (x2+xy+y2==F(3,4))==(I==F(1,2))
    assert residual(t,D)==0
    count+=1
print('exact parameter inversions, residuals and insertion thresholds',count)

def other(t):
    h=max(0,1-2*abs(t-F(3,2)))
    return (t*t+1)/2-h*(t-1)**2/100
for j in range(1,129):
    t=F(2**j)
    assert other(t)==(t*t+1)/2
    assert residual(t,other)==0
e=residual(F(3,2),other)
assert e<0
print('rival matches first 128 powers of two')
print('rival residual at t = 3/2',e,float(e))
for t,s in [(F(3,2),F(2)),(F(4,3),F(5,3)),(F(2),F(19))]:
    for n in range(9):
        a,b=1/t**(2**n),1/s**(2**n)
        for k in (F(1,4),F(1,3),F(1,2)):
            x=a+k*(1-a)**2
            y=b+k*(1-b)**2
            z=a*b+k*(a-b)**2
            assert (x-y)**2<=2*z*(x+y)
print('shrinking triangle inequalities',3*9*3)
