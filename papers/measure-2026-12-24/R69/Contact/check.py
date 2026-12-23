"""Validated single encounter on a circle. Arb & Acb 160-bit directed enclosures."""
from flint import arb as A, acb as C, acb_mat as Mat, ctx
ctx.prec=160
pi=A.pi()
one=A(1)
P=2**34
w=one/64
d=w/2
pitch=2*pi
M=1024
N=512
step=2*w/M
h0=((A(2).sqrt()+A(5).sqrt())/(3*2**14)).sqrt()
v0=1/A(2).sqrt()+1/A(5).sqrt()
c0=h0/v0
def box(a,b):return A(str(a)).union(A(str(b)))
def fmt(x): return x.str(11)
def functions(alpha):
    a=alpha.exp()
    f=(1+a*a).sqrt()
    g=(1+4*a*a).sqrt()
    v=(1/f+1/g)/a
    k=-15*a*a/((2*f+g)*(f+g))
    return a,f,g,v,k
# Stress chapter supplies H(0), H,J, alpha, rho and pressure bounds.
a,f,g,v,k=functions(box(0,.01))
l=1+(a*a/f**3+4*a*a/g**3)/(1/f+1/g)
dk=k*(2-(2*a*a/f+4*a*a/g)/(2*f+g)-(a*a/f+4*a*a/g)/(f+g))
assert v>A('1.13') and abs(k)<A('.84') and abs(dk)<A('.60')
assert v0/v<A('1.02') and abs(l*v0/v)<A('1.70')
H=box(.0083,.009)
dd=(-3*H*H+box(.00010,.00023)+l*H*H)/v**2
assert abs(dd)<A('.00013')
end=1+w+d
assert end<A('1.13') and c0*end<A('.01')
alpha_err=A('1e-6')*end/v0+A('.00013')*end**2/2
# Includes comparing x to the packet coordinate y, and cell midpoint errors.
de=alpha_err+c0*(d+1/(2*N))
assert de<A('.00014')
print("Arb 160 bits. Radius 1/64, launch half width 1/128, 1024 cells per contact.")
print("Uniform log-scale comparison",fmt(de))
# Bound derivatives of the unitary along one characteristic, accounting for departure.
T1=A('1.02')*(pi/2)*4/w
T2=A('1.02')*(pi/2)*4*pi/w**2
gp=3*pi/(2*d*A(5).sqrt())
gpp=9*pi*pi/(4*d*d)
assert gp<1024
kin=(gpp+2*T1*gp+T1**2+T2+25)/P
assert kin<A('0.00006')
print("Nonlinear kinetic evolution norm allowance",fmt(kin))
# Stable flag retention window. No second passage for x in [1+w+d,2-w-d].
assert A('1.13')*A('.91')>end and A('1.16')<2-w-d
def pulse_primitive(t): return (t+(pi*t).sin()/pi)/2
def cumulative(t):
    # integral of 8/(5d) cos^6(pi u/(2d)) du from 0 to t*d
    return t/2+(15*(pi*t).sin()+3*(2*pi*t).sin()+(3*pi*t).sin()/3)/(20*pi)
def diag(z):
    a=C(0,-z).exp()
    b=a.conjugate()
    return Mat([[a,0,0,0],[0,a,0,0],[0,0,b,0],[0,0,0,b]])
def swap(z):
    a,b=z.cos(),C(0,-z.sin())
    return Mat([[a+b,0,0,0],[0,a,b,0],[0,b,a,0],[0,0,0,a+b]])
plus=Mat([[one/2],[one/2],[one/2],[one/2]])
def ref(y):
    alpha=c0*max(A(0),y)
    a,f,g,v,k=functions(alpha)
    return v0/v,k
def cell(n,i,fixed):
    y=n-w+i*step
    r,k=ref(y+step/2)
    t=-1+2*one*i/M
    theta=(r if fixed else 1)*pi/2*(pulse_primitive(t+2*one/M)-pulse_primitive(t))
    h=diag(k*step/2)
    return h*swap(theta)*h
def evaluate(fixed):
    # Propagate the final map backwards by right multiplication. Reuse it
    # at each launch position instead of preparing a different clock.
    U=diag(0)
    for i in reversed(range(M)):U=U*cell(1,i,fixed)
    free=sum(ref(w+(1-2*w)*(2*i+1)/(2*N))[1] for i in range(N))*(1-2*w)/N
    U=U*diag(free)
    psum,wsum=A(0),A(0)
    for i in reversed(range(M//4,M)):
        U=U*cell(0,i,fixed)
        if i<3*M//4:
            t=(i*step-w)/d
            mass=cumulative(t+step/d)-cumulative(t)
            assert mass>0
            y=U*plus
            pr=sum(abs(y[j,0]-y[j+1,0])**2 for j in (0,2))/2
            psum+=mass*pr
            wsum+=mass
    assert wsum.contains(1) and psum.rad()<A('1e-32')
    # Sum of contact angles <= pi * 1.02. The kick split error uses the
    # drift norm times step times angle, including both pulse passages.
    drift=A('.60')*de*end
    speed=A('1.70')*de*pi if fixed else A(0)
    split=2*A('.84')*step*pi*A('1.02')
    bins=A('.84')*step
    total=kin+drift+speed+split+bins
    print(("Constant" if fixed else "Speed weighted")+" contact. Quadrature",fmt(psum))
    print("Drift",fmt(drift),"strength",fmt(speed),"kick",fmt(split),"bins",fmt(bins))
    print("Probability strictly between",fmt(psum-total),fmt(psum+total))
    assert psum-total>A('.51') and psum+total<A('.55')
    return psum,total
weighted,err=evaluate(False)
fixed,errfixed=evaluate(True)
assert weighted-err>A('.52630') and weighted+err<A('.52695')
assert fixed-errfixed>A('.52534') and fixed+errfixed<A('.52743')
print("With the same masses on both labels, the minus probability vanishes exactly.")
