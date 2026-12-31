"""A certificate for every width N>=5, starting at tick zero.
Ranks are certified by nonzero integer residues, then a uniform tail estimate.
"""
if not __debug__:
    raise RuntimeError("Enable Python assertions.")

from math import isqrt
import numpy as np
from best import coordinates
from turn import channel

def small(a,p):
    return np.asarray(a%p,dtype=np.int64)

def rank_check(p,i,limit):
    assert all(p%j for j in range(2,isqrt(p)+1))
    assert i*i%p==p-1
    # Every matrix product has at most 20 summands before reduction.
    # The cubic determinant is bounded by 6*p**3 and cumsum by 512*p.
    assert max(20*p*p,6*p**3,512*p)<2**63
    (A,B),d,Z,z,J,_=channel(3,4)
    H,_=coordinates()
    Q=small((H@Z)*pow(z,-1,p),p)
    assert (Q.T==Q).all()
    def branch(sign):
        U=small((A+sign*i*B)*pow(5*d,-1,p),p)
        L=small(np.hstack((J[:,:2],J[:,2:],J[:,:2]-sign*i*J[:,2:])),p)
        powers=[np.eye(20,dtype=np.int64)]
        for j in range(512):
            powers.append((powers[-1]@U)%p)
        return np.vstack(powers[:-1]),powers[-1],L
    W,R,X=branch(1)
    V,S,Y=branch(-1)
    running=np.zeros((3,3),dtype=np.int64)
    misses=[]
    for offset in range(0,limit,512):
        plus=((W@X)%p).reshape(512,20,3,2).transpose(0,2,1,3)
        minus=((V@Y)%p).reshape(512,20,3,2).transpose(0,2,3,1)
        T=(minus@((Q@plus)%p))%p
        a,b,c,e=T[:,:,0,0],T[:,:,0,1],T[:,:,1,0],T[:,:,1,1]
        rows=np.stack((b+c,i*(b-c),a-e),axis=2)%p
        sums=(running[None]+rows.cumsum(axis=0))%p
        running=sums[-1]
        x,y,w=sums.transpose(1,2,0)
        det=sum(x[j]*(y[(j+1)%3]*w[(j+2)%3]-y[(j+2)%3]*w[(j+1)%3]) for j in range(3))%p
        for t in np.flatnonzero(det==0):
            if offset+t<limit:
                misses.append(offset+int(t)+1)
        X=R@X%p
        Y=S@Y%p
    print("modulus",p,"zero determinant count",len(misses),"first",misses[:12])
    return set(misses)

if __name__=="__main__":
    n=220000
    a=rank_check(65537,256,n)
    b=rank_check(101,10,n)
    print("Common exceptional widths",sorted(a & b))
    assert a & b=={1,2,3,4}
    assert 3*(268*471)**2<n*n
    print("All zero-start widths 5 through 220000 have rank 3. Spectral bound covers the tail.")
