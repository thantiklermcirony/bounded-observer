"""R480. Exact test for a heralded inverse on a window of hidden ages."""
from math import gcd
import numpy as np
from turn import channel,eye,k,block,pairmul,zeros

def rank_int(a):
    # Integral row elimination. No threshold or numerical rank.
    rows=a.tolist()
    n=len(rows)
    pos=0
    for j in range(a.shape[1]):
        nz=[i for i in range(pos,n) if rows[i][j]]
        if not nz: continue
        l=min(nz,key=lambda i:abs(rows[i][j]))
        rows[pos],rows[l]=rows[l],rows[pos]
        u=rows[pos]
        for i in range(pos+1,n):
            x=rows[i]
            if x[j]:
                g=gcd(u[j],x[j])
                p,q=u[j]//g,x[j]//g
                z=[p*xi-q*ui for xi,ui in zip(x,u)]
                g=gcd(*z)
                rows[i]=[v//g for v in z] if g>1 else z
                assert not any(rows[i][:j+1])
        pos+=1
        if pos==n: break
    return pos

def rank(a):
    n=rank_int(block(a))
    assert n%2==0
    return n//2

def study(m,n,spin,N=20):
    W,_,_,_,J,_=channel(m,n)
    x,y=spin
    T=J@k(np.array([[x],[0]],object),eye(2)),J@k(np.array([[0],[-y]],object),eye(2))
    z=zeros(20,1)
    state,eq=[],[]
    for t in range(N):
        state.append(T)
        def rules(R):
            a,b=R[:,0:1],R[:,1:2]
            return np.block([[b,z,a],[z,a,-b]])
        eq.append(tuple(rules(u) for u in T))
        T=pairmul(W,T)
    mats=tuple(np.hstack(co) for co in zip(*state))
    constraints=tuple(np.hstack(co) for co in zip(*eq))
    def scores(w):
        r=rank(tuple(a[:,:2*w] for a in mats))
        h=rank(tuple(a[:,:3*w] for a in constraints))
        return r,h,2*r-h
    scores.mats=mats
    scores.constraints=constraints
    return scores

if __name__=="__main__":
    for spin in ((1,0),(0,1),(1,1)):
        s=study(3,4,spin)
        for w in [10,13,14]:
            result=s(w)
            assert result==(20,min(3*w,40),max(40-3*w,0))
            print("launch",spin,"width",w,"r h dimension",*result)
