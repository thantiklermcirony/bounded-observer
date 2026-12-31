"""Clock response identities. Synthetic grids and exact grouping."""
from fractions import Fraction as Q
from math import exp, log, pi, ceil
import numpy as np

def close(a,b):
    assert np.max(np.abs(a-b))<2e-10

x=np.linspace(-32,32,257)
for l in (.5,1.,3.):
    for y in x[::4]:
        h=l/(l-1j*x)
        observed=1-((1-1j*y/l)**2*h).real
        close(observed,(x-y)**2/(l*l+x*x))
print('continuous quadratic scores checked',len(x)*len(x[::4])*3)

for nu in (.15,.5,.99,1.):
    h=(1-1j*x)**(-nu)
    for j,y in enumerate(x):
        phi=np.arctan(y)
        loss=np.cos(phi)**(nu+1)-(np.exp(-1j*(nu+1)*phi)*h).real
        assert np.argmin(loss)==j and abs(loss[j])<2e-14
print('gamma score unique grid minima',4*len(x))

# Compute the three measurable correlations on a finite phase grid.
z=np.exp(2j*pi*np.arange(129)/129)
for r in (0,.4,.8,.95):
    h=(1-r)*z/(1-r*z)
    D=abs(1-r*z)**2
    inv=(1+2*r*h.real/(1-r))/(1-r*r)
    close(inv,1/D)
    cross=r*inv+h/(1-r)
    close(cross,z/D)
    for v in z[::3]:
        score=2*inv-2*(v.conjugate()*cross).real
        close(score,abs(z-v)**2/D)
        for m in [1,2,7,12]:
            assert np.all(abs(z**m-v**m)**2<=(m*(1+r))**2*score+1e-9)
    B=ceil(log(1e-4)/log(r)) if r else 1
    # Stop by tick B. The tail lands at B.
    approx=sum((1-r)*r**(k-1)*z**k for k in range(1,B))+r**(B-1)*z**B
    assert np.max(abs(approx-h))<=2*r**B+1e-10
    print('continuation',r,'cap',B,'response loss <= %.8g'%(2*r**B))

for r in (Q(1,2),Q(2,3),Q(4,5),Q(31,32)):
    for m in range(1,12):
        for j in range(17):
            assert sum((1-r)*r**k for k in range(m*j,m*(j+1)))==(1-r**m)*(r**m)**j
            assert 2*(1+r*r)*r**(j+1)-2*r*(r**j+r**(j+2))==0
print('exact tick aggregation and interior recurrence checks',4*11*17)
l,x0,y=1.3,2.,-.5
target=(x0-y)**2/(l*l+x0*x0)
for m in [1,4,16,64,256,4096]:
    h=1/m
    z0=np.exp(1j*h*x0)
    v=np.exp(1j*h*y)
    r=exp(-l*h)
    score=abs(z0-v)**2/abs(1-r*z0)**2
    close(z0,np.exp(1j*h*(x0+2*pi/h)))
    print('tick 1/%d loss %.7f continuum %.7f'%(m,score,target))
assert abs(score-target)<.0004
