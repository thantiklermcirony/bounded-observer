"""Conditional fourth-order metric variations, independent of other R590 scripts.
All checks use signed 64-bit integer arrays. Python 3.11 and NumPy only.
"""
from itertools import combinations, combinations_with_replacement

import numpy as np
g=np.diag([1,-1,-1,-1]).astype(np.int64)
edge=list(combinations(range(4),2))
coord=list(combinations_with_replacement(range(4),2))[1:]
pair=[ij for ij in combinations_with_replacement(range(6),2) if ij!=(2,3)]
def rank(M):
    p=1009
    assert all(p%d for d in range(2,32))
    A=np.array(M,dtype=np.int64)%p
    i=0
    for j in range(A.shape[1]):
        sel=np.flatnonzero(A[i:,j])
        if not len(sel):continue
        k=i+sel[0]
        A[[i,k]]=A[[k,i]]
        A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
        ix=1+i+np.flatnonzero(A[i+1:,j])
        A[ix]=(A[ix]-A[ix,j:j+1]*A[i])%p
        i+=1
    return i

def obstruction(d,H):
    # Alternating double derivative and curl written directly in tensor indices.
    dd=np.outer(d,d)
    R=np.einsum('ac,bd->abcd',dd,H)
    R=R-R.swapaxes(0,1)
    R=R-R.swapaxes(2,3)
    b=np.array([R[edge[i]+edge[j]] for i,j in pair])
    assert R[0,1,2,3]-R[0,2,1,3]+R[0,3,1,2]==0
    cols=[]
    for i,j in coord:
        y=np.zeros_like(g)
        y[i,j]=y[j,i]=1
        y[0,0]=int(i==j)
        u=np.outer(d,y@g@d)
        cols.append([(u-u.T)[a] for a in edge])
    return np.einsum('ij,k->jik',cols,b).reshape(6,180)


def families():
    # Construct the double dual using complementary pairs directly.
    skew=[]
    for i,j in edge:
        e=np.zeros_like(g)
        e[i,j]=1
        e[j,i]=-1
        skew.append(e)
    skew=np.array(skew)
    sign=np.array([1,-1,1,1,-1,1])
    B=[]
    for i,j in pair:
        R=np.zeros((6,6),dtype=np.int64)
        R[i,j]=R[j,i]=1
        R[2,3]=R[3,2]=R[1,4]-R[0,5]
        RR=R[::-1,::-1]*np.outer(sign,sign)
        out=[]
        for k,l in combinations_with_replacement(range(4),2):
            T=np.zeros_like(g)
            T[k,l]=T[l,k]=1
            S=g@np.einsum('ij,iab,bc,jdc->ad',RR,skew,T,skew)@g
            assert np.array_equal(S,S.T)
            out.append([4*S[a,b]-g[a,b]*np.trace(g@S) for a,b in coord])
        B.append(out)
    return np.array(B)  # curvature, symmetric parameter, output

def dust(d):
    # Choose three independent basis vectors for ker d, the first future timelike.
    n=d[1:]
    e=np.eye(3,dtype=np.int64)
    a=np.cross(n,e[np.argmin(abs(n))])
    b=np.cross(n,a)
    t=np.r_[n@n,-d[0]*n]
    # Small transverse shifts make six timelike directions with independent squares.
    r=[]
    for i,j in [(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1)]:
        u=16*t+np.r_[0,i*a+j*b]
        assert u@d==0 and u@g@u>0
        p=g@u
        z=4*np.outer(p,p)-g*(u@g@u)
        r.append([z[x] for x in coord])
        # Trace reversal in the example, with 2 times the squared norm cleared.
        H=2*np.outer(p,p)-(u@g@u)*g
        C=np.einsum('ac,bd->abcd',np.outer(d,d),H)
        C=C-C.swapaxes(0,1)
        C=C-C.swapaxes(2,3)
        ric=np.einsum('ac,abcd->bd',g,C)
        assert np.array_equal(ric,(d@g@d)*H)
        assert np.array_equal(2*ric-np.trace(g@ric)*g,4*(d@g@d)*np.outer(p,p))
    assert rank(r)==6

def main():
    B=families()
    L=B.transpose(1,2,0).reshape(10,180)
    assert rank(L)==10
    cols=[]
    for i in range(20):
        for k in range(10):
            H=np.zeros((20,20,9),dtype=np.int64)
            H[i]=B[:,k,:]
            cols.append(np.concatenate([H[a,b]-H[b,a] for a,b in combinations(range(20),2)]))
    A=np.array(cols).T
    assert A.shape==(1710,200) and rank(A)==200
    print('Complementary bivector calculation. Ten independent maps, mixed derivative rank 200 mod 1009')
    D=np.array([[1,0,-3,-3],[2,-1,0,2],[3,-3,-1,-1],[2,3,-3,2],[2,-2,-1,3],
                [3,0,-1,-3],[1,0,3,2],[2,3,-1,0],[1,-2,3,-3],[2,1,-2,2]],dtype=np.int64)
    N=np.array([[1,-1,0,0],[1,0,-1,0],[1,0,0,-1],[1,0,0,1],[1,0,1,0],[1,1,0,0],
                [3,-2,-2,-1],[3,-2,-2,1],[3,-2,-1,-2],[3,-2,-1,2]],dtype=np.int64)
    for d in D:
        assert d@g@d<0
        dust(d)
    print('Ten spacelike covectors, six independent stream contrasts apiece, all 60 Einstein contractions verified')
    assert all(d@g@d==0 for d in N)
    eye=np.eye(4,dtype=np.int64)
    sym=[np.outer(u,v)+np.outer(v,u) for u,v in combinations_with_replacement(eye,2)]
    # Dust response determines the entire six-dimensional symbol without
    # specifying the metric polarization of any particular stream.
    for name,rows in [
        ('Stationary layers', [obstruction(d,H) for d in D for H in sym]),
        ('Ordered null pairs', [obstruction(d,np.outer(v,v)) for d in N for v in N if (d!=v).any()])]:
        M=np.vstack(rows)
        assert max(np.max(abs(M)),np.max(abs(L)))<100000
        assert not (M@L.T).any() and rank(M)==170
        print(name, M.shape, 'rank 170 mod 1009 and ten exact kernel vectors')
    # Static conformal variation sees no Weyl input. This test is a lower bound only.
    C=np.vstack([obstruction(d,g) for d in D])
    print('Conformal only, ten directions, rank mod 1009',rank(C))
if __name__=='__main__': main()
