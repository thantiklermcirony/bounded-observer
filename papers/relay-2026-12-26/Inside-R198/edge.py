"""A spectral edge with no atom and retrieval of the soft coefficient."""
import numpy as np
from math import pi,atan,atanh,log,sqrt
from functools import lru_cache
@lru_cache(None)
def rule(n):return np.polynomial.legendre.leggauss(n)
def grid(l,h,n):
    t,w=rule(n)
    return l+(h-l)*(t+1)/2,w*(h-l)/2

# Exact density x*Gamma on [0,1]. S=Gamma.
gamma=.4
def inverse(eta,detuning):
    X=gamma*.5*np.log1p(eta**(-2))
    Y=detuning/eta-gamma*atan(1/eta)
    return eta*complex(Y,1+X)
for i in (2,6,12,24,48):
    h=10.**(-i)
    L=log(1/h)
    g=1/inverse(h,0)
    shifted=1/inverse(h,.2)
    print("Width 1e-%d. Resonant score %.6f. Detuned score %.3e. Resonant return %.3e."%
          (i,-h*g.imag,-h*shifted.imag,abs(g)))
assert abs(-gamma*L*h*g.imag-1)<.03
assert abs(shifted.real-5)<1e-9

# c-width positive kernel. Integrate in log energy to resolve both scales.
def kernel(eta,c,n=64):
    p,w=grid(-36,36,n*8)
    t=np.exp(p)
    wt=w*(c*c-1)*t*t/((1+t*t)*(c*c+t*t)*log(c))
    return eta*t,wt
for h in (1.,.1,.01,.001,1.e-6):
    for c in (1.25,2.,5.,10.):
        x,w=kernel(h,c)
        mean=pi*(c-1)*h/(2*log(c))
        assert abs(w.sum()-1)<1e-11 and abs(w@x/mean-1)<1e-11
        for s in (.03,.5,7):
            estimate=w@np.exp(-s*x)
            assert abs(estimate-1)<=s*mean+1.e-13
print("20 kernel normalizations and first moments. 60 finite coefficient bounds.")

# E(p)=sqrt(1+p^2), alpha=-1/2, normalized current and exp(-r^2) cutoff.
# mu is the polar cosine. Xdir is per solid angle; Y is the correction to
# the inverse real part divided by eta, excluding constant detuning.
def test(P,mu,h,c=2.):
    w0=np.hypot(1,P)
    v=P/w0
    z,w=grid(log(h)-25,log(7.),480)
    r=np.exp(z)
    R=np.sqrt(w0*w0+r*r-2*P*r*mu)
    x=r*(1+(r-2*P*mu)/(R+w0))
    measure=w*r*r*np.exp(-2*r*r)*P*P*(1-mu*mu)/(w0*R)
    X=measure@(1/(x*x+h*h))
    Y=-measure@(h/(x*(x*x+h*h)))
    diff=measure@((c*c-1)*h*h/((x*x+h*h)*(x*x+(h*c)**2)))/log(c)
    expected=v*v*(1-mu*mu)/(1-mu*v)**2
    return X,Y,diff,expected
for P in (.18,.55,1.1,1.65):
    for mu in (-.86,-.35,0.,.5,.92):
        X,Y,d,g=test(P,mu,1e-8)
        assert abs(d/g-1)<1e-5 and abs(Y/g+pi/2)<1.e-4
print("20 massive recoil coefficients and inverse real parts checked.")
for h in (.1,.01,.001,.0001,1.e-6):
    P=.75;mu=.7
    a,b=[sqrt(test(P,c,h)[2]) for c in (mu,-mu)]
    estimate=(a-b)/(a+b)
    print("Width %.1e. Opposite-ray projection %.8f. Target %.2f."%(h,estimate,.42))
assert abs(estimate-.42)<2.e-6
for P in (.3,.9,1.5):
    v=P/np.hypot(1,P)
    z,w=grid(-1,1,48)
    total=2*pi*sum(a*test(P,b,1.e-8)[2] for a,b in zip(w,z))
    assert abs(total/(8*pi*(atanh(v)/v-1))-1)<1.e-5
print("Three integrated soft slopes agree with the rapidity expression.")
