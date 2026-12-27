"""Direct principal-symbol tests for the tension mixture."""
import numpy as np
from math import sqrt
rng=np.random.default_rng(2421)
def check(E,Z,ds,w):
    C=np.diag([E,-Z])
    def direct(D,s):
        # Direct finite polynomial coefficients of det(DI-C(t)).
        # Time and axial variations are evaluated separately.
        direction=np.eye(2)[:,s]
        def coeff(k):
            sign=1 if k==0 else -1
            M=np.diag([sqrt(E),sqrt(Z)])
            def val(t):
                grad=M+t*np.outer(direction,np.eye(2)[:,k])
                return np.linalg.det(D*np.eye(2)-grad@np.diag([1.,-1.])@grad.T)
            e,a,b=val(0.),val(.75),val(-.75)
            return ((a-b)**2/(16*e)-(a+b)/2+e)/(.75**2*sqrt(e))
        return np.array([coeff(0),-coeff(1)])
    t=w*ds/np.sqrt((ds-E)*(ds+Z))
    p=t/sum(t)
    r=(ds-E)/(ds+Z)
    hm,am=1/sum(p/r),sum(p*r)
    for s,z in enumerate((hm,am)):
        u,v=sum(q*direct(d,s) for q,d in zip(w,ds))
        assert abs(v/u-z)<1e-10
    assert abs(am/hm-1-sum(p[i]*p[j]*(r[i]-r[j])**2/(r[i]*r[j])
        for j in range(len(ds)) for i in range(j)))<1e-12
    if max(ds)-min(ds)==0:
        assert abs((E+hm*Z)/(1-hm)-ds[0])<1e-10
    return hm,am
for _ in range(120):
    ds=rng.uniform(.55,2.8,rng.integers(2,7))
    w=rng.uniform(.01,1,ds.size)
    h,a=check(.5,1.2,ds,w)
    assert a>h
    h,a=check(.25,.7,ds*0+ds[0],w)
    assert abs(a-h)<1e-12
print("240 independent biased mixtures checked, including 120 degenerate distributions.")
h,a=check(.5,.5,np.array([.75,1.25]),np.array([.5,.5]))
print("Two-tension challenger. Squared speeds %.8f and %.8f, relative gap %.8f."%(h,a,a/h-1))
print("Single-tension reference. Both squared speeds equal 1/3.")
