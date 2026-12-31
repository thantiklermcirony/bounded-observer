"""Exact lattice coordinates for the four-site path. Floating weights."""
import math
import numpy as np

r=math.sqrt(5)
a=(5-r)/20
b=.5-a
p=np.array([a,b,b,a])
z=np.array([-a,b,-b,a])
E=np.array([0.,1.,r,1+r])
A=np.eye(4,k=1)+np.eye(4,k=-1)
w,V=np.linalg.eigh(A)
assert np.allclose(E,w-w[0]) and np.allclose(p,V[0]**2)
assert np.allclose(z,V[0]*V[-1])
assert np.allclose([z@E**s for s in range(4)],[0,0,0,1])

def experiment(W,L):
    # Integer pair (t,k) denotes t+k*sqrt(5).
    # No equality test of floating energies is used.
    choices=np.arange(-1,W+6)
    count=0
    norm,loss=0.,0.
    for start in range(-L,L+2,512):
        k=np.arange(start,min(L+2,start+512))[:,None]
        off=k*r
        e=choices[None,:]+(off-np.floor(off))
        def ref(en,h):
            y=np.clip(en/W,0,1)
            return (y*(1-y))**6*np.maximum(0,1-abs(h)/L)**2
        left=ref(e,k);right=ref(e-1-r,k-1)
        mid=ref(e-1,k);other=ref(e-r,k-1)
        m=a*(left+right)+b*(mid+other)
        c=a*(right-left)+b*(mid-other)
        count+=np.count_nonzero(left)
        norm+=left.sum()
        assert np.all(abs(c)<=m+1e-15)
        inside=np.maximum(0,m*m-c*c)
        loss+=np.divide(c*c,m+np.sqrt(inside),out=np.zeros_like(c),where=m>0).sum()
    return count,loss/norm

print("W    halfwidth     levels       deficit          W^6 deficit        lower bound")
prev=None
for W in [4,8,16,24,32,40]:
    # A constant factor in L does not change the asymptotic powers.
    L=max(2,W**3//8)
    count,loss=experiment(W,L)
    low=.5*(32/(W+1+r)**3)**2
    assert low<=loss<=1
    assert count<=(W+1)*(2*L+1)
    if prev is not None: assert loss<prev
    print("%2d   %8d   %8d    %.9e     %12.5f    %.6e"%(W,L,count,loss,W**6*loss,low))
    prev=loss
print("Integer-only battery for the same tags. Infinite-width ceiling",round(2*math.sqrt(a*b)*2,9))
# Two cosets of integer frequency, opposite signs in each.
# The uniform m-level battery attains the ceiling times (1 - 1/m).
for m in [1,2,4,16,128]:
    assert abs(2*(m-1)*math.sqrt((a+b)**2-(a-b)**2)/m-4*math.sqrt(a*b)*(1-1/m))<1e-12
