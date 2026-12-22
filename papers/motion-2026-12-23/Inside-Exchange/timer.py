"""An autonomous implementation with exact moment checks and dense numerical controls."""
from math import comb,factorial,pi,sqrt
from fractions import Fraction as F
import numpy as np

def measure(L,shift):
    # Cardinal B-spline of order 2L+1 at every point of the shifted lattice.
    n=2*L+1
    A={}
    for j in range(n):
        x=shift+j
        w=sum((-1)**k*comb(n,k)*(x-k)**(n-1) for k in range(j+1))/factorial(n-1)
        if w:A[x]=w
    assert sum(A.values())==1 and all(v>0 for v in A.values())
    assert len(A)>=L+1
    return A

def jacobi(weights):
    # Discrete Stieltjes recurrence. All diagonal and squared off-diagonal
    # entries are computed over rational numbers.
    x=list(weights);w=list(weights.values())
    def dot(a,b):return sum(i*j*k for i,j,k in zip(a,b,w))
    p=[1]*len(x)
    prev=[0]*len(x)
    diag=[];sq=[0]
    for j in range(len(x)):
        q=[z*u for z,u in zip(x,p)]
        a=dot(p,q)/dot(p,p)
        nxt=[t-a*u-sq[j]*v for t,u,v in zip(q,p,prev)]
        b=dot(nxt,nxt)/dot(p,p)
        diag.append(a)
        sq.append(b)
        prev,p=p,nxt
    assert sq[-1]==0 and all(b>0 for b in sq[1:-1])
    return diag,sq[1:-1]

def matrix(L,shift):
    diag,off=jacobi(measure(L,shift))
    A=np.zeros((2*L+1,2*L+1))
    for j,z in enumerate(diag):A[j,j]=float(z)
    for j,z in enumerate(off):A[j,j+1]=A[j+1,j]=sqrt(z)
    return A

def moments():
    for L in (1,2,3,5,13):
        ref=None
        for shift in map(F,('0','1/13','1/4','1/3','1/2','2/3','11/12')):
            A=measure(L,shift)
            diag,sq=jacobi(A)
            assert diag[0]==F(2*L+1,2) and sq[0]==F(2*L+1,12)
            m=([sum(w*x**k for x,w in A.items()) for k in range(2*L+1)],diag[:L],sq[:L])
            if ref is None:ref=m
            assert m==ref
            J=matrix(L,shift)
            e=np.linalg.eigvalsh(J[:len(A),:len(A)])
            assert np.max(np.abs(e-np.array(list(A),float)))<1e-10
        print('L',L,'exact agreement through degree',2*L,'and first',L,'links on 7 lattices.')

def dense(L,kind):
    # Tensor order: timer, entire replica, entire data. Input replica is all zero.
    D=2**L; n=2*L+1
    excitation=np.diag([k.bit_count() for k in range(D)])
    levels=excitation.diagonal()
    U=np.zeros((D,D),complex)
    family=[F(0),F(1,3),F(1,2),F(3,4)]
    tails={}
    for val in range(L+1):
        indices=np.flatnonzero(levels==val)
        V=np.eye(D)[:,indices]
        if kind=='coherent':
            V=V@np.fft.fft(np.eye(len(indices)),axis=0,norm='ortho')
        for k,j in enumerate(indices):
            s=family[j%4]
            A=np.outer(V[:,k],V[:,k].conj())
            U+=np.exp(-2j*pi*float(s))*A
            tails[s]=tails.get(s,0)+A
    assert np.linalg.norm(U@U.conj().T-np.eye(D))<1e-12
    X=np.eye(D**2)
    H=np.zeros((n*D**2,n*D**2),complex)
    J=matrix(L,F(0))
    def block(j):return slice(j*D**2,(j+1)*D**2)
    for j in range(L):
        mask=(1<<j)|(D<<j)
        S=X[[z if (z&mask) in (0,mask) else z^mask for z in range(D**2)]]
        H[block(j),block(j)]=J[j,j]*X
        H[block(j),block(j+1)]=H[block(j+1),block(j)]=J[j,j+1]*S
    for s,A in tails.items():
        sl=slice(L*D**2,None)
        H[sl,sl]+=np.kron(matrix(L,s)[L:,L:],np.kron(A,np.eye(D)))
    en=np.tile((levels[:,None]+levels[None,:]).ravel(),n)
    assert np.linalg.norm(H*(en[:,None]-en[None,:]))<1e-12
    ew,V=np.linalg.eigh(H)
    # Test a full linear map, including superpositions and any reference system.
    Y=V@(np.exp(-2j*pi*ew)[:,None]*V[:D,:].conj().T)
    expected=np.zeros_like(Y);expected[:D]=U
    assert np.linalg.norm(Y-expected)<1e-10
    if kind=='coherent':assert np.linalg.norm(U-np.diag(U.diagonal()))>.1
    print('Dimension',len(H),kind,'all columns match at 2*pi within 1e-10, including helper return.')
    # Time offsets in the interaction picture. Test both signs, with a reference.
    psi=np.eye(D)/sqrt(D)
    dst=(U@psi).ravel()
    ideal=np.outer(dst,dst.conj())
    ratios=[]
    for dt in (-.3,-.15,-.03,.03,.15,.3):
        Vt=V@(np.exp(-1j*(2*pi+dt)*ew)[:,None]*V[:D,:].conj().T)
        M=(Vt@psi).reshape(n*D,D*D)
        density=M.T@M.conj()
        err=np.abs(np.linalg.eigvalsh(density-ideal)).sum()/2
        assert err<=n*dt**2/12+1e-11
        ratios.append(err/(n*dt**2/12))
    print('Six timing offsets. Largest ratio of distance to bound %.6f'%max(ratios))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    moments()
    dense(1,'phases')
    dense(2,'coherent')
    dense(3,'coherent')
