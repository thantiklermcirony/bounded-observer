"""One-station reconstruction in areal time. Numerical tests separate from proof."""
import numpy as np
from scipy.special import jv,yv
from numpy.polynomial.legendre import leggauss
from flint import arb as A,ctx
from math import pi
ctx.prec=192
one=A(1)
assert (one/2).exp()<6-A.pi()
assert (one/2).exp()<1+A.pi()/2
late=2+A(8).log()+8*A(8).log()*A(15)/8
assert late<36
print("Arb 192. Absolute weight: early 2, late at most",late.str(10))
print("Latest area time", (8+A.pi()).str(13))
def sample(T,R,N):
    u,w=leggauss(N)
    v=2*pi*np.arange(2*N)/(2*N)
    d=R*np.sqrt(1-u[:,None]**2)
    return np.sqrt(T*T+2*T*d*np.cos(v)+d*d),(w/(4*N))[:,None]
def test(T,R,N,nmax):
    rad,W=sample(T,R,N)
    assert abs((W+0*rad).sum()-1)<1e-13
    a=abs((W*np.log(rad)).sum()-np.log(T))
    for k in range(1,nmax+1):
        for f in [jv,yv]:
            obs=(W*f(0,k*rad)).sum()
            pred=f(0,k*T)*np.sinc(k*R/pi)
            a=max(a,abs(obs-pred))
    return a
for T in (5.5,6.75,8.):
    for R in (pi,pi*.75):
        a=test(T,R,72,16)
        assert a<2e-13
        print("T=%.2f radius/pi=%.2f: log, J0 and Y0 through 16 agree within 2e-13."%(T,R/pi))
u,q=leggauss(36)
centres=7+u
rho=15/16*(1-u*u)**2
drho=-15/4*u*(1-u*u)
Aweights=q*((2+np.log(centres))*rho+centres*np.log(centres)*drho)
assert abs(sum(Aweights)-1)<1e-12 and abs(Aweights@np.log(centres))<1e-12
z=(u+1)/2
te=np.r_[np.exp(z/4),np.exp((1+z)/4)]
ew=np.r_[1.5*q*3*z*(1-z),-.5*q*3*z*(1-z)]
assert abs(ew.sum()-1)<1e-13 and abs(ew@np.log(te))<1e-13
print("Late integral of absolute centre weight (quadrature) %.6f"%sum(abs(Aweights)))
# For initial velocity m F, a nonzero log drift is present.
def coeff(n):
    I=lambda j:np.sinc(j/2)/2
    return 2*pi/5*(-1.)**n*(10*I(n)+sum(c/2*(I(n+j)+I(n-j)) for j,c in [(2,15),(4,6),(6,1)]))
n=np.arange(1.,401.)
def trace(t,m,limit=400):
    j=n[:limit]
    a=(-yv(1,j)*j-yv(0,j)*m)*pi/2
    b=(jv(1,j)*j+jv(0,j)*m)*pi/2
    return 2*pi*(1+m*np.log(t))+2*np.dot(coeff(j),a[:,None]*jv(0,j[:,None]*t)+b[:,None]*yv(0,j[:,None]*t))
for m in (-.2,0.,.35):
    assert max(abs(trace(te,m)))<1e-10
# Direct check of the two time integrations on a reduced band.
for m in (0.,.35):
    value=0.
    for T,p in zip(centres,Aweights):
        rad,W=sample(T,pi,48)
        value+=p*(W*trace(rad.ravel(),m,12).reshape(rad.shape)).sum()
    assert abs(value-2*pi)<1e-9
    print("Velocity factor %+.2f. Late reconstructed mean on 12 modes %.9f, early on 400 below 1e-10."%(m,value))
for width in [pi,1.9*pi,1.999*pi]:
    h=(pi-width/2)/2
    assert h>0 and pi-h>width/2
    print("Width/pi %.3f  hidden bump half width %.8f  causal margin %.8f"%(width/pi,h,pi-h-width/2))
# Inverse check. With displacement zero and velocity cos x on the middle slice,
# the true arc average vanishes. Test both averaging rules on both equations.
T=6.
def drift(t):
    return (jv(0,T)*yv(0,t)-yv(0,T)*jv(0,t))*pi*T/2
for R in (1.,.5,.1):
    t,w=sample(T,R,48)
    tab=[]
    for f in [drift,lambda t:np.sin(t-T)]:
        tab.extend([float(np.sum(w*f(t))),float(q@f(T+R*u)/2)])
    assert abs(tab[0])<1e-13 and abs(tab[3])<1e-13
    assert tab[1]<0<tab[2]
    print("Radius %.2f. Wave then flat. Radial / uniform station estimates %+.9f %+.9f %+.9f %+.9f"%(R,*[0. if abs(x)<1e-13 else x for x in tab]))
assert abs(tab[1]/R**2+1/(6*T))<1.e-4
