"""Exact front, Codazzi and finite-direction checks for R592. No fitted data."""
from itertools import combinations,combinations_with_replacement,permutations,product
from math import prod
import numpy as np
from orbit import reduce, B,S,g

def epsilon(n):
    A=np.zeros((n,)*n,dtype=int)
    for a in permutations(range(n)):
        A[a]=(-1)**sum(a[i]>a[j] for i,j in combinations(range(n),2))
    return A
def det(M):
    n=len(M)
    e=epsilon(n)
    return sum(int(e[t])*prod(int(M[i,j]) for i,j in enumerate(t)) for t in permutations(range(n)))
def ad(M):
    return np.array([[(-1)**(i+j)*det(np.delete(np.delete(M,j,0),i,1))
                      for j in range(len(M))] for i in range(len(M))],int)
def basis(n):
    for i,j in combinations_with_replacement(range(n),2):
        z=np.zeros((n,n),int)
        z[i,j]=z[j,i]=1
        yield z
def box(M):
    E=epsilon(3)
    cols=[]
    for H in basis(3):
        A=np.einsum('aci,bdj,ij,cd->ab',E,E,H,M)
        cols.append([A[i,j] for i,j in combinations_with_replacement(range(3),2)])
    return np.array(cols).T
def derivative():
    E=epsilon(4)
    # C_a,cd = derivative of symmetric W_cd
    deriv=np.array([np.einsum('a,cd->acd',ea,x) for ea in np.eye(4,dtype=int) for x in basis(4)])
    nullity=np.zeros((40,20),int)
    slots=list(combinations_with_replacement(range(4),3))
    for i,(a,cd) in enumerate(product(range(4),S)):
        nullity[i,slots.index(tuple(sorted((a,)+cd)))]=1
    steps=[]
    for d in product((0,1,-1),repeat=4):
        if next((t for t in d if t),0)!=1:continue
        d=np.array(d)
        D=np.einsum('acij,i->acj',E,d)
        for H in basis(4):
            U=np.einsum('ack,bdl,kl->acbd',D,D,H)
            assert not np.einsum('b,acbd->acd',d,U).any()
            V=np.einsum('acbd,kacd->kb',U,deriv)@g
            steps.extend(d[i]*V[:,j]-d[j]*V[:,i] for i,j in B)
    M=np.array(steps)
    assert not (M@nullity).any() and len(reduce(nullity)[0])==20
    assert len(reduce(M)[0])==20
    print('Third derivative obstruction',M.shape,'exact rank 20, kernel equals 20 symmetric triples')
def example():
    # Six axes, then three 3-4-5 diagonals as null covectors.
    axes=np.eye(3,dtype=int)
    dirs=[np.r_[1,s*e] for e in axes for s in (1,-1)]
    dirs+=[np.r_[5,3*axes[i]+4*axes[j]] for i,j in combinations(range(3),2)]
    assert all(x@g@x==0 for x in dirs)
    M=np.array([[x@z@x for z in basis(4)] for x in dirs])
    assert len(reduce(M)[0])==9
    # The first eight fronts do not separate this small yz shear.
    C=g*10;C[2,3]=C[3,2]=1
    assert np.linalg.det(C)<0
    gaps=[int(x@C@x) for x in dirs]
    assert gaps==[0]*8+[24]
    print('Nine null comparisons, rank 9. Shear defects',gaps)
    lines=[dirs[i] for i in (0,1,2,4)]
    assert det(np.array(lines))!=0
    for n in [3,4]:
        rows=[]
        for x in lines[:n]:
            y=g@x
            for i,j in B:
                rows.append([int(y[i]*(z@x)[j]-y[j]*(z@x)[i]) for z in basis(4)])
        print(n,'matched tangent lines, rank',len(reduce(rows)[0]))
        assert len(reduce(rows)[0])==(8 if n==3 else 9)
    W=np.diag([7,-5,-5,-5])
    for x in dirs:
        A=ad(W)
        assert 7*A[0,0]==5*(-A[1,1])
        assert x@A@x!=0
def main():
    for n in range(4):
        W=np.diag([1]*n+[0]*(3-n))
        T=box(W);r=len(reduce(T)[0])
        print('Restricted form rank',n,'front map rank',r,'physical kernel',6-r)
        assert r==[0,3,4,6][n]
    rng=np.random.default_rng(592)
    for _ in range(64):
        A=rng.integers(-4,5,(4,4));W=A+A.T
        x=np.r_[1,rng.integers(-3,4,3)]
        P=np.vstack([-x[1:],np.eye(3,dtype=int)])
        M=P.T@W@P
        assert det(M)==x@ad(W)@x
        assert det(box(M))==-2*det(M)**2
    print('64 exact cofactor restrictions and determinant identities')
    example();derivative()
if __name__=='__main__':main()
