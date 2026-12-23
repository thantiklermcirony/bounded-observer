"""Autonomous periodic counter. No truncation in the bound."""
from flint import arb as A, ctx
import numpy as np
ctx.prec=192
one=A(1)
pi=A.pi()
P=2**34
D=one/2**14
mass=A('9.61')
w=one/384
d=w/2
def v(a):return (1/(1+a*a).sqrt()+1/(1+4*a*a).sqrt())/a
def k(a):
    f,g=(1+a*a).sqrt(),(1+4*a*a).sqrt()
    return 3*mass*a*a/((2*f+g)*(f+g))
def ee(a):return (1+a**-2).sqrt()+(4+a**-2).sqrt()
def fmt(t):return t.str(10)
top=A('.04').exp()
assert v(top)>A('1.08') and v(one)<A('1.16')
assert ee(top)>A('3.59') and ee(one)<A('3.651')
assert k(top)<A('1.65')
gp=3*pi/(2*d*A(5).sqrt())
gpp=9*pi*pi/(4*d*d)
m=gp+4*A('1.16')*pi*pi/(4*w*w)
src=(4*m+40+2*A('1.16')*pi/(2*w))/P
assert src<A('.001')
# Hubble rates in scaled time s and log scale as a function of path x.
minH=(A('3.649')*D/3).sqrt()*A('-.12').exp()
maxH=(A('3.66')*D/3).sqrt()+4*A('2.5')*D
assert 4*maxH<A('.04')
assert minH/A('1.16')>A('.0065') and maxH/A('1.08')<A('.00865')
print("Rms momentum budget",fmt(m),"source deviation / P",fmt(src))
print("Four-time rate bounds",fmt(minH),fmt(maxH))
# SLOW is a bound per turn from monotonicity, no trajectory integration required.
def slow(n):
    h=one/128
    lo,hi=A('.0065'),A('.00865')
    lower=(n-1)-d
    upper=(n-1)+d
    # Integrate for unit length including the first interval. A frozen
    # extension to x<0 handles the displacement in the first turn.
    l=sum(k((lo*max(A(0),lower+i*h)).exp()) for i in range(128))*h
    u=sum(k((hi*(upper+(i+1)*h)).exp()) for i in range(128))*h
    return max(abs(pi/2-l),abs(pi/2-u))+(A('1.65')*d if n==1 else 0)
def kinetic(n):
    T1=pi*(n+1)/w
    T2=pi*pi*(n+1)/w**2
    time=min(A(4),(n+1)/A('1.08'))
    return time*(gpp+2*T1*gp+T1**2+T2+100)/P
spread=A('0')
mean=w*(one/2-2/pi**2)
early=pi*A('1.65')*(d+mean/2)
each=pi*A('1.65')*mean
print("Departure error",fmt(early),"each complete contact",fmt(each))
# Simpler invariant reference model. The extension after the last impulse
# changes the code but leaves the pointer distribution unchanged.
states=[]
for n in range(5):
    if n:spread+=slow(n)
    kin=kinetic(n)
    err=kin+early+each*n+spread
    success=1-err**2
    print("pass %d: kinetic, accumulated clock, success floor"%n,fmt(kin),fmt(spread),fmt(success))
    assert success>A(['.99990','.99932','.99869','.99669','.99234'][n])
    # Doubly safe time window with no need to observe x(s).
    start=(n+w+d)/A('1.08')
    stop=min(A(4),(n+1-w-d)/A('1.16'))
    assert start<stop
    print("    scaled time window %.7f to %.7f (endpoints shown rounded)"%(float(start),float(stop)))
# Code order (+, -), pointer 0,1,2. Check ideal reversible circuit.
X=np.eye(6)[[3,4,5,0,1,2]]
J=np.eye(6)[[0,3,4,1,2,5]]
assert np.array_equal(J.T,J) and np.array_equal(J@J,np.eye(6))
s=np.eye(6)[0]
for n in range(7):
    i=int(s.argmax())
    states.append((('+' if i<3 else '-'),i%3))
    s=J@X@s
assert [i for _,i in states]==[0,1,2,2,1,0,0]
print("Ideal orbit"," ".join(f"{j}{i}" for j,i in states))
# Universal family with a fixed coupling. Check constants, not just worked launches.
assert v(one)*A('.98') < v(A('.01').exp())
assert A('.01').exp()<A('1.011')
assert ee(A('.01').exp())>A('3.6')
assert (A('3.67')/3).sqrt()+A('2.5')/64 < 2
assert A('.02').exp()<A('1.03')
assert (pi/2)*A('1.16')<2 and pi**2*A('1.16')/4<3
assert pi*A('1.65')*(one/2+(one/2-2/pi**2)/2)<4
assert pi*A('1.65')*(one/2-2/pi**2)<2
assert pi*3/2<5
t=one.union(A('1.011'))
M0=mass*pi/2/k(one)
assert M0<10
f,g=(1+t*t).sqrt(),(1+4*t*t).sqrt()
k0=k(t)*M0/mass
slope=k0*(2-(2*t*t/f+4*t*t/g)/(2*f+g)-(t*t/f+4*t*t/g)/(f+g))
assert abs(slope)<2 and k0<A('1.65')
assert (200*one/1024+10*one/32)<1
assert 76*one/1024/10<A('.01')
print("Family calibration",fmt(M0),"coefficient 200/1024+10/32 < 1")
from fractions import Fraction as F
for R in (2,3,11,101,1001,10**6):
    e=F(1,10)
    width=e/(32*R)
    momentum=2**20*R**5/e**3
    density=(e/(64*R**2))**2
    assert 2*R*e/(64*R**2)==width
    assert 76*R/(momentum*width**2)<F(1,100)
    assert 200*R**3/(momentum*width**2)+10*R*width<e
    assert 1-3*width>2*width*R
    if R<=101: print("R=%d  w=%s  P=%s  D=%s"%(R,width,momentum,density))
