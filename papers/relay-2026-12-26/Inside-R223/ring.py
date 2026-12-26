"""Geometric travel-time bound. The input ring dimensions are a scale study."""
from math import sqrt,sin,pi
import numpy as np
R=7.112
tube=.045
c=299792458.
reported=149.2e-9
n=24
factor=1+1/(8*(1+sqrt(2)))
length=2*n*R*sin(pi/n)
edge=8*sqrt(2)+2*sqrt(3)
bound=length*factor-edge*tube
print('normalized support lower bound %.9f'%factor)
print('24-chord length %.6f m, allowed endpoint deduction %.6f m'%(length,edge*tube))
print('conditional one-turn lower time %.4f ns at c with zero drift'%(1e9*bound/c))
print('one-turn required scale / c %.6f for 149.2 ns'%(bound/reported/c))
print('closed ideal circle required scale / c %.6f'%(2*pi*R*factor/reported/c))
assert bound/reported/c>1.03
rng=np.random.default_rng(223)
vertices=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1.]])
theta=np.arange(n)*2*pi/n
points=np.array([np.cos(theta),np.sin(theta),np.zeros(n)]).T
steps=np.roll(points,-1,axis=0)-points
directions=steps/np.linalg.norm(steps,axis=1)[:,None]
smallest=10.
for j in range(2000):
    O,_=np.linalg.qr(rng.normal(size=(3,3)))
    v=vertices@O
    ix=(directions@v.T).argmax(axis=1)
    support=np.sum(v[ix]*directions,axis=1)
    jump=np.linalg.norm(v[ix][1:]-v[ix][:-1],axis=1).sum()
    assert jump<=8*sqrt(2)+1e-9
    assert np.mean(support)>factor
    error=rng.normal(size=(n+1,3))
    error*=tube/np.linalg.norm(error,axis=1)[:,None]
    moves=R*steps+np.diff(error,axis=0)
    measured=np.sum((moves@v.T).max(axis=1))
    assert measured>=bound
    smallest=min(smallest,np.mean(support))
print('2000 orientations and perturbed polygons passed. Smallest sampled ideal factor %.6f'%smallest)
