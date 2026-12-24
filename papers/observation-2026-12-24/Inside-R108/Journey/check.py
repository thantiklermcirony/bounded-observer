"""Integer and rational checks for Journey. No enumeration of the full device."""
from fractions import Fraction as F
from math import factorial
from decimal import Decimal,localcontext
from itertools import product
from random import Random
M,N,A=10**34,2**24,10**130
pi=F(22,7)
def atan(q,n=36):
    # Alternating series, even n gives a lower bound.
    s=sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
    return s,s+F(1,(2*n+1)*q**(2*n+1))
u,v=atan(5)
x,y=atan(239)
lo,hi=16*u-4*y,16*v-4*x    # Machin
assert F(314,100)<lo<hi<pi
def sine(a,n=18):
    return sum((-1)**k*a**(2*k+1)/factorial(2*k+1) for k in range(n))
def cut(i):
    d=F(16*i+1,192)
    # sine is increasing here, positive Taylor remainder after 18 terms
    left=M*sine(lo*d)**2
    right=M*sine(hi*d,19)**2
    j=left.numerator//left.denominator+1
    assert j-1<left<right<j
    return j
sites=[1,M//10000,*map(cut,range(3)),M//2]
assert all(y-x>10**20 for x,y in zip(sites,sites[1:]))
print("Home, buffer, sensors, tip:",*sites)
assert sites[-1]-sites[-2]>10**12
def gate(x,y,z):
    if min(x,y,z)==0:return False
    a=103*(x*z)**3
    b=25*y**3*(x**3+z**3)
    c=2500*y**6*(x*z)**3
    assert max(a,b,c,(a-b)**2)<2**320
    return a<b or (a-b)**2<c
def compare(x,y,z):
    if min(x,y,z)==0:return False
    l,m,r=(1/(Decimal(j)**3).sqrt() for j in (x,y,z))
    return ((l+r)/(2*m))**2>Decimal("1.03")
rng=Random(108)
with localcontext() as ctx:
    ctx.prec=90
    for t in product(range(16),repeat=3):
        assert gate(*t)==compare(*t)
    for _ in range(4096):
        t=[rng.randrange(1,N) for j in range(3)]
        assert gate(*t)==compare(*t)
    for t in [(N-1,)*3,(0,N-1,N-1),(1,N-1,1)]:
        assert gate(*t)==compare(*t)
print("8195 integer comparisons agreed with high precision decoding")
assert 100*100*384**2<10**10
assert F(1003,997)**3<F("1.019") and F("1.06")/F(1003,997)**3>F("1.041")
assert F("0.6")*F("6.6")<4
assert 1/(1-F('2e-5'))*(1+9*F("1e-4")) < F('1.003')
assert (1-F("2e-5"))*(1-9*F("1e-4"))>F("0.997")
a=F(A,1000*M)
S=10**10*M
g=F(1,10**5)
assert a==10**93
assert 3*24*pi*N/8<10**9
field=18*M*pi*N/8*4*A/g*2/a**2
assert field<F('1e-8')
extra=6*g*g*9+F(36*S*27,32**3*A**2)
assert extra < F('6e-9')
assert F(1,37)-extra>F(1,40)
f=40*extra
assert f<F("3e-7")
assert max(2*12*f/F(3,8),18*f)<F('0.0000192')
assert F(54,100)**6*37<1 and F(295,100)**3>1+4*6
assert F(295,100)**6>1+18**2
assert pi**2*(1+F(4,N))<12
time=F(6*13*N*1152,10**17)
assert time<F('0.0000151')
bins=F(36*160000**2,16*N**2)
assert bins<F('0.000205')<F('0.01432')**2
hold=10**17*pi*F(1,10**21)/12
assert hold<F('0.000027')
assert (pi*F('0.02')/12)**2 < F('0.00003')
assert 2*M*(F('0.0001')-F('0.00003'))**2>100
fail=(F('0.01432')+F('1.415')*(time+field+hold))**2
assert F('1.415')**2>2 and fail < F('0.00021')
# Upper bound for exp(6) by geometric remainder after degree 28.
assert sum(F(6**j,factorial(j)) for j in range(29))+2*F(6**29,factorial(29))<404
assert 6-2*202*F(3,1000)>F('4.78')
for name,x in [('field norm',field),('timing norm',time),('bin failure',bins),('home trip failure',fail)]:
    print(name,format(float(x),'.11g'))
