"""Reference recurrence and independent small explicitly tagged Hamiltonian."""
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply, eigsh
import numpy as np
from arrival import graph


def direct(C,L,m,depth,t):
    # Construct from local moves including bit, independent of the counter quotient.
    inside=[(x,y) for y in range(1,C) for x in range(1,C+1-y)]
    outside=[(x,y) for x in range(1,C) for y in range(0,-depth,-1)]
    label={(x,y,b):i for i,(x,y,b) in enumerate(
        ( (x,y,b) for x,y in inside+outside for b in (0,1)))}
    H=np.zeros((len(label),len(label)))
    for (x,y,b),i in label.items():
        def out(u,v,weight,flip):
            if (u,v,b^flip) in label:
                H[i,label[u,v,b^flip]]=weight
        if y>0:
            if y>=2:
                out(x+1,y-1,2,1)
            else:
                out(x,0,2,0)
            out(x-1,y+1,2,1)
            if y in (1,2):
                out(x,3-y,m,1)
            if x in (1,2):
                out(3-x,y,m,0)
        else:
            out(x,y+1,2,0)
            out(x,y-1,2,0)
    assert np.array_equal(H.T,H)
    E,V=np.linalg.eigh(H)
    psi=V@(np.exp(-1j*t*E)*V[label[1,L-1,0]])
    A,B,idx,M=graph(C,depth)
    start=np.zeros(A.shape[0])
    start[idx[1,L-1]]=1
    free=expm_multiply(-1j*t*(A+m*B),start,traceA=0.)
    for (x,y,b),i in label.items():
        j=idx[x,y] if y>0 else M+(x-1)*depth-y
        expect=free[j] if b==(L-2-max(0,y-1))%2 else 0.
        assert abs(psi[i]-expect)<1e-10


def test():
    for L in (3,5,8):
        for t in (2.,7.,17.):
            direct(8,L,.5,5,t)
    print("9 direct dense labelled states agree with the reduction to 1e-10")
    for cap,depth in [(48,112),(62,112),(48,12)]:
        A,B,idx,M=graph(cap,depth)
        H=A+.55*B
        psi=np.zeros((len(idx)+(cap-1)*depth,2))
        psi[idx[1,34],0]=psi[idx[1,35],1]=1.
        v=expm_multiply(-1j*H,psi,start=0.,stop=72.,num=37,traceA=0.)
        norms=np.sum(abs(v)**2,axis=1)
        assert np.max(abs(norms-1))<1e-10
        p=np.sum(abs(v[:,M:])**2,axis=1)
        if depth==112:
            assert p[24:31].min()>.95
        else:
            assert p[24:31].min()<.75
        print("cap",cap,"depth",depth,"m=0.55")
        for i in [5,10,20,24,27,30,36]:
            print(2*i,*(f"{x:.7f}" for x in p[i]))
    A,B,idx,M=graph(48,1)
    H=(A+.45*B).tocsr()[:M,:M]
    H=H.tolil()
    for i in range(1,48):
        H[idx[i,1],idx[i,1]]+=2
    e=eigsh(H.tocsr(),k=1,which="LA",v0=np.ones(M),return_eigenvectors=False)[0]
    assert e>4
    print("Single-lane effective upper-edge eigenvalue",f"{e:.7f}")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    test()
