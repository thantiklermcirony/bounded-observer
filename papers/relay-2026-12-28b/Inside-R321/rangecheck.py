"""R321 finite range check via real signed interpolation at staggered frequencies."""
import numpy as np
from itertools import product
from math import pi,cos,sin
assert __debug__

def worst(x):
    # Short supports only. Analytic lower bound in Rays.md covers the rest.
    L=0
    n=len(x)
    for signs in product((-1,1),repeat=n):
        y=np.r_[1.,x*np.array(signs)]
        A=np.vander(y,n+1,increasing=True)
        B=np.vander(-y[1:],n+1,increasing=True)
        C=np.linalg.solve(A.T,B.T).T
        L=max(L,np.linalg.norm(C[:,1:],np.inf))
    return 1/L

def check(k,L):
    # x-component harmonics odd and y-component harmonics even.
    v=np.pi*np.arange(1,k)/L
    x=np.cos(v)
    bound=worst(x)
    minimum=1.
    freq=np.arange(1,k+1)
    for _ in range(200):
        a=rng.normal(size=k)
        a[0]=1-np.dot(freq[2::2],a[2::2])
        a[1]=(2-np.dot(freq[3::2],a[3::2]))/2
        y=np.sin(np.outer(v,freq))*a
        p=y[:,0::2].sum(axis=1)
        q=y[:,1::2].sum(axis=1)
        plus=np.abs(q+2*p)
        minus=np.abs(q-2*p)
        ratio=np.max(np.minimum(plus,minus)/np.maximum(plus,minus))
        minimum=min(minimum,ratio)
        assert ratio>=bound-1e-11
    assert bound>=1/((k-1)*float(L)**(2*(k-1)))
    if k==2:assert abs(bound-(1-x[0])/(1+x[0]))<1.e-13
    print(k,L,'%.7e %.7e'%(bound,minimum))
rng=np.random.default_rng(3212)
print('harmonic cutoff, side length, interpolated floor, smallest maximum of 200 examples')
for k in (2,3,4,6,8,10):check(k,max(6,4*(k-1)+1))
print('Numerical illustration. The conservative analytical floor needs no numerical inversion.')
