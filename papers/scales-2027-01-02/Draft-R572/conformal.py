"""R572. Independent Voronoi and squared-length calculations on periodic samples."""
from itertools import product
from collections import Counter, defaultdict
import numpy as np
from scipy.spatial import HalfspaceIntersection, ConvexHull
from tables572 import pairs, tables


def canonical(cell):
    cell=sorted(cell)
    shift=cell[0][1:]
    return tuple((i,)+tuple(a-b for a,b in zip(v,shift)) for i,*v in cell),shift


def triangulate(X,M):
    # Construct each complete Voronoi cell, not a cut in a rectangular window.
    d=len(M)
    sigma=np.linalg.svd(M,compute_uv=False)[-1]
    simplices=Counter()
    dual={}
    def loc(t):
        return X[t[0]]+np.array(t[1:])@M
    for i,x in enumerate(X):
        root=(i,)+(0,)*d
        for s in (1,2,3):
            labels=[(j,)+a for a in product(range(-s,s+1),repeat=d)
                    for j in range(len(X)) if (j,)+a!=root]
            Y=np.array([loc(l)-x for l in labels])
            H=np.column_stack((Y,-np.sum(Y*Y,1)/2))
            P=HalfspaceIntersection(H,np.zeros(d))
            R=np.linalg.norm(P.intersections,axis=1).max()
            # Coefficients of X in the chosen lattice cell are in [0,1).
            # No further bisector can touch if omitted distances exceed 2R.
            if s*sigma>2*R+1.e-8:break
        else:raise ValueError("Could not certify cell cover")
        groups=defaultdict(list)
        for v,flags in zip(P.intersections,P.dual_facets):
            assert len(flags)==d
            simplices[canonical([root]+[labels[k] for k in flags])[0]]+=1
            for k in flags:groups[k].append(v)
        for k,v in groups.items():
            Q=np.linalg.qr(Y[k][:,None],mode="complete")[0][:,1:]
            area=ConvexHull(np.array(v)@Q).volume
            key=canonical([root,labels[k]])[0]
            if key in dual:
                np.testing.assert_allclose(area,dual[key],atol=1.e-9)
            dual[key]=area
    assert set(simplices.values())=={d+1}
    cells=sorted(simplices)
    coords=np.array([[loc(t) for t in cell] for cell in cells])
    local,V=tables(coords)
    np.testing.assert_allclose(V.sum(),abs(np.linalg.det(M)),atol=1.e-11)
    edges=sorted(dual)
    to_i={e:i for i,e in enumerate(edges)}
    ix,z=zip(*(canonical([cell[i],cell[j]]) for cell in cells for i,j in pairs(d)))
    idx=np.array([to_i[x] for x in ix]).reshape(len(cells),-1)
    return edges,dual,local,idx,np.asarray(z).reshape(len(cells),-1,d)


def inner(A):
    return A.conj().T


def solve(X,M,k,data):
    n,d=X.shape
    edges,dual,local,idx,z=data
    m=len(edges)
    K=np.zeros((m,m),complex)
    phase=np.exp(1j*(z@k))
    np.add.at(K,(idx[:,:,None],idx[:,None,:]),local*phase[:,:,None].conj()*phase[:,None,:])
    C=np.zeros((m,n),complex)
    D=np.zeros_like(C)
    B=np.zeros((m,n*d),complex)
    weights=[]
    for r,e in enumerate(edges):
        i=e[0][0]
        j,*shift=e[1]
        y=X[j]-X[i]+np.asarray(shift)@M
        s=y@y
        f=np.exp(1j*(np.asarray(shift)@k))
        C[r,i]+=s
        C[r,j]+=s*f
        D[r,i]-=1
        D[r,j]+=f
        B[r,d*i:d*i+d]-=2*y
        B[r,d*j:d*j+d]+=2*f*y
        weights.append(dual[e]/np.sqrt(s))
    factor={3:2,4:6}[d]
    lhs=inner(C)@K@C
    rhs=factor*inner(D)@(np.array(weights)[:,None]*D)
    err=np.linalg.norm(lhs-rhs)/np.linalg.norm(rhs)
    assert err<2.e-8,err
    assert np.linalg.norm(K@B)<1.e-8*np.linalg.norm(K)*np.linalg.norm(B)
    sv=np.linalg.eigvalsh(K)
    tol=max(abs(sv))*1.e-9
    gauge=d*n+(d*(d-1)//2 if not k.any() else 0)
    pos=n-int(not k.any())
    inertia=(int(sum(sv>tol)),int(sum(sv < -tol)),int(sum(abs(sv)<=tol)))
    assert inertia==(pos,m-gauge-pos,gauge),inertia
    # Find the restriction to the K-orthogonal complement of the scale field.
    _,_,vh=np.linalg.svd(inner(C)@K,full_matrices=True)
    Q=inner(vh)[:,pos:]
    assert np.linalg.eigvalsh(inner(Q)@K@Q).max()<tol
    return inertia,err


if __name__=="__main__":
    rng=np.random.default_rng(572840)
    for d,n in [(3,6),(3,13),(4,7),(4,11)]:
        M=np.linalg.cholesky(np.eye(d)-np.ones((d,d))/(d+1))
        M=M@(np.eye(d)+rng.normal(size=(d,d))*.025)
        X=rng.random((n,d))@M
        info=triangulate(X,M)
        for name,k in [("untwisted",np.zeros(d)),("alternating",np.pi*np.ones(d)),
                       ("generic",rng.uniform(-3.,3.,d))]:
            ans,err=solve(X,M,k,info)
            print("d",d,"N",n,"E",len(info[0]),name,"(+,-,0)",ans,"relative error below 2e-8")
    print("All independent dual volume, scale, gauge, index and complement checks passed")
