"""Outward comparisons on L >= 2^20. After division by h=L^-3 or x=L^-1
each upper estimate is monotone in x on this interval."""
from fractions import Fraction as F
from math import comb
x=F(1,2**20)
h=x**3
Q=1024
xi=F(1,10**7)
d=xi+10*h
hi=F(1415,1000)
lo=F(1414,1000)
m=F(99,100)
pi=F(22,7)
assert lo**2<2<hi**2 and 35*pi/(16*lo)<5
assert 1-3*h-Q*h*h/2>m
assert (1+Q*h*h/2)/m<F(102,100)**2 and (1-Q*h*h/2)/(3+Q*h*h/2)>F(55,100)**2
assert 2*m**3>1 and F(225,32)<16*m**7 # fourth derivative bound
assert F(9,4)<4*m**5 # derivative of m^-1.5
assert pi*Q/4<2000*m**2
J=F(60*64**2,13*comb(12,6))
assert J==F(20480,1001)
cost=9*(2000+25)+2*(60*F(4,24)*81+J*2*2*Q/2)
assert 11*2025<cost and 11*2*5*h<9*2*5*h+2*4*3  # weak C replacement
assert cost<110000 and 110000*h<F(1,10)
assert 1-3*h-512*h*h>m
eta=(9*2*5*h+2*4*3)/(4*m)
ordinary=eta/(1-eta*h)
reflection=ordinary*(1+1000*h*h)+1000*h
assert reflection<F(65,10) and hi*(reflection+cost*h)<10
assert 2*F(102,100)*(1+F(65,10)*h)**2<F(21,10)
dot=F(11,10)*F(15,8)/4
ddot=F(11,10)*6/16+dot**2
assert dot<F(52,100) and ddot<F(69,100)
assert 5*dot+ddot<4*m
dot=36*x**2
ddot=dot+360*x
assert 5*dot+ddot<4*m
B=20*pi
lost=((hi*B+B**2*h*h/4)/Q)**10
assert 1-lost**2>m
assert 8*hi<12 and 26+169*d<27
# D/L >= 1-384 x. Replace 2/(k D) by x h^2/(1-384 x).
D=1-384*x
edge=h*h/D
outside=384*F('2.1')/(F('.55')*D)
den=1-27*d-edge*x
assert den>m
# Bad weight <= 256 d_max*(xi+10/L^3)/.99.
mul=27/den+256*d/m
size=10*x*x*mul+(edge+outside)/den
assert mul<32 and size<1700
for k,v in [('J',J),('Gate and echo error times P',cost),('Pair defect per h',reflection),
 ('Max lost norm',lost),('Min denominator fraction',den),('Mismatch coefficient',mul),
 ('Finite size coefficient',size)]:
 print(k,format(float(v),'.11g'))
for k in (20,25,28,32,40):
 print('L=2^%d P=2^%d max error with mismatch 1e-7 %.10g'%(k,6*k,32*xi+F(1700,2**k)))
assert 32*xi+F(1700,2**28)<F(1,10**5)
print('PASS')