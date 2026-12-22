"""One classical message, a two-to-one source, and the finite cost of replacing a pair."""
from math import comb, sqrt
import numpy as np
from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError('Enable assertions')
# Work in Schmidt labels. Append an orthogonal failure flag for every leftover word.
def direct(n):
    src=list(product(range(2),repeat=n))
    images={}
    for k in range(n):
        v=[x for x in src if sum(x)==k+1]
        w=[(x,j) for x in src for j in [0,1] if sum(x)==k]
        images.update(zip(v,w))
    assert len(set(images.values()))==len(images)
    mass=F(0)
    weight=lambda x:F(2**(n-sum(x)),3**n)
    for x,(y,j) in images.items():
        assert weight(x)==weight(y)/2 and sum(x)==sum(y)+1
        mass+=weight(x)
    assert mass==1-peak(n)
    for t in [0.,1.,np.pi/np.log(2)]:
        overlap=sum(np.sqrt(float(weight(x)*weight(y)/2))*
              np.exp(1j*t*(np.log(float(weight(x)))-np.log(float(weight(y)))))
              for x,(y,j) in images.items())
        assert abs(overlap-float(mass)*np.exp(-1j*t*np.log(2)))<1e-10
def peak(n):
    k=(n+1)//3
    return F(comb(n,k)*2**(n-k),3**n)
for n in range(1,12):direct(n)
for n in [1,10,100,1000,10000,30000,100000]:
    m=peak(n)
    if n==30000:assert m<F(1,200)
    d=sqrt(float(1-(1-m)**2))
    print('spares %6d   missing mass %.8f   disturbance <= %.6f   half-turn >= %.6f'%(
        n,float(m),d,max(0,sqrt(8/9)-d)))
# A local diagonal measurement, one communicated bit and an optional swap.
X=np.array([[0.,1.],[1.,0.]])
bell=np.eye(2)/np.sqrt(2.)
for p in [.51,2/3,.93]:
    target=np.diag(np.sqrt([p,1-p]))
    ops=[target,X@target@X]
    assert np.linalg.norm(sum(A.T@A for A in ops)-np.eye(2))<1e-12
    for j,A in enumerate(ops):
        ans=A@bell
        if j:ans=X@ans@X
        assert np.linalg.norm(ans-target/np.sqrt(2))<1e-12
    # A partial swap when there are more than two occupied labels
    z=np.array([np.sqrt(.6*p),np.sqrt(.6*(1-p)),np.sqrt(.4)])
    swap=np.eye(6)
    swap[[1,2]]=swap[[2,1]]
    psi=np.kron(np.diag(z),target)
    assert np.linalg.norm(swap@psi@swap.T-psi)<1e-12
    psi[2:4]*=-1
    assert np.linalg.norm(swap@psi@swap.T-psi)>.1
print('Exact word masses checked through 11 spares. Both measurement outcomes and the partial swap passed.')
