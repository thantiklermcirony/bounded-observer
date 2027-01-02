"""Two mobile readers on a relative gap graph, tiny-caps direct matrix check."""
import numpy as np
from scipy.sparse import coo_matrix, kron, eye, csr_matrix
from scipy.sparse.linalg import expm_multiply

def blocks(cap,depth):
    sites=[(u,v) for u in range(1,cap) for v in range(1,cap+1-u)]
    active=len(sites)
    sites.extend((u,-k) for u in range(1,cap) for k in range(depth))
    where={s:i for i,s in enumerate(sites)}
    # Integer matrices for 4H at m=1/2. Rows of the three terms are
    # scalar, single-endpoint flips summed, and unchanged toggles.
    def edges(family):
        r,c,z=[],[],[]
        for u,v in sites:
            moves=[]
            if family=='both':
                if v>1: moves.append(((u+1,v-1),8))
                if v==1 and u+2<=cap: moves.append(((u,2),2))
            if family=='out':
                if v>1: moves.append(((u+1,v-1),4))
                if v==1 and u+2<=cap: moves.append(((u,2),1))
            if family=='same':
                if u==1 and v>=1 and v+2<=cap: moves.append(((2,v),2))
                if v<=1 and v>1-depth: moves.append(((u,v-1),8))
            for t,w in moves:
                i,j=where[u,v],where[t]
                r.extend((i,j));c.extend((j,i));z.extend((w,w))
        return coo_matrix((z,(r,c)),shape=(len(sites),len(sites)),dtype=np.int64).tocsr()
    return active,where,edges('same'),edges('out'),edges('both')

def test(cap,depth):
    A,idx,S,T,U=blocks(cap,depth)
    n=len(idx)
    X=csr_matrix([[0,1],[1,0]],dtype=np.int64)
    I=eye(2,dtype=np.int64)
    # Unnormalized code columns (00+11,01+10).
    code=csr_matrix([[1,0],[0,1],[0,1],[1,0]],dtype=np.int64)
    swap=eye(4,dtype=np.int64).tocsr()[[0,2,1,3]]
    embed=kron(eye(n,dtype=np.int64),code)
    H=kron(S,eye(4,dtype=np.int64))+kron(T,kron(X,I)+kron(I,X))
    L=kron(S,I)+kron(U,X)
    M=kron(eye(n,dtype=np.int64),swap)
    assert (H@embed-embed@L).count_nonzero()==0
    assert (M@H-H@M).count_nonzero()==0
    assert (H-H.T).count_nonzero()==0
    assert (embed.T@embed-2*eye(2*n,dtype=np.int64)).count_nonzero()==0
    if cap==48:
        print('cap 48 depth 112 active',A,'joint states',4*n,'intertwining and exchange exact')
        return
    for length in (4,5,cap):
        src=idx[1,length-1]
        v=np.zeros(n);v[src]=1
        blank=np.kron(v,np.array([1,0,0,1])/np.sqrt(2))
        product=np.kron(v,np.array([1,0,0,0]))
        for t in (1.75,2.75,4.25):
            p=expm_multiply((-1j*t/4)*(S+U),v)
            prob=np.linalg.norm(p[A:])**2
            assert prob>1e-10
            for start,scale in [(blank,1.),(product,.5)]:
                q=expm_multiply((-1j*t/4)*H,start).reshape(n,4)
                ready=np.sum(abs(q[A:])**2,axis=0)
                off=[0,3] if length%2 else [1,2]
                assert sum(ready[off])<1e-23
                assert abs(sum(ready)-scale*prob)<1e-12
    print('cap',cap,'depth',depth,'joint states',4*n,'intertwining and exchange exact')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for args in [(6,3),(8,9),(12,8)]:
        test(*args)
    print('54 labelled evolutions. Ready probability agrees to 1e-12. Wrong mass below 1e-23.')
    print('Product blank gives exactly half in the model. Full cap 48 tested algebraically below.')
    test(48,112)
    A,idx,S,T,U=blocks(48,112)
    assert (2*T-U).count_nonzero()==0 and (S-S.T).count_nonzero()==0
    from arrival import graph
    A0,B0,ix,active=graph()
    assert all(idx[key]==i for key,i in ix.items())
    assert active==A and ((S+U)-(4*A0+2*B0)).count_nonzero()==0
    print('Bare motion exactly matches arrival.py at m=1/2.')
