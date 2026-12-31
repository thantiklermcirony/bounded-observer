"""Numerical evaluation of the conservative analytical bounds in Endpoint and Readout."""
from math import exp, sqrt, atan, pi, fsum
s=1/16
r=1.5/s
H=(1+2/(exp(pi)-1))**3-1
c=1.5/pi
m=1-16/(3*pi*r**3)
b=s/5
a=1/2-H/(3*pi)
lattice=1.5*pi*pi+(2*pi+1)*H
rest=17/(16*pi**3*(1-9/(4*pi**2)))
assert a>.468 and lattice<17 and rest<.05
drop=(1/m-1)/s**2
four=c*s**2/20*(1+b)/(1-b)*(32*r/(pi*m)+30)
assert drop<.032 and four<.027
d=sqrt(.099*4/3)*s
assert d<.023
L=.5*sqrt((1+b)/m/(1-b))+.023
spatial=1.5*(1-.023**2)-3*.53**2
moment=(2*sqrt(.65)-sqrt(5)*.023)/3
penalty=2*c*.468*.52**2
assert L<.53 and spatial>.65 and moment>.52 and penalty>.120
assert b*m-(1-m)>1/82 and b*m-(1-m)>.19*s
def term(j):
    return 26/j*(1+s*j)**2*exp(-2*j*s)
tail=sqrt(c*(fsum(term(j) for j in range(117,257))+term(257)/(1-(258/257)**2*exp(-1/8))))
assert tail<.00545 and tail+.005<1/82
print("critical %.9f  a lower %.9f  fourth upper %.9f"%(c,a,rest))
print("drop %.9f fourth %.9f d %.9f"%(drop,four,d))
print("L %.9f spatial %.9f moment %.9f penalty %.9f"%(L,spatial,moment,penalty))
print("full margin %.9f  tail %.9f  labels %d"%(b*m-(1-m),tail,233**3))
r=3
s=1/32
m=2/pi*(atan(r)-r*(1-r*r)/(1+r*r)**2)
q=r*s*sqrt(2)+sqrt((2*pi/(3*m)+2*s*s*r*r)*.25)
assert q<1
print("E=1 B=1.25  low term %.9f Q %.9f margin %.9f"%(r*s*sqrt(2),q,sqrt(1-q*q)))