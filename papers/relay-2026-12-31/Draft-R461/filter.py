"""Finite operator check on antisymmetric multiplicities, plus dilution."""
from fractions import Fraction as F
from itertools import permutations, combinations
from math import factorial
import numpy as np

def sign(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])

def check(r,h,u):
    # computational carrier = explicit r x residual u, last track external
    g=r*u
    C=h*r
    rows=list(combinations(range(u),h))
    B=np.zeros((g**h,len(rows)))
    for j,row in enumerate(rows):
        for p in permutations(range(h)):
            a=tuple(row[i] for i in p)  # explicit index 0
            B[np.ravel_multi_index(a,(g,)*h),j]=sign(p)/np.sqrt(factorial(h))
    assert np.allclose(B.T@B,np.eye(len(rows)))
    t=len(rows)*g
    total=np.zeros((t,t))
    success=np.zeros_like(total)
    for i in range(h):
        for p in range(r):
            # change the explicit index at site i and route i to 0
            V=np.roll(B.reshape((g,)*h+(-1,)),u*p,axis=i)
            V=V.swapaxes(0,i).reshape(g**h,-1)
            W=np.kron(V,np.eye(g))/np.sqrt(C)
            SW=W.reshape((g,)*(h+1)+(-1,)).swapaxes(0,h).reshape(-1,t)
            total+=W.T@SW
            success+=W.T@W
    assert np.allclose(success,np.eye(t))
    ev=np.linalg.eigvalsh(total)
    assert abs(ev[-1]-1/C)<1e-10
    assert abs(ev[0]-(1/C if u==h else -1/r))<1e-10
    print('r h multiplicity',r,h,u,'external compression',t,
          'min %.7f max %.7f'%(ev[0],ev[-1]),'cap',F(1,C))

for args in [(2,1,2),(3,1,3),(2,2,2),(2,2,3),(3,2,3),(2,3,3),(1,3,4)]:
    check(*args)

# Exactly one marked site, others share an orthogonal background label.
# Keep a mark or run the identity branch with relative weight t.
for N in (6,100,10000):
    s=F(1,N)
    bare=1-2*s
    t=s/2
    prob=(2*t*s+t*t)/(1+t)**2
    q=(t*t*bare)/(2*t*s+t*t)
    assert q<F(1,2) and prob==F(5,(2*N+1)**2)
    print('one mark N',N,'bare',bare,'postselected',q,'success',prob)
