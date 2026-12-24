"""Lower bounds from near and remote states of an eleven-site, two-rail ring."""
from math import pi,cos,sin,sqrt,acos
import numpy as np

L=11
lam=cos(pi/12)
def kernel(t):
    return abs(np.exp(-2j*pi*t*np.arange(L)/L).mean())
def overlap(t):return kernel(t)*kernel(2*t)
assert abs(overlap(0)-1)<1e-12 and overlap(1)<1e-25

def cap(t,width):
    q=overlap(t+1)
    a=min(1,lam*q)
    b=min(1,q*cos(width*t/2))
    return max(0,b*sqrt(max(0,1-a*a))-a*sqrt(max(0,1-b*b)))**2
for W in (0,.25,.5,1.,2.,4.,10.,100.):
    end=1 if W==0 else min(1,2*acos(lam)/W)
    ts=-np.linspace(0,end,2001)
    k,t=max((cap(t,W),t) for t in ts)
    print(f'width {W:6.2f}   test delay {t:+.8f}   near error at least {k:.8e} (rounded)')
    assert k>0 and k<1
assert abs(cap(-1,0)-(1-lam**2))<1e-12

# Direct check of the geometric inequality on finite random pure vectors.
rng=np.random.default_rng(721)
vec=lambda: rng.normal(size=12)+1j*rng.normal(size=12)
for _ in range(3000):
    w,u=vec(),vec()
    w/=np.linalg.norm(w)
    u/=np.linalg.norm(u)
    a=np.linalg.norm(w[:6])
    b=abs(np.vdot(w,u))
    F=np.linalg.norm(u[:6])**2
    floor=max(0,b*sqrt(1-a*a)-a*sqrt(1-b*b))**2
    assert 1-F+2e-14>=floor
print('3000 finite projection inequalities passed.')