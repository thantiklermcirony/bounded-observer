"""Finite tests for noncommuting costs, Gram jets and canonical identities."""
import numpy as np
from math import sqrt
rng=np.random.default_rng(701)
def sym(d):
    a=rng.normal(size=(d,d))
    return (a+a.T)/2
def herm(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return (a+a.conj().T)/2
def tr(a):return np.trace(a)/len(a)
def q(a):return np.sum(abs(a)**2)/len(a)
def comm(a,b):return a@b-b@a
def diag(a,b):
    from scipy.linalg import block_diag
    return block_diag(a,b)
def cost(x):return sum(q(u) for u in x)
def extra(x):return q(comm(x[0],x[1]))
def add(x,y):return [np.kron(a,np.eye(len(b)))+np.kron(np.eye(len(a)),b) for a,b in zip(x,y)]
def same(a,b):assert np.allclose(a,b,atol=1e-9,rtol=1e-10)
def costs():
    for d in range(2,6):
        e=d+1
        for _ in range(32):
            x=[herm(d) for j in range(4)]
            y=[a-tr(a)*np.eye(e) for a in (herm(e) for j in range(4))]
            for f in (cost,extra):
                same(f(add(x,y)),f(x)+f(y))
                same(f([diag(a,b) for a,b in zip(x,y)]),(d*f(x)+e*f(y))/(d+e))
            split=[diag(a[:1,:1],a[1:,1:]) for a in x]
            assert cost(split)<=cost(x)
    print('128 tuple flag, centered tensor and trace erasure checks.')
    A=np.array([[1.,0],[0,-1.]])
    B=np.array([[0.,1],[1,0]])
    def rival(x):return cost(x)+extra(x)
    a=[2*A,np.zeros_like(B)]
    b=[np.zeros_like(A),2*B]
    assert rival(a)==rival(b)==4 and rival([A,B])==6
    print('Commutator rival. Before erasure 4, after 6.')
    # No matrix normalization by copy number in the actual cost.
    # Here k<=7 permits independent checks using the actual tensor sums.
    x=[A,B,1j*A@B]
    s=x
    for k in range(1,8):
        if k>1:s=add(s,x)
        z=[u/sqrt(k) for u in s]
        same(extra(z),4/k)
        same(extra(s),4*k)
        for u in z:
            same(q(u@u),3-2/k)
            same(q(u),1)
    print('Tensor moment and commutator tests through dimension 128.')
def jets():
    for _ in range(128):
        # Four normal coordinates in the target at a point.
        v=rng.normal(size=(3,4))
        v[:,:3]+=4*np.eye(3)
        dy=np.array([sym(3) for a in range(3)])
        h=np.zeros((3,3,4))
        for i in range(3):
            for j in range(3):
                pro=np.array([dy[i,j,k]+dy[j,i,k]-dy[k,i,j] for k in range(3)])
                h[i,j]=np.linalg.lstsq(v,pro,rcond=None)[0]
        same(h,h.transpose(1,0,2))
        for i in range(3):
            same((h[i]@v.T+v@h[i].T)/2,dy[i])
        j=rng.normal(size=3)/100
        p=v.T@np.linalg.solve(v@v.T,j)
        r=np.linalg.svd(v,full_matrices=True)[2][-1]
        p=p+sqrt(1-p@p)*r
        same(v@p,j)
        same(p@p,1)
        X=sym(3)
        dx=sym(3)
        b=1+rng.random()
        T=-1-rng.random()
        lam=rng.normal()
        def f(Y):return -b/T*(np.trace(Y@Y)-np.trace(Y)**2/2)-lam*T*np.trace(Y)/2
        def B(Y):
            # Differentiate by polarization along the six symmetric directions.
            r=np.empty((3,3))
            for i in range(3):
                for j in range(3):
                    e=np.zeros((3,3))
                    e[i,j]=1
                    e=(e+e.T)/2
                    r[i,j]=(f(Y+e)-f(Y-e))/2
            return r-np.trace(r)*np.eye(3)
        same(T*(B(X+dx)-B(X)),-2*b*dx)
        t=rng.normal()
        w=rng.normal(size=3)
        Z=np.array([[t+w[2],w[0]-1j*w[1]],[w[0]+1j*w[1],t-w[2]]])
        same(np.linalg.eigvalsh(Z),[t-np.linalg.norm(w),t+np.linalg.norm(w)])
        same(np.linalg.det(Z),2*tr(Z)**2-tr(Z@Z))
    print('128 Gram derivatives, local constraints, lapse coefficients and two-channel cone checks.')
    # Dimension of symmetric D with D X symmetric for all symmetric X.
    from fractions import Fraction
    basis=[]
    for i in range(3):
        for j in range(i+1):
            t=np.zeros((3,3)); t[i,j]=t[j,i]=1
            basis.append(t)
    M=np.array([np.concatenate([comm(D,x).flatten() for x in basis]) for D in basis])
    assert np.linalg.matrix_rank(M)==5
    print('Symmetric directions 6. Allowed gradient tensors after commutation 1.')
if __name__=='__main__':
    costs()
    jets()
