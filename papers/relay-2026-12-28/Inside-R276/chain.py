"""Exact second-moment propagation for the shrinking random circuit."""
import numpy as np
from math import comb
from functools import lru_cache

@lru_cache(None)
def matrix(b):
    """Column h+fb. h supported old sites, f marks the newest arrival."""
    assert b>=2
    m=np.zeros((2*b,2*b))
    total=comb(b,2)
    for h in range(b):
        for f in (0,1):
            i=h+f*b
            for j in range(3):
                # pair of older sites, j currently supported
                w=comb(h,j)*comb(b-1-h,2-j)/total
                if not w:continue
                if j==0:m[i,i]+=w
                else:
                    m[i+1-j,i]+=2*w/5
                    m[i+2-j,i]+=3*w/5
            for j in range(2):
                # pair includes the fresh arrival
                w=(h if j else b-1-h)/total
                if not w:continue
                if j+f==0:m[i,i]+=w
                else:
                    m[h-j+1,i]+=w/5
                    m[h-j+b,i]+=w/5
                    m[h-j+1+b,i]+=3*w/5
    assert np.allclose(m.sum(axis=0),1)
    return m

@lru_cache(None)
def scatter(b,steps):
    if steps is not None:return np.linalg.matrix_power(matrix(b),steps*b)
    # Entire live register Haar mixed. Empty support remains empty.
    p=np.array([comb(b-1,h)*3**(h+f) for f in (0,1) for h in range(b)],float)
    p[0]=0
    p/=p.sum()
    m=np.tile(p[:,None],(1,2*b))
    m[:,0]=0
    m[0,0]=1
    return m

def kernel(n,e,steps=5,initial=8,pick="both"):
    """Weight per Pauli string. Earliest entrant occupies the highest bit."""
    assert 1<=e<=n and n>=2
    b=n+2-e
    w=np.zeros((2*b,1))
    s={"fresh":1.,"old":0.,"both":.5}[pick]
    w[1,0]=1-s
    w[b,0]=s
    for j in range(e,0,-1):
        b=n+2-j
        post=scatter(b,steps)@w
        # Fix entrant support bit. Divide by three for a specified axis.
        peeled=np.hstack((post[:b],post[b:]/3))
        if j==1:break
        # Previous emission appends two identities at the previous outputs.
        w=np.zeros((2*(b+1),peeled.shape[1]))
        w[:b]=peeled
    # At preparation only the total weight matters. Choose any arrangement.
    init=np.zeros((2*n,2**e))
    init[:n]=peeled[:n]
    init[2*n-1]=peeled[n]
    init=scatter(n,initial)@init
    zero=np.array([3.**(-k-f) for f in (0,1) for k in range(n)])
    return zero@init

def full(n,e,steps,initial,pick="both"):
    """Independent support-mask oracle on the initial n sites and e entrants."""
    w=np.zeros(2**(n+e))
    def active(j):return list(range(n-j+1))+[n+j-1]
    s={"fresh":1.,"old":0.,"both":.5}[pick]
    w[1<<active(e)[-2]]=1-s
    w[1<<active(e)[-1]]=s
    from itertools import combinations
    def evolve(w,sites,count):
        pa=list(combinations(sites,2))
        for _ in range(len(sites)*count):
            z=np.zeros_like(w)
            for mask in np.flatnonzero(w):
                v=w[mask]/len(pa)
                for left,right in pa:
                    a,b=1<<left,1<<right
                    base=int(mask)&~(a|b)
                    if base==mask:z[mask]+=v
                    else:
                        z[base|a]+=v/5
                        z[base|b]+=v/5
                        z[base|a|b]+=3*v/5
            w=z
        return w
    for j in range(e,0,-1):w=evolve(w,active(j),steps)
    w=evolve(w,list(range(n)),initial)
    assert abs(sum(w)-1)<1e-11
    result=np.zeros(2**e)
    for i,v in enumerate(w):
        key=int(format(i>>n,"0%db"%e)[::-1],2)
        result[key]+=v*3.**(-i.bit_count())
    return result

def main():
    count=0
    for n in (2,3,4):
        for e in range(1,n+1):
            for steps,initial in [(0,0),(1,0),(1,2),(2,1)]:
                for pick in ["fresh","old","both"]:
                    x=kernel(n,e,steps,initial,pick)
                    y=full(n,e,steps,initial,pick)
                    assert np.max(abs(x-y))<1e-12
                    count+=1
    print(count,"comparisons against all wire masks passed.")
    for n in range(2,11):
        for e in range(1,n+1):
            k=kernel(n,e,None,None)
            b=n+2-e
            assert np.max(abs(matrix(b)@scatter(b,None)-scatter(b,None)))<1e-12
            assert min(k)>=0 and k[1]>=1/(4**b-1)-1e-13
    print("Global mixing stationarity and latest-entrant floors passed.")
if __name__=="__main__":main()
