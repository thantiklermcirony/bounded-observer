"""Algebraic and spectral checks on the prescribed uniform shift."""
from math import pi,cos,sqrt
import sympy as s
import numpy as np
d,r,e=s.symbols('d r e',positive=True)
theta=d*(1-r)
H=3*(d+e-theta)**2/2
assert s.expand(H-3*d*d*r*r/2-3*d*e*r-3*e*e/2)==0
assert s.expand(s.diff(H.subs(e,0),r)-3*d*d*r)==0
print('r = sqrt(b): fixed-flux energy, derivative and flux-spread terms exact')
# independent channel overlap for two fluxes and constant arm heights
for c in range(1,101):
    a,b,t,eps=1+c/20,1.4,c/80,0.3
    vals=[np.exp(-1j*1.5*t*((2*a+u)**2-(2*b+u)**2)) for u in (eps,-eps)]
    assert abs(abs(sum(vals)/2)-abs(cos(6*eps*t*(a-b))))<1e-12
print('100 flux visibility comparisons')
# rank of transverse projector and spatial support
axes=np.eye(3)
for n in ([1,0,0],[2,1,3],[1,1,1]):
    v=np.array(n)/np.linalg.norm(n)
    p=axes-np.outer(v,v)
    assert abs(np.linalg.norm(p)**2-2)<1e-14
x=np.arange(64)/64
for amp in [0,0.1,0.5,1]:
    mod=1+amp*np.cos(2*pi*x)
    f=np.fft.fft(mod)/len(mod)
    assert abs(f[0]-1)<1e-14
    assert abs(np.linalg.norm(f[1:])-amp/sqrt(2))<1e-14
    print('Spatial modulation %.1f, nonzero-mode norm %.8f'%(amp,np.linalg.norm(f[1:])))
print('PASS')
