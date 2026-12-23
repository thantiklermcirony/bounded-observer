"""R58. Exact checks of the first gate. No trajectory fitted."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Enable assertions')
a,b=Q(123,100),Q(127,100)
dt=b-a
t0=Q(5,4)
du=Q(15,1000)
dr=Q(195,10000)
err=Q(1,10**5)
err0=dt*err
assert (t0-a)/t0>du+err0 and (b-t0)/b>du+err0
assert Q(1,100)/(t0-Q(1,100))+err0<Q(85,10000)
assert dr+err0<Q(2,100) and Q(1,100)+err0<Q(105,10000)
step=Q(140,64)
assert step/(du-Q(85,10000))<=360
assert step/(dr-Q(105,10000))<=244
D=b-1
M=D/(1-D**2/8)
e=D*M/4
B=e+M/2
p=(1-25*Q(4,100)**2)**4
eps=Q(1,50)
werr=Q(32,10**6)
assert 1+werr<Q(6,5)
rerr=2*werr+werr**2
plus=((p-B)**2-((1-p)/2+e)**2)/b-rerr
minus=((p-e)**2-((1-p)/2+B)**2)/b-rerr
assert min(plus,minus)>Q(34,100)
print('Free transfer margins after perturbation, plus and minus',float(plus),float(minus))
w=Q(6,5)
v1=dt*eps*w*w
v0=dt*v1/2
assert v1<Q(116,10**5) and v0==Q(2304,10**8)
def control(labelgrad,rate):
    u1=dt*eps*360*v0*w*w
    r1=dt*eps*labelgrad*v0*w*w
    fmin=1-2*eps*v0
    Fd=2*eps*(v1+v0*(360*(1+err)+labelgrad*rate))
    dw=dt*w*Fd/fmin
    print('Marker',str(labelgrad),'max derivative error U, r, w',float(u1),float(r1),float(dw))
    assert u1<err and r1<err and dw<werr
control(265,1+err)
control(250,Q(103,100))
print('Memory, null slope bound',float(v1),'field bound',float(v0))
smin=Q(34,100)*eps
mass=smin*Q(2,100)**2
charge=a*mass
assert mass>Q(2,10**6) and charge>Q(246,10**8)
print('Guaranteed source integral',float(mass),'weighted charge',float(charge))
assert (b-t0)/b-du>err0+err
assert 1-b*err>0
print('No return. Clock gap after subtracting free ripple',float((b-t0)/b-du-err0-err))
# Cartesian pair, unperturbed radius A(5/4)=1/(2*pi), A'=0
lo,hi=Q(314,100),Q(22,7)
s=t0/a
assert s+err<Q(103,100)
curv=(2*hi+1/a)*s
amin=1/(2*hi)-curv*(t0-a)**2/2
assert amin-err0>Q(157,1000)
angle=1/(2*lo*Q(157,1000))
assert 244*angle<250 and err0*angle<Q(5,10**7)
print('Cartesian radius lower',float(amin-err0),'angular slope cap',float(angle))
assert Q(246,10**8)/(1+2*b)>Q(69,10**8)
print('All gate bounds passed.')
