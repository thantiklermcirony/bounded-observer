"""R126 rational upper bounds for the positive-volume and exterior experiments."""
from fractions import Fraction as F
from math import comb
P=2**40
Q=1024
pi=F(22,7)
v=F(1415,1000)
lo=F(1414,1000)
assert lo**2<2<v**2
J=F(60*4096,13*comb(12,6))
assert J==F(20480,1001)
eps=F(1,2**20)
lam=16*pi*v/(17*P*eps*J)
delta=eps+8*lam
assert delta < F(252,10**8)
gate=pi*F(35,8)/(lo*P)
z=max(delta,gate)
z1=max(12*delta/30,24*gate)
z2=max(120*delta/900,480*gate)
assert z1<F(101,10**8) and z2<F(34,10**8)
gmin=1-z-F(Q,2*P)
dot=100*z1
ddot=dot+10000*z2
assert gmin>dot and 4*gmin>5*dot+ddot and 8*gmin>2*dot+ddot
assert 4*gmin>dot
print("Peak fractional shift below 2.52e-6, derivative caps 1.01e-6 and 3.4e-7.")
print("Pressure, density derivative and line-response inequalities passed.")
n=20
B1=F(101,10)
B2=F(175)
assert pi**2*n**2/(2*n-1)<B1**2
assert pi**4*n**3*(3*n-4)/((2*n-1)*(2*n-3))<B2**2
B=20*pi
leak=((v*B+B*B/(4*P))/Q)**10
D=76
c0=z2/(4*(1-z))+5*z1**2/(16*(1-z)**2)
c1=z1/(1-z)**2
c2=1/(1-z)
res=D*(c0+c1*B1+c2*B2)/(4*P)
assert res<F(31,10**10) and 2*leak<F(6,10**11)
# At most 8 disjoint controls.
ctrlphase=8*pi*gate/(4*(1-gate)**2)
echophase=128*pi/17*F(15,8)*delta**2/(1-delta)**4
shift=8*pi/(2*lo*P*(1-gate)**2)+F(3,8)*J*delta**2/(1-delta)**3
drift=shift*B1
assert shift<F(58,10**12)
assert ctrlphase<F(2,10**10) and echophase<F(3,10**10)
err=res+2*leak+ctrlphase+echophase+drift
assert err<F(5,10**9)
assert lo*74+1-F(1,2)-shift>100
for k,b in [('initial projection cost',2*leak),('Duhamel through T=76',res),
            ('controls',ctrlphase),('echo mixed phase',echophase),
            ('group shift',shift),('shift times derivative',drift),
            ('total half-line norm',err),('wrong or missed',err**2)]:
    print(k,format(float(b),'.11g'))
eta=(4*delta+16*gate)/(4*gmin)
assert eta<F(26,10**7)
delayq=(8*pi/(lo*P)/(2*gmin**2)+F(3,8)*J*delta**2/gmin**3)/lo
phaseq=Q*delayq
r=eta/(1-eta)
t=eta**2/(1-eta)+r*r
amp=t+phaseq+ctrlphase+echophase
assert r<F(4,10**6) and amp<F(5,10**8)
print("Transfer integral",format(float(eta),'.11g'))
print("Transmission amplitude error",format(float(amp),'.11g'))
print("Reflected norm",format(float(r),'.11g'))
print("PASS")
