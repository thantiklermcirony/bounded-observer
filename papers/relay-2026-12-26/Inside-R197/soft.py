"""Analytic boundary of the matter self-energy, with the normalized linear current."""
import numpy as np
from functools import lru_cache
from math import pi,sqrt

@lru_cache(None)
def rule(n):return np.polynomial.legendre.leggauss(n)
def grid(l,h,n):
    t,w=rule(n)
    return l+(h-l)*(t+1)/2,w*(h-l)/2

A=4.
def energy(P):
    return np.sqrt(1+A*P*P)
def radius(P):
    return max(0.,2*(A*P-energy(P))/(A-1))
def poles(P,r):
    return (energy(P)+(A-1)*r/2)/(A*P)

# Angular variable u = cosine. Change variables to the recoil energy R.
def angular(P,r):
    gamma=1/(2*A*P*r)
    R0=energy(P)-r
    u=poles(P,r)
    lo=energy(P-r)-R0
    hi=energy(P+r)-R0
    d1,d2,d3,d4=(hi**j-lo**j for j in range(1,5))
    return ((1-u*u)*(np.log(hi)-np.log(lo))
         +2*u*gamma*(2*R0*d1+d2/2)
         -gamma**2*(2*R0**2*d2+4*R0*d3/3+d4/4))

def direct(P,r):
    u,w=grid(-1,1,880)
    R=np.sqrt(1+A*(P*P+r*r-2*P*r*u))
    return A*P*r*np.sum(w*(1-u*u)/(R*(R+r-energy(P))))

def result(P,eps,n=144):
    z=P+1j*eps
    cuts=sorted(set([0.,radius(P),.3,.7,2.,6.]))
    S=0j
    for l,h in zip(cuts[:-1],cuts[1:]):
        r,w=grid(l,h,n)
        S+=np.sum(w*r*r*np.exp(-2*r*r)*angular(z,r))
    return 2*pi*A*z/energy(z)*S

def boundary(P):
    r,w=grid(0,radius(P),200)
    return 2*pi*pi*A*P/energy(P)*np.sum(w*r*r*np.exp(-2*r*r)*(1-poles(P,r)**2))

for p in (.20,.27,.31,.4,.55):
    z=p+.023j
    for r in (.02,.08,.15,.29,.38,.51,1.,1.6):
        assert abs(direct(z,r)-angular(z,r))<1.e-9
print("40 direct angular integrals agree with the complex logarithm formula.")
print("Matter speed parameter 2. Velocity reaches one at momentum %.9f."%(1/sqrt(12)))
for p in (.20,.27,.31,.4,.55):
    target=boundary(p)
    val=result(p,1.e-8).imag
    check=result(p,1.e-8,225).imag
    assert abs(target-check)<5.e-7 and abs(val-check)<1.e-8
    assert (target>0)==(p>1/sqrt(12))
    print("P=%.2f. Emitted radii up to %.6f. Imaginary self-energy %.7f. Boundary %.7f."%(p,radius(p),val,target))
# Independent check of the speed-one angular contacts.
for a in (1.01,1.2,1.5,2.,4.):
    P0=1/(a*sqrt(a*a-1))
    assert abs(a*a*P0/np.hypot(1,a*P0)-1)<1.e-13
print("Five analytic velocity thresholds checked.")
