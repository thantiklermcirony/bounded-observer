"""Causal crossing experiments and inversion, all synthetic."""
import numpy as np
from scipy.optimize import least_squares
import math
from scipy.integrate import quad
from scipy.optimize import brentq
a=.01
def L(r,m=1):return quad(lambda s:(1+m*s**3+r*s**4)**(-.5),0,1,epsabs=1e-13,epsrel=1e-13)[0]
def slope(r,m=1):return quad(lambda s:r*r*s**4/2*(1+m*s**3+r*s**4)**(-1.5),0,1,epsabs=1e-13,epsrel=1e-13)[0]
rstar=brentq(lambda r:slope(r)-12*a,.01,100)
def D(r):return (L(r)-4*a-12*a/r)/2

print('Unique optimum %.8f   full exchange d < %.8f'%(rstar,D(rstar)))
print('Working densities for 0.35: %.8f to %.8f'%tuple(brentq(lambda r:D(r)-.35,*bounds) for bounds in [(.01,rstar),(rstar,100)]))
for r in [.5,2.,12.,512.]:
    m=1
    h=L(r)
    b=.06/r
    t=.35+2*a+b
    print('r %7.1f  available %.9f  store %.9f  full return %.9f'%(r,h,t,2*t))
    # Dust and six beams, measured in comoving orthonormal frame.
    for scale in (1.,3.,100.):
        T=np.diag([m/scale**3,0.,0.,0.])
        for i in range(3):
            for side in (-1,1):
                v=np.zeros(4);v[0]=1;v[i+1]=side
                assert v[1:]@v[1:]==v[0]**2
                T+=r/(6*scale**4)*np.outer(v,v)
        assert np.allclose(T,np.diag([m/scale**3+r/scale**4]+[r/(3*scale**4)]*3),rtol=1e-13,atol=1e-16)
print('12 stress tensors passed')
# The complete scattering map for one material crossing is a canonical shear.
# Group controls and targets into 17 dust and 23 radiation samples respectively.
g=50*math.pi
n,m=17,23
rng=np.random.default_rng(122)
def event(u,v,rad_target,k,err,enabled):
    c,p=u
    y,b=v
    if enabled:
        wc,wt=(1.,k) if rad_target else (k,1.)
        lc,lt=(a,math.pi/(2*k*g)) if rad_target else (math.pi/(2*k*g),a)
        # Each coordinate only changes while it is a target, each momentum only as control.
        # Both changes use the same gate. Preserve area to within err per row/column.
        f=1+rng.uniform(-err,err,(len(c),len(b)))
        y+=k*g*lc/wt*np.cos(b)*(np.sin(c)@f/len(c))
        p-=k*g*lt/wc*np.cos(c)*(f@np.sin(b)/len(b))
for sign in [-1,1]:
    for k in [.1,1,10]:
        for off in [0,1,2,3,4]:
            for err in [0,.01]:
                for _ in range(20):
                    pairs=[rng.uniform(-err,err,(2,u)) for u in [n,m,n,m,n]]
                    pairs[0][0]+=sign*math.pi/2
                    for i in range(4):
                        event(pairs[i],pairs[i+1],i%2==0,k,err,off!=i+1)
                    for i,z in enumerate(pairs):
                        truth=sign*math.pi/2 if not off or i<off else 0
                        if truth or err==0: assert np.max(np.abs(z[0]-truth))<.03
                    if off==2 and err==0:assert np.max(abs(pairs[-1][0]))==0
print('1200 canonical relay tests, both signs, all single-gate failures, three fluxes and bounded perturbations')

def eta(s,p):
    return quad(lambda x:1/math.sqrt(p[0]+p[1]*x**3+p[2]*x**4),s,1,epsabs=1e-13,epsrel=1e-13)[0]
d=np.array([.00955,.124501,.218853,.268248,.318124,.343117])
assert min(np.diff(d))>.015
times=.1+2*d
p=[1,1,2]
s=np.array([brentq(lambda x:eta(x,p)-y,0,1,xtol=1e-14) for y in times])
print('Gap        conformal end    local number density / initial')
for dest,t,x in zip(d,times,s):print('%.6f   %.6f         %.10f'%(dest,t,x**3))
assert abs(s[0]**3-.5)<.001 and times[0]>.118
assert max(abs(s[-3:]**3/[.008,.001,.000125]-1))<.001
assert .099<times[4]-times[3]<.101 and .049<times[5]-times[4]<.051
def obs(p):return np.array([eta(y,p) for y in s])
fit=least_squares(lambda par:obs(par)[:3]-times[:3],[1.4,2.,1.],bounds=(.001,10),gtol=1e-14,xtol=1e-14,ftol=1e-14)
assert np.linalg.norm(fit.x-p)<1e-8
assert np.max(abs(obs(fit.x)-times))<1e-10
print('Recovered from first three:',*(round(x,7) for x in fit.x))
print('All three withheld absolute timing discrepancies below 1e-10')
# A three-dimensional history interpreted in two dimensions.
for n in np.geomspace(1e-7,1,300):
    F=9*n**(4/3)*(1+n+2*n**(4/3))
    E=9/4*(n**(1/3)+n**(4/3)+2*n**(5/3))
    assert abs(4*n*E/F-1)<1e-13
print('300 exact-curve two-dimensional mimic evaluations passed.')
