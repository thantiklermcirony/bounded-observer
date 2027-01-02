"""Exact integral elimination, allowing all 20 curvature coordinates. No symbolic system."""
from math import gcd
from functools import reduce
import numpy as np
from itertools import combinations,combinations_with_replacement,permutations,product
I=np.eye(20,dtype=np.int64)
g=np.diag([1,-1,-1,-1])
edges=list(combinations(range(4),2)); ij=[(i,j) for i,j in combinations_with_replacement(range(6),2) if (i,j)!=(2,3)]
pairs=list(combinations_with_replacement(range(4),2)); out9=pairs[1:]
def flow():
    K=np.zeros((20,4,4,4,4),dtype=np.int64)
    for a,(i,j) in enumerate(ij):
        for p,q in {(i,j),(j,i)}:
            u,v=edges[p];r,s=edges[q]
            K[a,u,v,r,s]=K[a,v,u,s,r]=1
            K[a,u,v,s,r]=K[a,v,u,r,s]=-1
    for i,s in ((ij.index((1,4)),1),(ij.index((0,5)),-1)):
        K[i,0,3,1,2]=K[i,3,0,2,1]=K[i,1,2,0,3]=K[i,2,1,3,0]=s
        K[i,3,0,1,2]=K[i,0,3,2,1]=K[i,2,1,0,3]=K[i,1,2,3,0]=-s
    E=np.zeros((4,4,4,4),dtype=np.int64)
    for x in permutations(range(4)):
        E[x]=(-1)**sum(x[i]>x[j] for i,j in edges)
    U=np.einsum('acuv,bdxy,iuvxy->iabcd',E,E,K)
    assert not (U%4).any()
    U=U//4
    mats=[]
    for u,v in pairs:
        z=U[:,:,:,u,v]+U[:,:,:,v,u]
        z=np.einsum('ab,ibc,cd->iad',g,z,g)
        assert (z==z.transpose(0,2,1)).all()
        t=4*z-np.einsum('ab,iab,cd->icd',g,z,g)
        mats.append(np.array([t[:,a,b] for a,b in out9]))
    return np.array(mats)
B=flow()
D=np.zeros((190,9,20,10),dtype=np.int64)
for l,(s,t) in enumerate(combinations(range(20),2)):
    D[l,:,s,:]=B[:,:,t].T
    D[l,:,t,:]=-B[:,:,s].T

def wedge(u,v):
    return np.array([u[i]*v[j]-u[j]*v[i] for i,j in edges])

def symbols(covectors):
    Y=np.zeros((9,4,4),dtype=np.int64)
    for a,(i,j) in enumerate(out9):
        Y[a,i,j]=Y[a,j,i]=1
        if i==j:Y[a,0,0]=1
    for d in covectors:
        d=np.array(d,dtype=np.int64)
        W=np.array([wedge(d,A@g@d) for A in Y]).T
        U=[wedge(d,e) for e in np.eye(4,dtype=np.int64)]
        for i,j in pairs:
            C=np.outer(U[i],U[j])+np.outer(U[j],U[i])
            assert C[0,5]-C[1,4]+C[2,3]==0
            x=np.array([C[a,b] for a,b in ij])
            yield np.kron(W,x)

def pivots(matrix):
    # Eliminate using arbitrary-sized integer rows. Division only by a common factor.
    basis={}
    selected=[]
    for z,row in enumerate(matrix):
        a={int(i):int(row[i]) for i in np.flatnonzero(row)}
        while a:
            col=min(a)
            if col not in basis:
                basis[col]=a
                selected.append(z)
                break
            b=basis[col]
            u,v=b[col],a[col]
            a={i:u*a.get(i,0)-v*b.get(i,0) for i in a.keys()|b.keys()}
            a={i:x for i,x in a.items() if x}
            d=reduce(gcd,a.values(),0)
            if d>1:a={i:x//d for i,x in a.items()}
    return selected

def rank(mat):return len(pivots(mat))
def main():
    frame=[x for x in product((0,1,-1),repeat=4) if next((y for y in x if y),0)==1]
    allrows=np.vstack(list(symbols(frame)))
    L=B.reshape(10,180)
    assert allrows.shape==(2400,180) and L.shape==(10,180)
    assert max(np.max(abs(allrows)),np.max(abs(L)))<=128
    assert not (allrows@L.T).any()
    assert rank(L)==10
    pick=pivots(allrows)
    assert len(pick)==170
    print('All curvature inputs, 2400 x 180, integer rank 170')
    print('Full derivative kernel, 10 independent maps exactly annihilated')
    reduced=list(dict.fromkeys(i//60 for i in pick))
    sub=np.vstack(list(symbols([frame[i] for i in reduced])))
    assert rank(sub)==170
    print('Sufficient direction list',len(reduced),[frame[i] for i in reduced])
    Hess=D.reshape(1710,200)
    assert np.max(abs(Hess))<=128 and rank(Hess)==200
    print('Commuting second derivatives, 1710 x 200, integer rank 200')
    scalar=np.array([0 if i!=j else (-1 if i<3 else 1) for i,j in ij])
    assert rank(B@scalar)==9
    print('Action on scalar curvature spans nine trace-free outputs before integrability')
    only=B[0]-B[4]-B[7]-B[9]
    assert not (only@scalar).any()
    print('Invariant coefficient kills scalar direction, map rank',rank(only))
if __name__=='__main__': main()
