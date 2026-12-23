"""The entire future in one homogeneous model. Interval propagation in volume time."""
from flint import arb as A, ctx
ctx.prec=160
one=A(1)
pi=A.pi()
P=2**54
L=2**66
D=A(2)
w=one/4096
d=w/2
gap=A('7.1833')
eps=A('0.0000001')
def fmt(t):return t.str(12)
def ends(t):return "["+fmt(t.lower())+", "+fmt(t.upper())+"]"
assert (2**79)*P==2*L**2
assert gap<8 and gap/4<A('1.80')
assert one/A(2).sqrt()+one/A(5).sqrt()>A('1.15')
# Bootstrap through x=3. Energy and stress divided by P.
gp=3*pi/(2*d*A(5).sqrt())
gpp=9*pi**2/(4*d*d)
M=gp+3*pi**2/(4*w*w)
boundK=((2*P*M+M*M)*(1/(A(P)-8)+1/(2*A(P)-8))+24+3*pi/(2*w))/P
boundE=(2*M+16+3*pi/(4*w)+2)/P
assert boundK<eps and boundE<eps
assert 9/(D.sqrt()*(3*(3-eps)).sqrt())<A('2.13')
assert 6*(A('1.5')+eps)/(3*(3-eps)).sqrt()<A('3.01')
assert 6*A('3.01')/(3*(3-eps)).sqrt()<A('6.03')
print("Arb 160 bits, P=2^54. Rms launch and evolution ceiling",fmt(gp),fmt(M))
print("Energy and pressure residuals, second per inverse scale squared",fmt(boundE),fmt(boundK))
box=one.union(A(0))
sym=one.union(A(-1))
def coeff(u,z,S):
    b=(-4*z/3).exp()
    n=u**4*b
    f,g=(1+n).sqrt(),(4+n).sqrt()
    W=(3*(f+g+eps*sym)+S*S*u**6).sqrt()
    j=1/f+1/g
    k=3*gap/((2*f+g)*(f+g))
    return 6*S*u*u/W,6*b*(j+eps*sym)/W,6*b*j/W,k
def sweep(N):
    h=one/N
    z,S,x,angle=[A(0)]*4
    cross=None
    for i in range(N):
        # The solution in this step is in the monotone box by the global
        # derivative bounds. Integrate the whole interval of possible slopes.
        t=box*h
        dz,ds,dc,k=coeff(1-h*i-t,z+A('6.03')*t,S+A('3.01')*t)
        dx=dc/D.sqrt()
        last=x
        z+=h*dz
        S+=h*ds
        x+=h*dx
        if not (x<1-d or last>1+d):
            seg=angle+t*dx*k
            cross=seg if cross is None else cross.union(seg)
        angle+=h*dx*k
    return x,cross
for steps in (2048,16384,65536):
    # x is bounded uniformly for any admissible feedback. The same interval
    # times sqrt(2/8) encloses the high-density branch as its equations for
    # z,S have the very same differential inclusions.
    x,cross=sweep(steps)
    print(steps,"cells: total path D=2",ends(x),"D=8",ends(x/2))
    print("Clock angle when the packet passes one turn",ends(cross))
    assert 1+w+d<x<2-w-d and w+d<x/2<1-w-d
# Global conditions for transport errors at every later time.
T1=2*pi/w
T2=2*pi*pi/w**2
kin=(gpp+2*T1*gp+T1*T1+T2+64)*2*A('1.6')/P
assert A('1.47')<x<A('1.48')
assert 2*A('1.15')>A('2.13') and A('1.48')<A('1.6')
u64=(1+(3*D*(3-eps)).sqrt()*32)**(-one/3)
assert x.lower()-A('2.13')*u64>1+w+d
assert x.lower()/2-A('2.13')*u64>w+d
print('After s=64, remaining distance below',fmt(A('2.13')*u64))
mu=w*(one/2-2/pi**2)
start=pi*A('1.8')*(d+mu/2)
contact=pi*A('1.8')*mu
timing=abs(cross-pi/2).upper()
err=kin+start+contact+timing
print("Dispersion",fmt(kin),"departure",fmt(start),"return",fmt(contact),"timing",fmt(timing))
print("Uniform wrong-answer ceilings. D=2",fmt(err**2),"D=8",fmt((kin+start)**2))
assert err<A('.001951') and err**2<A('0.000004') and (kin+start)**2<A('0.000001')
assert u64*A('2.13')<A('.414')
# A splitting I+X rotates the bit by a half-period, up to a common phase.
import numpy as np
X=np.array([[0.,1.],[1.,0.]])
U=(np.eye(2)-X)/2-(np.eye(2)+X)/2
Q=np.diag([1.,0.])
assert np.allclose(U.T@Q@U,np.eye(2)-Q)
print("Unprotected control. Half-turn exchanges the two pointer outcomes.")
