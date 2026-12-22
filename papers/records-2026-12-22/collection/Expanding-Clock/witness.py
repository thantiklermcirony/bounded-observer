"""Exact rational verification of the ten-outcome clock design, see Transfer.md."""
from fractions import Fraction as F
from math import factorial,isqrt
from decision import W
n=len(W)
assert n==10
def conj(x):return x[0],-x[1]
def mult(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def norm(x):return abs(x[0])+abs(x[1])
def inner(x,y):return tuple(map(sum,zip(*(mult(a,conj(b)) for a,b in zip(x,y)))))
for i in range(n):
    for j in range(n):assert W[i][j]==conj(W[j][i])
scale=1000100
row=max(sum(norm(inner(x,y)) for x in W) for y in W)
assert row<scale**2
print("absolute row bound of integer W squared",row,"versus",scale**2)
def approx(x,kind):
    # degree 89 Taylor. For exp(-x), sin(x), cos(x), remainder <= |x|^90/90!
    assert abs(x)<=7 and 7**90*10**50<factorial(90)
    a=F(0)
    for k in range(90):
        if kind=='exp':coef=(-1)**k
        elif kind=='sin':coef=(0,1,0,-1)[k%4]
        elif kind=='cos':coef=(1,0,-1,0)[k%4]
        else:raise ValueError
        a+=coef*x**k/factorial(k)
    return a
def sqrtlow(x):
    return F(isqrt((10**48*x.numerator)//x.denominator),10**24)
def show(x):
    return str(x.numerator*10**10//x.denominator)
q=[F(5*(i//2-2),4) for i in range(10)]
p=[F(5*(2*(i%2)-1),8) for i in range(10)]
w=[5,5,8,8,9,9,8,8,5,5]
normal=sum(k*k for k in w)
u=sqrtlow(F(3,8))
assert u*u<=F(3,8)<(u+F(1,10**24))**2
total=F(0)
for i in range(10):
    for j in range(10):
        dq=q[i]-q[j]
        dp=p[i]-p[j]
        h=(q[j]*p[i]-q[i]*p[j])/2
        phi=approx(u*dq,'sin')
        gain=F(2*w[i]*w[j],normal)*phi*approx((dq*dq+dp*dp)/4,'exp')
        d=(gain*approx(h,'sin'),-gain*approx(h,'cos'))
        total+=mult(W[j][i],d)[0]
# The sqrt argument contributes at most 5e-24 to the sine, each Taylor error <1e-50.
# Every component of the normalized W is <=1, all exact trig/decay factors <=1.
# 100 terms * two components * factor <=2, error <1e-19 even before dividing by four.
prob=F(1,2)+total/(4*scale)
err=F(1,10**19)
print("implementable clock success x10^10",show(prob-err),int(show(prob+err))+1)
assert prob-err>F(81387,100000)
# pi via 16 atan(1/5)-4 atan(1/239) with alternating brackets.
def atan(x,n):
    return sum(F((-1)**k,(2*k+1)*x**(2*k+1)) for k in range(n))
pi_low=16*atan(5,16)-4*atan(239,17)
pi_high=16*atan(5,17)-4*atan(239,16)
# Phi(sqrt(3)/2) = 1/2 + sqrt(3/(8*pi)) times this alternating sum
def gaussian(n):
    return sum((-F(3,8))**k/(factorial(k)*(2*k+1)) for k in range(n))
low=F(1,2)+sqrtlow(F(3,8)/pi_high)*gaussian(16)
high=F(1,2)+(sqrtlow(F(3,8)/pi_low)+F(1,10**24))*gaussian(17)
print("one-response ceiling x10^10",show(low),int(show(high))+1)
print("advantage strictly above x10^10",show(prob-err-high))
assert high<F(806762,10**6) and prob-err-high>F(71,10000)
