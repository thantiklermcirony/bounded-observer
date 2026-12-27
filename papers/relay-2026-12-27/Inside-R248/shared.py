"""Check phase covariance using the same unknown links at preparation and transport.
The ramp tests compare Fourier products with a finite, paired sine state.
"""
import numpy as np
from math import pi,cos,sin,exp
rng=np.random.default_rng(248247)
def prep(a,link):
    # Store a positive chosen envelope at rest while a residual amplitude moves right.
    tails=np.sqrt(np.cumsum(a[::-1]**2)[::-1])
    f=np.zeros(len(a),dtype=complex)
    residual=1+0j
    for j in range(len(a)-1):
        f[j]=residual*a[j]/tails[j]
        residual*=link[j]*tails[j+1]/tails[j]
    f[-1]=residual
    return f
def walk(f,link,t,angle=0.):
    x=f.copy()
    for j in range(t):
        new=np.r_[0,x*link[:len(x)]*np.exp(1j*j*angle)]
        new[:-1]+=x
        x=new/2
    return x
count=0
for t in range(2,38,2):
    for W in [2,3,8,28,63]:
        r=rng.random(W)+.02;r/=np.linalg.norm(r)
        z=np.exp(1j*rng.uniform(-pi,pi,W+t))
        D=np.r_[1,np.cumprod(z)]
        g=prep(r,z)
        assert max(abs(g-r*D[:W]))<1e-13
        v=walk(g,z,t)
        y=walk(r,np.ones_like(z),t)
        assert np.linalg.norm(v-y*D[:W+t])<2e-13
        count+=1
print(count,"static shared-link comparisons passed with spatially irregular phases.")
W=242;t=256
a=np.sin(pi*np.arange(1,W+1)/(W+1));a/=np.linalg.norm(a)
z=np.exp(1j*rng.uniform(-pi,pi,W+t))
x=walk(prep(a,z),z,t)
y=walk(a,z,t)
def paired(v,t):
    q=v[t//2:len(v)-t//2]
    return float(np.vdot(q,q).real)
print("One random link profile. Paired sine arrival at 256 ticks on 242 sites.")
print("Prepared with the transport links %.8f. Prepared without matching them %.8f."%(paired(x,t),paired(y,t)))
def ceiling(t,s):
    assert abs(s)*(t-1)<=pi
    return np.prod(np.cos((np.arange(t)-(t-1)/2)*s/2)**2)
print("t, phase increment per step, whole-front ceiling, paired sine with shared launch and no drift correction")
for t in [16,64,256,1024]:
    W=t
    a=np.sin(pi*np.arange(1,W+1)/(W+1));a/=np.linalg.norm(a)
    for s in [1/t,1/t**1.5,1/t**2]:
        c=ceiling(t,s)
        j=np.arange(t)
        val=np.prod(np.cos((np.linspace(-pi,pi,201)[:,None]+s*j)/2)**2,axis=1)
        assert max(val)<=c+1e-12
        assert c<=exp(-s**2*t*(t*t-1)/48)+1e-12
        f=walk(a,np.ones(2*t),t,s)
        p=paired(f,t)
        lower=1-pi**4*t/(16*(W+1)**2)-s**2*t*(t-1)*(2*t-1)/24
        assert lower-1e-12<=p<=c+1e-12
        print("%4d %.10f %.9f %.9f"%(t,s,c,p))
