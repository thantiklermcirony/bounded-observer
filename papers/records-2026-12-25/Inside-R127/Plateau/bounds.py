"""All inequalities use rational coefficients. Units as in the plate calculation.
u=1/s <=1; constants multiplying positive powers of u are bounded at u=1.
"""
from fractions import Fraction as F
from math import comb
pi=F(22,7)
hi=F(1415,1000)
lo=F(1414,1000)
assert lo**2<2<hi**2
P=2**40
Q=1024
eps=F(1,2**20)
J=F(60*64**2,13*comb(12,6))
assert J==F(20480,1001)
lam=16*pi*hi/(17*P*eps*J)
delta=eps+8*lam
gate=pi*F(35,8)/(lo*P)
m=1-delta-F(Q,2*P)
assert gate<delta<F(252,10**8) and m>F(99999,100000)
# Log derivatives of stress on the fixed support a<=121.
z1=max(12*delta/30,24*gate)
z2=max(120*delta/900,480*gate)
dot=121*z1
ddot=dot+121**2*z2
assert m>dot and 4*m>5*dot+ddot and 8*m>2*dot+ddot
B=20*pi
tail=((hi*B+B*B/(4*P))/Q)**10
assert tail<F(3,10**11)
eta=(4*delta+16*gate)/(4*m)
r=eta/(1-eta)
assert r<F(26,10**7)
gate_err=8*pi*gate/(4*(1-gate)**2)
mix_err=128*pi/17*F(15,8)*delta**2/(1-delta)**4
delay=(8*pi/(lo*P)/(2*m**2)+F(3,8)*J*delta**2/m**3)/lo
action=gate_err+mix_err+Q*delay
assert action<F(5,10**8)
# Component normalization, excess wavenumber and coupled error.
assert delta/m<F(3,10**6)
wave=2*(r+(delta/m)*(1+r))
assert wave<F(12,10**6)
leak=F(4,10**6)
assert hi*(r+action)<leak
assert hi*leak+action<F(6,10**6)
# A local norm integral on [0,b] uses the two directions normalized by sqrt(2).
dp=F(12,10**6)
osc=F(1,2*P)+121*F(3,10**6)
local=121*(2*dp+dp*dp/2)+osc
assert local<F(34,10**4)
inside=local+119*leak**2+2*2*F(6,10**6)
assert inside<F(35,10**4)
# Plateau norm: integrate a residual free standing wave; diagonal term and edge.
edge=F(1,2*P)*((1+r)**2)
extra=2*r+r*r
assert extra<F(6,10**6)
# Global denominator error < 34e-6 u L for all L>=128.
den=F(34,10**6)
assert (local+edge)/128+extra<den
wrong=(dp+2*F(6,10**6))**2/2
assert wrong<F(3,10**10)
bad=306*leak**2/(1-tail**2)
assert bad<F(5,10**9)
# L<=2^20/u. Inside error scales as u; plateau failure and bad mass as u^2.
good=(inside+wrong*2**20+120*den)/(1-den)
total=good+2**20*bad
assert total<F(14,1000)
false=wrong/(1-den)+bad
assert false<F(54,10**10)
# At L=s*2^20, number of eigenvalues (including multiplicity) by bracketing.
# d=306; full source dependence is through j, 17 possible blocks.
block=306*(4+F(1,3)*(2*Q*2**20+4*P*delta*121))
assert block<4*10**11
for label,b in [('Maximum fractional load',delta),('Coupling integral',eta),
 ('Transfer defect',r),('Forward phase error',action),('Local wave error',wave),
 ('Interior mass error',inside),('Bad preparation weight',bad),
 ('Coefficient in |L failure - center|',total),('Wrong answer',false),
 ('Levels per fixed source block, upper coefficient',block)]:
    print(label,format(float(b),'.10g'))
for length,center,s in [(128,100,1),(256,100,1),(4096,80,1),(4096,100,1),(4096,120,1),(2**20,100,1),(2**21,100,2)]:
    d=F(14,1000*s)
    low=1-(center+d)/length
    high=1-(center-d)/length
    print('L=%7d  c=%3d  s=%d   correct interval  %.10f  %.10f'%(length,center,s,float(low),float(high)))
print("PASS")
