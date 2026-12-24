"""Synthetic kernel and finite-window checks. No fitted inputs."""
from fractions import Fraction as F
import numpy as np
from itertools import combinations
from math import pi
def kernel(t,u,R,g,d):
    m=g*d/R**2
    du=u[None,:]-u[:,None]
    c=np.full_like(du,np.nan)
    mask=~np.eye(len(t),dtype=bool)
    c[mask]=np.outer(g/R**2,g/R**2)[mask]/(pi*pi*du[mask]**4)
    return m,c,du
t=np.array([0.,.031,.27,.8,1,1.82,2.])
R=(1+3*t)**(1/3)
u=((1+3*t)**(2/3)-1)/2
d=.872
g=np.exp(7*np.sin(t*10))
m,c,du=kernel(t,u,R,g,d)
L=(np.outer(m,m)/(pi*pi*c))**.25
D=(pi*pi*c)**(-.25)
for i,j,k in combinations(range(len(t)),3):
    assert abs(L[i,j]+L[j,k]-L[i,k])<1e-13
for i,j,k,l in combinations(range(len(t)),4):
    assert abs((D[i,k]*D[j,l]-D[i,j]*D[k,l])/(D[i,l]*D[j,k])-1)<1e-12
assert np.nanmax(np.abs(L-np.sqrt(d)*np.abs(du)))<1e-13
q=np.exp(.75*np.cos(t))
assert np.allclose(q/(q*R),1/R)
m2,c2,_=kernel(t,u,R*q,g*q**2,d)
assert np.allclose(m,m2) and np.allclose(c,c2,equal_nan=True)
print('35 triples and 35 four-point identities. Lapse/gain degeneracy verified.')
h=F(1,10000)
eps=F(1,10**8)
err=F(1,1000)
x=2*(h/2+eps)
# exp(x)<=1/(1-x); exp(-x)>=1-x
lo=(1-2*eps/h)*(1-x)
hi=(1+2*eps/h)/(1-x)
assert 1-F(61,10**5)<lo**2<=hi**2<1+F(61,10**5)
# squared reported proxy vs true d/R^2
assert (lo**2*(1-err))**2>(1-3*err)**2*(1+err)
assert (hi**2*(1+err))**2<(1+3*err)**2*(1-err)
print('Worst window-only field error <= %.9f. Including 0.001 relative estimates: < 0.003.'%max(1-lo**2,hi**2-1))
# Flat space, a nonuniform gain in each window. True U derivative = 1.
for ratio in (.0001,.01,.1,.4):
    v=np.linspace(-1,1,251)
    a=(1-v*v)**4*np.exp(6*v)
    b=(1-v*v)**4*np.exp(-6*v)
    grid=1+ratio*(v[None,:]-v[:,None])
    wl=(np.average(grid**(-4),weights=np.outer(a,b)))**(-.25)
    assert 1-2*ratio<=wl<=1+2*ratio
    print('Half-width / separation %.4g, inferred increment %.8f'%(ratio,wl))
print('PASS')
