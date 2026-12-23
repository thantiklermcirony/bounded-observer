"""R57 free station. Exact bounds in the normalization of Load/README.md."""
from fractions import Fraction as Q
from math import factorial
if not __debug__:raise RuntimeError("Enable assertions")
D=Q(3,10)
M=D/(1-D*D/8)
E=D*M/4
B=E+M/2
assert M<Q(304,1000) and E<Q(23,1000) and B<Q(176,1000)
assert B**2+E**2<Q(18,100)**2
assert (1+Q(18,100))**2/2-1/(4*(1+D))<Q(3,5)
assert Q(40**2,7)*Q(6,7)**6<100
assert 20*(1+B)*(1+E)<25
assert D < Q(45,100)-Q(5,1000)
print("Flight suprema M, E, B",*[round(float(x),9) for x in [M,E,B]])
def exp_upper(x,n=12):
    assert Q(0)<=x<n+2
    return sum((x**i/factorial(i) for i in range(n+1)),Q(0))+x**(n+1)/factorial(n+1)/(1-x/(n+2))
factor=exp_upper(Q(28,5)*D)
d0=Q(4,10000)
eta0=Q(8,10000)
envelope=(5*d0+eta0)*factor
assert envelope<Q(2,100) and envelope/5<Q(5,1000)
assert Q(1,5)/(1-Q(3,5)*Q(1,5))<Q(24,100)
assert D*(1-D/4)*(1-Q(2,100))>Q(26,100)
print("5 displacement + absolute rapidity upper",round(float(envelope),10))
p=(1-25*Q(55,1000)**2)**4
assert p>Q(72,100)
lower=(1-2*Q(3,5)*D)/(1+D)
plus=lower*((p-B)**2-((1-p)/2+E)**2)
minus=lower*((p-E)**2-((1-p)/2+B)**2)
assert plus>Q(13,100) and minus>Q(18,100)
print('Signed Ricci gaps, plus and minus',round(float(plus),9),round(float(minus),9))
assert min(plus,minus)>Q(1,10)
print('Absolute Ricci error 0.1 and proper time error 0.01 pass.')

# Single geodesic focusing and finite-time displacement measurement
v=Q(2,100)
c=1/(1-v)
assert 10*(1+B)*Q(5,1000)<Q(59,1000)
tp=lower*(p-B-v*(1+E))**2
tm=(c*(Q(59,1000)+v*(1+E)))**2
assert tp>Q(14,100) and tm<Q(7,1000)
assert (c*(1+B+v*(1+E)))**2<Q(3,2)
assert Q(115,100)**2>1+D
assert Q(115,100)*c**2<Q(12,10)
assert Q(12,10)*((1+v*v)*Q(3,5)+2*v*Q(7,10))<Q(76,100)
assert Q(12,10)/4+Q(76,100)/2<Q(7,10)
assert Q(3,2)+2*Q(7,10)<3
dt=Q(1,100)
T=2*dt
error=3*T*T/(2-3*T*T)
bias=9*error
reading=12*Q(1,10**7)/dt**2
assert bias<Q(6,1000) and reading==Q(12,1000)
assert tm+bias+reading<Q(25,1000) and tp-bias-reading>Q(122,1000)
print('Focusing, plus lower and minus upper',round(float(tp),9),round(float(tm),9))
print('Jacobi bound',round(float(bias),10),'read error',float(reading))
print('Release at proper time 0.24, two 0.01 intervals, threshold 0.07 pass.')

# Late proof uses certified bounds for both signs from Late/check.py.
mu=Q(256,1575)
e=Q(393216,546975)-mu**2
assert mu<Q(163,1000) and e/12<Q(1,16)
assert 4+2*mu+Q(1,16)+Q(1,8)<Q(46,10)
assert Q(46,10)**2/2<12
assert exp_upper(Q(4,100))<2
assert (e+mu**2+e/12)/4+Q(8228,100000)**2/4<Q(1,5) and e/2<Q(347,1000)
def exp_lower(x,n=40):return sum((x**i/factorial(i) for i in range(n+1)),Q(0))
assert exp_lower(Q(2304,1000))>10 and 2*Q(347,1000)+Q(1,5)+Q(2304,1000)<Q(32,10)
assert exp_lower(Q(8,10))>2 and exp_lower(Q(1221,100))>200000
assert exp_lower(Q(3))*Q(34,100)>1
r=Q(5,100000)
assert 200010/(1+r)==200000
cap=((4+Q(3,4)*Q(1221,100))/200000+Q(347,1000)*r)/(1-r)
assert cap<Q(84,1000000)
print('Late slope error cap for clock and squared length ratio',round(float(cap),12))
