"""Synthetic two-drive checks. No laboratory observations."""
import numpy as np
from math import pi
from scipy.linalg import expm
from record import X,Z
from scipy.spatial import cKDTree

def response(d,t):
    h=0.
    for l in (1.,2.):
        w=np.hypot(l,d)
        h+=2*(np.sin(t*w/2)/w)**2
    return h*(1+1j*d)

for d in [-8., -.5,0.,2.75,25.]:
    for t in [1.,1.25,1.5,1.75,2.]:
        z=0j
        for l in (1.,2.):
            state=expm(-.5j*t*(l*X+d*Z))[:,0]
            z+=(1-(state.conj()@Z@state).real)/l**2+1j*(state.conj()@X@state).real/l
        assert abs(z-response(d,t))<1e-12
        assert abs(z.imag/z.real-d)<1e-7
print("50 direct Hamiltonian checks passed")
d=np.r_[np.linspace(-50,50,2001),np.geomspace(1,1e5,501)]
t=np.linspace(1,2,31)[:,None]
v=response(d,t)
assert np.all(v.real>=9/(4*pi**2*(4+d**2)**2))
assert np.max(abs(v.imag/v.real-d)/(1+abs(d)))<1e-13
x=1/(1-1j*d)
c=9/(64*pi**2)
assert np.all(abs(v)>=c*abs(x)**3)
print(v.size,"response and uniform envelope checks passed")

# Fully specified count simulation. A finite decoder grid introduces
# discretization error in addition to noise. This is not an optimal design.
grid=np.linspace(-pi/2,pi/2,801)[1:-1]
levels=np.tan(grid)
features=response(levels,np.linspace(1,2,41)[:,None]).ravel()
points=np.r_[np.tile(1/(1-1j*levels),41),0j]
features=np.r_[features,0j]
tree=cKDTree(np.column_stack([features.real,features.imag]))
rng=np.random.default_rng(421)
d=rng.uniform(-5,5,10000)
t=rng.uniform(1,2,len(d))
print("Finite table, 10000 synthetic inputs, mean absolute error in 1/(1+d^2)")
for m in [16,256,4096]:
    obs=np.zeros((len(d),2))
    for l in (1.,2.):
        w=np.hypot(l,d)
        h=2*(np.sin(t*w/2)/w)**2
        def sign(a):
            return 2*rng.binomial(m,np.clip((1+a)/2,0,1))/m-1
        obs[:,0]+=(1-sign(1-h*l*l))/l**2
        obs[:,1]+=sign(d*l*h)/l
    _,idx=tree.query(obs)
    err=abs(points[idx].real-1/(1+d*d))
    print('m=%d per axis and drive, error %.5f'%(m,err.mean()))
    assert err.mean()<1.5/np.sqrt(m)+.005
