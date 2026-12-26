"""Real-space three-probe response in the constructed model, no external data."""
from fractions import Fraction as Q
from itertools import product
import numpy as np

lo=(Q(98,100)/Q(255125,1000000))**4
hi=(Q(10202,10000)/Q(244925,1000000))**4
assert 217<lo<256<hi<302
print('c=2. Rotated ratio for point detectors: 256.')
print('All allowed positive smears: %.7f to %.7f' % (lo,hi))
# Product rectangular smears, with identical support around all three
# centers. Condition on the central spacetime coordinate before multiplying.
def response(m,c):
    nodes,weights=np.polynomial.legendre.leggauss(m)
    grid=np.array(list(product(range(m),repeat=4)))
    pts=nodes[grid]*np.array([.005,.004,.002,.002])
    wt=weights[grid].prod(axis=1)/16
    assert abs(wt.sum()-1)<1e-13
    assert np.max(np.linalg.norm(pts[:,1:],axis=1))<.005
    def outer(s):
        answers=[]
        for i in range(0,len(wt),48):
            t,u,v,w=(pts[None,:,:]-pts[i:i+48,None,:]).transpose(2,0,1)
            u=u+s
            a=u*u+v*v+w*w/(c*c)-t*t
            b=u*u/(c*c)+v*v+w*w-t*t
            assert min(a.min(),b.min())>0
            answers.extend(zip((a**-2)@wt,(b**-2)@wt))
        return np.array(answers)
    return wt@(outer(1)*outer(-1))
for c in [1,1.5,2]:
    a,b=response(4,c)
    u,v=response(5,c)
    assert max(abs(a/u-1),abs(b/v-1))<1.e-11
    if c==1:assert abs(u/v-1)<1e-13
    if c==2:assert lo<v/u<hi
    print('c=%.1f  unrotated %.8f  rotated %.8f  ratio %.8f' % (c,u,v,v/u))
print('Shared central smear, normalizing away 2 a^2 (8 pi/c)^2. Orders 4 and 5 agree.')
