"""R70 signed detector: relative stress transport and a finite precharge falsifier."""
import numpy as np
from scipy.special import roots_legendre, jv, yv, ndtr
from flint import arb as R,ctx
import sympy as sp
ctx.prec=192
p=R.pi()
k=R(2)**-24
L=R(2)**-27
S=k*L**2
B=S*2*38**2
D=B*((R(144)-1)/2+22)
assert D<R("9e-19")
print("Arb 192. Sufficient preload per coordinate length", B.str(10))
print("Upper bound on added log comparison from 1 through 12", D.str(10))
# Null pressure does not enter the transverse Einstein equation.
t=sp.Symbol("t",positive=True)
sig=sp.Function("sigma")
x=sp.Symbol("x")
coords=(t,x,sp.Symbol("y"),sp.Symbol("z"))
v=sig(t,x)
g=sp.diag(-sp.exp(2*v),sp.exp(2*v),t,t)
g1=g.inv()
def C(a,b,c):
    return sp.simplify(sum(g1[a,m]*(g[m,b].diff(coords[c])+g[m,c].diff(coords[b])-g[b,c].diff(coords[m]))/2 for m in range(4)))
Z={(a,b,c):C(a,b,c) for a in range(4) for b in range(4) for c in range(4)}
def ric(i,j):
    return sp.simplify(sum(Z[a,i,j].diff(coords[a])-Z[a,a,i].diff(coords[j])+
                          sum(Z[a,a,b]*Z[b,i,j]-Z[a,i,b]*Z[b,j,a] for b in range(4)) for a in range(4)))
ricci=sp.Matrix(4,4,ric)
Ein=ricci-g*sp.trace(g1*ricci)/2
a=v.diff(t)/t+1/(4*t**2)
b=v.diff(x)/t
c=sp.exp(-2*v)*t*(-v.diff(t,2)+v.diff(x,2)+1/(4*t**2))
expected=sp.Matrix([[a,b,0,0],[b,a,0,0],[0,0,c,0],[0,0,0,c]])
assert all(sp.simplify(z)==0 for z in Ein-expected)
print("Metric check. All Einstein components agree with the two constrained densities and transverse pressure.")
# Spatial profile f(x)=1+cos(2 pi x), |x|<=1/2.
b=(R(1)/8).exp()
r=b-1
M=r*r/2+r**3/3
Fsum=R(0)
for n in range(1,11):
    f=8*p**2*(R(n)/2).sin()/(n*(4*p**2-n**2))
    margin=1-n*n*M
    assert margin>0 and f>0
    Fsum+=(f*(R(3)/4)*margin*n/b)**2/n
smin=k*L*(Fsum/(2*p*2**24)).sqrt()
Wcap=S*9/16
zmax=(2*p*B+Wcap)/smin
pmin=(zmax/R(2).sqrt()).erfc()/2
assert R("0.236")<pmin<R("0.237")
print("First ten modes. Lower bound on stream exchange standard deviation",smin.str(12))
print("Absolute first-ramp mean exchange upper",Wcap.str(10))
print("Gaussian threshold upper",zmax.str(11),"forbidden mass lower",pmin.str(12))
ratio=(5*smin-Wcap)/(2*p*B)
assert (R(5)/R(2).sqrt()).erfc()/2>R("1e-7")
assert ratio>R("6.95")
print("Necessary preload factor to get the tail below 1e-7 exceeds",ratio.str(10))
# Independent derivative quadrature, both temporal basis functions.
pi=np.pi
def emittance(nmax,order):
    n=np.arange(1.,nmax+1.)
    f=8*pi*pi*np.sin(n/2)/(n*(4*pi*pi-n*n))
    d=-1j*n-.5
    a=(-n*yv(1,n)-d*yv(0,n))*pi/2
    b=(n*jv(1,n)+d*jv(0,n))*pi/2
    xx,ww=roots_legendre(order)
    q=(xx+1)/4
    t=np.exp(q/4)
    w=ww/4*1.5*6*q*(1-q)
    assert abs(w.sum()-.75)<1e-13
    nt=n[:,None]*t
    dg=-n[:,None]*(a[:,None]*jv(1,nt)+b[:,None]*yv(1,nt))
    vv=(f**2*abs(dg@w)**2/n).sum()/(2*pi*2**24)
    return np.sqrt(vv)*2**(-51)
sd=emittance(256,64)
assert abs(emittance(256,96)/sd-1)<1e-11
assert sd>float(smin)
print("Numerical 256-mode standard deviation %.9g"%sd)
# Semiclassical evolution with d scaled by lambda and stream changes by S.
# Fourier differentiation of the periodic coordinate. The stream energy is U0+du.
def run(N,steps):
    x=np.arange(-N//2,N//2)*2*pi/N
    f=np.where(abs(x)<=.5,1+np.cos(2*pi*x),0.)
    k0=np.fft.fftfreq(N,1/N)
    k0[N//2]=0
    def dx(A):
        return np.fft.ifft(1j*k0*np.fft.fft(A)).real
    def rhs(t,Y):
        m=4*np.log(t)
        H=36*m*(1-m)/t
        u,v,U,V,A=Y
        ux,vx,Ux,Vx=dx(Y[:4])
        return np.stack((vx+(H*f-u)/t,ux,Vx-H*f*u,Ux-H*f*v,U+t*(u*u+v*v)/2))
    Y=np.zeros((5,N))
    dt=(np.exp(.125)-1)/steps
    for j in range(steps):
        t0=1+j*dt
        a=rhs(t0,Y)
        b0=rhs(t0+dt/2,Y+dt*a/2)
        c0=rhs(t0+dt/2,Y+dt*b0/2)
        d0=rhs(t0+dt,Y+dt*c0)
        Y=Y+dt*(a+2*b0+2*c0+d0)/6
    u,v,U,V,A=Y
    te=np.exp(.125)
    deficit=-2*pi*U.mean()
    force=np.max(abs(f*v*9/te))
    repaired=np.max(abs(dx(A)-(V+te*u*v)))
    assert np.max(abs(V)-U)<2*38**2
    assert abs(deficit)<9/16 and force>.5
    assert abs(np.sum(V+te*u*v))<1e-9
    return deficit,force,repaired
values=[]
for N in [256,512,1024]:
    D0,F0,err=run(N,N//4)
    print("Grid %4d. Mean exchange / S %.7f. Peak missing force / S %.4g. Repaired spatial constraint error / S %.4g"%(N,D0,F0,err))
    values.append((D0,F0,err))
assert values[-1][2]<1.e-4 and values[-1][2]<values[0][2]
assert abs(values[-1][0]-values[-2][0])<5e-6
mu=D0*2**(-78)
print("Ideal work model. Numerical forbidden mass %.7f"%ndtr((mu-2*pi*float(B))/sd))
# Verify the R70 final characteristic function for the compact spatial profile.
n=np.arange(1.,257.)
f=8*pi*pi*np.sin(n/2)/(n*(4*pi*pi-n*n))
d=-1j*n-.5
a=(-n*yv(1,n)-d*yv(0,n))*pi/2
b=(n*jv(1,n)+d*jv(0,n))*pi/2
x,w=roots_legendre(160)
z=(1+x)/2
q=np.r_[np.exp(z/4),np.exp((z+1)/4)]
W=np.r_[1.5*3*w*z*(1-z),-.5*3*w*z*(1-z)]
mode=a[:,None]*jv(0,n[:,None]*q)+b[:,None]*yv(0,n[:,None]*q)
scale=np.sqrt(2*pi*n*2**24)
Bz=-f*(mode@W)/scale
J=lambda j:np.sinc(j/2)/2
F=2*pi/5*(-1)**n*(10*J(n)+sum(c/2*(J(n+m)+J(n-m)) for m,c in [(2,15),(4,6),(6,1)]))
alpha=scale*F*(1+.5j/n)
m=2*(Bz@alpha).real
assert abs(m-2*pi)<1.e-10
var=np.sum(abs(Bz)**2)
assert var<4.82e-8
print("256 modes. Smeared final mean %.10f, variance %.7g, sign error %.7g."%
      (m,var,-np.expm1(-2*var/64)/2))
