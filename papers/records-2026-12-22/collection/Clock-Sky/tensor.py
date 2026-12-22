"""Curvature makes a many-load phase table full-rank at sufficient exposure.
Normalized Schmidt probabilities and errors. Row and column phases removed stably.
"""
import numpy as np
from math import sqrt,pi,log2
eps=.05
eta=.02
def compute(m,tuned):
    r=eta/(3*pi*m) if tuned else .05
    S=8*pi*m/(r*r) if tuned else 40.
    j=np.arange(m)
    x=r*j[:,None]/m;y=x.T
    a,b,c=map(np.sqrt,(1+x,1+y,1+x+y))
    # (sqrt(1+x+y)-sqrt(1+y))-(sqrt(1+x)-1)
    d=-x*y*(1/(c+a)+1/(b+1))/((c+b)*(a+1))
    assert np.max(abs(d-(c-a-b+1)))<1e-15
    p=np.exp(-1j*S*d)/m
    q=np.exp(2j*pi*j[:,None]*j[None,:]/m)/m
    z=np.linalg.svd(p,compute_uv=False)**2
    assert abs(sum(z)-1)<1e-10
    dmin=next(i for i in range(1,m+1) if sum(z[i:])<=eps**2)
    ent=-np.sum(z*np.log2(z,where=z>0,out=np.zeros_like(z)))
    e=np.linalg.norm(p-q)
    if tuned:
        assert e<=eta and dmin>=m*(1-(eta+eps)**2)
        assert max(abs(np.linalg.svd(q,compute_uv=False)-1/sqrt(m)))<1e-11
        print('tuned %3d r %.10g S %.8g error %.7f rank %3d entropy %.8f'%(m,r,S,e,dmin,ent))
    else:
        assert np.linalg.norm(p-np.ones((m,m))/m)<=S*r*r/4+1e-12
        print('fixed %3d rank %3d error at rank one %.8f entropy %.8f'%(m,dmin,sqrt(sum(z[1:])),ent))
for m in (2,4,8,16,32,64,128,256):
    compute(m,False);compute(m,True)
