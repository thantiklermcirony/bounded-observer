"""R56. Exact rational bounds at s=1. Scaling exponents are derived in Bounds.md."""
from fractions import Fraction as Q
if not __debug__: raise RuntimeError("Enable assertions")
M=10**13
B=10**28
m=10**24
root=10**52
A=root**2
E=10**5*B
N=10**26
wave=10**6
modes=3*10**14
slots=34384
sites=4913
pi=Q(22,7)
assert (2*(wave//31)+1)**3<modes
assert 13+4+4/Q(13)<18
assert (2*slots+3)*B<E and 1+Q(M,B)**2<4
assert slots*B+N*wave<5*10**32
assert m+5*10**32<10**33
assert 13*wave*(N+2+modes)<2*10**33
assert 3*(16*(120+modes)+(8*7000)**2)+1<10**18
field_tail=2*Q(10**18,N)**30
carrier_tail=Q('2.9e-71')
tail=field_tail+carrier_tail
assert tail<3*Q(1,10**71)
# Bounds of sqrt(A) F for signal and control windows, summed termwise.
assert 9*50**2*15000000*3212**4<5*10**25
assert 14*10**6*5*10**25<(3*10**16)**2
assert 14*10**6*2500<4*10**10
assert 3503*4*10**10<(2*10**7)**2
qB=Q(47,2)
qA=Q(1,200000)
assert 4*sites*(qB*2*10**7+qA*3*10**16)<4*10**15
assert 4*sites*(qB*4*10**10+qA*5*10**25)<6*10**24
assert 2*(qB*3503+qA*14*10**6)<2*10**5
assert (qB+qA)*2<50
controls=60000
assert 4*(3*(sites-1)+1)<controls
gate_norm=pi*140*8*controls
assert gate_norm*121*10**6/root<1
assert 2*gate_norm*5*10**11/root<1
assert 13*((4*10**15)**2+36*(4*10**5)**2)<3*10**32
assert 13*6*10**24<10**26
assert 2*10**26*(2*10**13)<5*10**39
assert 18*51<1000
assert 18*4*(2*10**5)**2<3*10**12
ratio=Q(E,root)
mixed=ratio*7000*2*10**5/2
loadself=2*ratio**2*49*10**6
load=5*142*14001*ratio
gate=2*14001*4*pi*Q(59,4000)*6*10**9*controls/root
gself=pi**2*(49*10**6+5*3*10**15)*controls**2*3*8/(4*A)
assert gate_norm<10**10
assert 2*5*142*ratio*2*10**13<1
contact=18*4*(2*10**5)**3*Q(1,root)
L=1100*root
small=10**40
assert (3*10**32+5*10**39+3*10**12+4*10**33+10**12)<small
assert 1000*root+small<L<A//2
assert 18*gate_norm<10**12
assert 2*L*tail<Q('1e-13')
assert 5*10**39+4*10**33+3*10**32+3*10**12+10**12+2*L*tail<small
branch=Q(3*L**3,4*A**2)+Q(L*small,2*A)
assert branch<Q('1e-9')
leak=4*L*tail
flight=Q('1.74e-8')
recoil=Q('1.1682e-10')
assert Q(44,100)*531*10**12/(2*m)==recoil
costs=dict(flight=flight,recoil=recoil,load=load,mixed=mixed,loadself=loadself,
           gate=gate,gself=gself,cubic=contact,root=branch,leakage=leak)
total=sum(costs.values())
assert total<Q('1.82e-8')
failure=Q(1)-Q('.99952569')
assert failure<Q('.02178')**2
guarantee=1-(Q('.02178')+total)**2
assert guarantee>Q('.9995256')
print('Source cap, operator cap, remainder cap', E,L,small)
print('Cut wave occupation tail',float(field_tail),'joint projection tail <=',float(tail))
for key,num in costs.items():print(key,float(num))
print('Total norm bound',float(total))
print('Error threshold 1.82e-8, stored success > 0.9995256')
print('All rational inequalities passed. The physical and scaling assumptions are in the notes.')
