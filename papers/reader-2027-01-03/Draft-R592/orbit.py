"""Equivariance and the response on a curvature orbit, exact integer checks."""
from itertools import combinations,combinations_with_replacement
from fractions import Fraction as Q
import numpy as np

g=np.diag([1,-1,-1,-1])
B=list(combinations(range(4),2))
S=list(combinations_with_replacement(range(4),2))
def tensor(K):
    assert K[0,5]-K[1,4]+K[2,3]==0 and (K==K.T).all()
    T=np.zeros((4,)*4,dtype='int64')
    for a,(i,j) in enumerate(B):
        for b,(k,l) in enumerate(B):
            T[i,j,k,l]=T[j,i,l,k]=K[a,b]
            T[i,j,l,k]=T[j,i,k,l]=-K[a,b]
    return T
def tr(A):
    return np.sum(A*g)
def project(A):
    return A*4-tr(A)*g
def contract(T,W):
    return np.einsum('acbd,cd->ab',T,W)
def orbit(T):
    unit=np.eye(4,dtype='int64')
    bases=[]
    for i,j in S:
        E=np.outer(unit[i],unit[j])
        bases.append(E+E.T if i!=j else E)
    A=[E+tr(-E)*bases[0] for E in bases[1:]]
    blocks=[]
    for a,b in B:
        X=np.zeros_like(g)
        X[a,b]=1; X[b,a]=-g[a,a]*g[b,b]
        assert not (X.T@g+g@X).any()
        R=0
        for k in range(4):
            R=R+np.moveaxis(np.tensordot(X,T,axes=([1],[k])),0,k)
        cols=[-project(contract(R,W)) for W in bases]+[X@z+z@X.T for z in A]
        assert all(tr(z)==0 for z in cols)
        blocks.append(np.array([[z[i,j] for z in cols] for i,j in S[1:]]))
    mat=np.vstack(blocks)
    known=project(contract(T,g))
    v=np.array([g[i,j] for i,j in S]+[known[i,j] for i,j in S[1:]])
    assert not (mat@v).any()
    return mat

def reduce(M):
    piv={};picks=[]
    for i,v in enumerate(M):
        a=list(map(lambda t:Q(int(t)),v))
        for j in sorted(piv):
            if a[j]:a=[x-a[j]*y for x,y in zip(a,piv[j])]
        c=next((j for j,x in enumerate(a) if x),None)
        if c is not None:
            piv[c]=[x/a[c] for x in a];picks.append(i)
    return picks,sorted(piv)
def main():
    V=np.array([[2,1,0,0,0,0],[1,3,1,0,0,0],[0,1,5,0,0,0],
          [0,0,0,7,1,0],[0,0,0,1,11,1],[0,0,0,0,1,13]],int)
    for name,M in [('flat',np.zeros((6,6),int)),('constant',np.diag([-1]*3+[1]*3)),
                 ('isotropic',np.diag([-1]*3+[2]*3)),('product',np.diag([2,0,0,0,0,1])),
                 ('diagonal',np.diag([2,3,5,7,11,13])),('example',V)]:
        A=orbit(tensor(M))
        rows,cols=reduce(A)
        print(name,'rank',len(rows),'freedoms',19-len(rows))
        if name=='example':
            print('minor rows',rows,'columns',cols)
if __name__=='__main__':main()
