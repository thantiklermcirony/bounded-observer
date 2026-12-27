"""Finite delay designs, negative controls and an energy-conserving qubit readout."""
from math import pi,cos,sin
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(247)
def kernel(m,x):
    t=pi*np.arange(1,m+1)/(m+1)
    p=np.sin(t);p/=sum(p)
    return np.cos(np.multiply.outer(x,t))@p
def direct(m,x):
    a=pi/(m+1)
    return (1-cos(a))*(1+cos(pi*x))/(2*(np.cos(a*x)-cos(a)))
total=0
for m in range(1,65):
    x=np.r_[np.linspace(1,2*m+1,1001),rng.uniform(1,2*m+1,1000)]
    C=kernel(m,x)
    assert max(C)<2e-12 and min(C)>=-1-2e-12
    assert np.isclose(kernel(m,2*m+2),1.)
    for a in [1.13,m+.5,2*m+.88]:
        assert abs(kernel(m,a)-direct(m,a))<1e-11
    total+=len(C)
print(total,"band checks in 64 designs. The first full recurrence passed for all.")
for m in [1,2,3,4,8,16,64]:
    x=np.array([1,1.5,2,2*m+1,2*m+2])
    print("settings",m,"flip at 1, 1.5, 2, upper edge, recurrence:",' '.join('%.5f'%max(0,k) for k in (1-kernel(m,x))/2))
for x in np.linspace(0,32,321):
    C=quad(lambda t:.5*sin(t)*cos(x*t),0,pi,epsabs=1e-11,limit=300)[0]
    target=(1+cos(pi*x))/(2*(1-x*x)) if x!=1 else 0
    assert abs(C-target)<1.e-10
    if x>=1:assert C<1.e-11
print("321 continuous-time quadratures. Half detection or better across the tested band.")

# Direct ancilla evolution through disjoint shells with a coherent input.
# Body label j carries lab energy E_j=j. Output energy 1 for each success.
d=9
vec=rng.normal(size=d)+1j*rng.normal(size=d);vec/=np.linalg.norm(vec)
success=np.linspace(0,1,d)
V=np.zeros((2*d,d))
for j in range(d):
    V[2*j,j]=np.sqrt(1-success[j])
    if j:V[2*(j-1)+1,j]=np.sqrt(success[j])
energy=np.repeat(np.arange(d),2)
assert np.allclose(V.T@V,np.eye(d))
assert np.allclose((energy+np.tile([0,1],d))[:,None]*V,V*np.arange(d))
prob=np.dot(abs(vec)**2,success)
for t in np.linspace(0,2*pi,81):
    a=V@vec
    b=np.exp(-1j*t*energy)*(V@(np.exp(1j*t*np.arange(d))*vec))
    assert abs(np.linalg.norm((a-b)/2)**2-prob*sin(t/2)**2)<1e-13
print("Coherent input. 81 phase settings verified by the isometry.")

# Known momentum kick: a retained parity tag converts one marginally invisible
# shift into a perfectly visible mismatch in every successful ideal event.
for L in (4,10,100,1000):
    start=np.zeros((L+1,2));end=np.zeros_like(start)
    for j in range(1,L+1):
        start[j,j%2]=1/L;end[j-1,j%2]=1/L
    D0=.5*sum(abs(start.sum(axis=1)-end.sum(axis=1)))
    D1=.5*np.sum(abs(start-end))
    assert abs(D0-1/L)<1e-13 and abs(D1-1)<1e-13
    print("L=%d, untagged %.5f, with parity %.5f"%(L,D0,D1))
