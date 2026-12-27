"""Check the area inversion and the communication tree. No external packages."""
from math import sin,sinh,cosh,asinh,acosh,pi,log,sqrt,hypot
for j in range(1,41):
    n=2**j
    y=sinh(j*log(2))*sin(pi/n)
    assert y+2e-13>=1-n**-2
    assert 2*asinh(y)>.5 and log(2)>.5
    assert sinh((j-1)*log(2))*pi/n<=pi/4+2e-14
print("Spacing and parent-link costs checked through 40 levels.")
print("Transverse area necessary for a 75% correct known-sign decision, A=m=hbar=1")
print("N          area          flat T      hyperbolic T   sphere possible by area")
for j in [4,8,10,12,16,20,24,28]:
    n=2**j
    a=hypot(1,n)*log(4/3)/(2*pi)
    t=sqrt(a/pi)
    h=acosh(1+a/(2*pi))
    assert abs(2*pi*(cosh(h)-1)-a)<2e-13*max(1,a)
    assert h<t and h<10*log(n+2)
    print("%9d   %12.5f   %10.5f   %10.5f  %s"%(n,a,t,h,str(a<=4*pi)))
print("These are necessary times from accessible area. They do not count gate delays.")
for x in [.01,.03,.1,.2,.5,1]:
    ratio=(sinh(x/2)/(x/2))**2
    assert x**4/360-1e-15<ratio-1-x*x/12<x**4/340
print("Six small-radius checks passed.")
