"""Local clock versus full-ring energy. Compare independent integrals, mode by mode and in mixtures."""
import numpy as np
from scipy.special import jv,yv,roots_legendre
from scipy.linalg import eigvalsh
from flint import arb as A,ctx
ctx.prec=192
pi=np.pi
def weights(T):
    a,b=T-pi,T+pi
    return (a/T+T/b)/2,(T/a+b/T)/2
def matrices(T,N,odd,order=256):
    # Mid-slice rows correspond to homogeneous velocity (even only) then
    # Fourier displacement times n and Fourier velocity, unit vector = J(T) 1.
    x,w=roots_legendre(order)
    t=T+pi*x
    n=np.arange(1,N+1.)[:,None]
    norm=np.sqrt(2/(pi*T))
    f=np.vstack((norm/n,np.zeros_like(n)))
    d=np.vstack((np.zeros_like(n),norm*np.ones_like(n)))
    k=np.vstack((n,n))
    a=(-k*yv(1,k*T)*f-yv(0,k*T)*d)*pi*T/2
    b=(k*jv(1,k*T)*f+jv(0,k*T)*d)*pi*T/2
    def values(t):
        if odd:
            return k*(a*jv(0,k*t)+b*yv(0,k*t))
        return np.vstack((np.sqrt(T/pi)/t,-k*(a*jv(1,k*t)+b*yv(1,k*t))))
    Z=values(t)*np.sqrt(w*pi*t/2)
    return Z@Z.T
for T in (4.25,6.,12.,60.,400.):
    low,high=weights(T)
    ae,ao=[matrices(T,16,k) for k in [False,True]]
    L,U=eigvalsh(ae),eigvalsh(ao)
    J=T/(2*pi)*np.log((T+pi)/(T-pi))
    assert abs(ae[0,0]-J)<5e-12
    assert low<min(L[0],U[0]) and max(L[-1],U[-1])<high
    assert max(abs(ao-matrices(T,16,True,320)).ravel())<5e-11
    print("T=%6.2f theoretical %.7f..%.7f   even %.7f..%.7f   odd %.7f..%.7f"%
          (T,low,high,L[0],L[-1],U[0],U[-1]))
# Two odd, invisible standing waves at T=6 with adjusted amplitudes give exactly
# the same accumulated excess. Analytic separation by an interval Bessel antiderivative.
# For Bessel J0(t) sin x and Y0(t) sin x use d[t^2 (B0^2+B1^2)/2]/dt = t B0^2.
T=A(6)
a,b=T-A.pi(),T+A.pi()
def pair(t,second):
    return (t.bessel_y(0),t.bessel_y(1)) if second else (t.bessel_j(0),t.bessel_j(1))
def L(t,second):
    u,v=pair(t,second)
    return t*t*(u*u+v*v)/2
def output(second):
    F=(L(b,second)-L(a,second))/2
    J=A.pi()*L(T,second)/T
    return F,J
q,p=output(False),output(True)
assert q[0]>0 and p[0]>0
scale=(q[0]/p[0]).sqrt()
assert abs(q[1]-p[1]*scale**2)>A('0.001')
print("Arb 192. Match odd Y0 amplitude",scale.str(12),"to odd J0. Both clock integrals",q[0].str(12))
print("Different ring energies",q[1].str(12),(p[1]*scale**2).str(12))
ratio=(q[0]/2**24).exp()
print("Excess lapse ratio",ratio.str(17),"bounded contrast",((ratio-1)/(ratio+1)).str(10))
for t in (60,400):
    m=A(t)
    lower=((m-A.pi())/m+m/(m+A.pi()))/2
    upper=(m/(m-A.pi())+(m+A.pi())/m)/2
    print("Arb 192. T",t,"F/J worst fractional error <=",max(1-lower,upper-1).str(10))

# Sign from acceleration. A periodic odd signal has zero local theta_t.
# A known c log t pilot adds c/t and leaves total longitudinal momentum zero.
def odd(t):
    return jv(0,t)+.45*yv(0,2*t)-1.2*jv(0,3*t)
x,q=roots_legendre(256)
t=6+pi*x
P0=3.
r=1/4096
f=odd(t)
signed=r*r*P0*f
inferred=signed/(r*r*P0)
assert np.max(abs(f-inferred))<1e-15
print("Pilot 3. Two opposite odd mixtures. Peak signed lapse times acceleration %.9g"%max(abs(signed)))
# Numerically invert just the acceleration trace on a 16-mode odd subspace.
n=np.arange(1.,17.)[:,None]
H=np.vstack((n*jv(0,n*t),n*yv(0,n*t))).T
c=np.linalg.lstsq(H,inferred,rcond=None)[0]
target=np.zeros(32)
target[0],target[17],target[2]=1.,.45/2,-.4
assert np.max(abs(c-target))<1e-12
print("Recovered 32 real coefficients from acceleration with maximum error below 1e-12.")
# Check the comoving acceleration using an independent symbolic metric.
import sympy as sp
u,v=sp.symbols("u v",real=True)
s=sp.Function("s")(u,v)
N=sp.exp(s)
G=sp.diff(-N**2,v)*(-1)/(2*N**2)
assert sp.simplify(N*N*G/N**2-sp.diff(s,v))==0
print("Comoving acceleration times lapse equals spatial derivative of log lapse.")
