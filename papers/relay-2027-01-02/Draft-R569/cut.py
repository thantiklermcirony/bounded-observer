"""Slater cut of the five-door open transfer. NumPy/SciPy only, no simulation of the growing equilibrium."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from itertools import product
from math import sqrt
import numpy as np
from scipy.linalg import expm
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(56924)
b=.75
I=np.eye
D=lambda x:x.conj().swapaxes(-1,-2)
tr=lambda x:x.trace(axis1=-1,axis2=-2)
def close(a,c,tol=3.e-9):
    assert np.max(np.abs(a-c))<tol,np.max(np.abs(a-c))
def herm(q):
    A=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
    A=A+D(A)
    A-=tr(A)*I(q)/q
    return A*sqrt(q)/np.linalg.norm(A)
def unit(q):
    return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]
basis=np.array([I(2),[[0,1j],[1j,0]],[[0,1],[-1,0]],np.diag([1j,-1j])])
r=np.zeros((5,4))
for k in range(1,5):
    r[:k,k-1]=1
    r[k,k-1]=-k
    r[:,k-1]*=sqrt(5/(4*k*(k+1)))
close(r@r.T,(5*I(5)-1)/4)
G=np.einsum('ik,kab->iab',r,basis)
def assemble(B,C):
    n=B.shape[-1]
    T=np.zeros(B.shape[:-2]+(2*n,2*n),complex)
    X=np.linalg.inv(B)
    T[...,:n,:n]=X
    T[...,:n,n:]=-X@C
    T[...,n:,:n]=-D(C)@X
    T[...,n:,n:]=B+D(C)@X@C
    return (T+D(T))/2
def matrices(U):
    q=U.shape[-1]
    V=np.stack([np.kron(u,u.conj()) for u in U])
    P=np.kron(I(2),sum(V))
    M=sum(np.kron(g,v) for g,v in zip(G,V))
    K=sum(np.kron(D(g),v) for g,v in zip(G,V))
    zero=np.zeros_like(M)
    B=(5+b)*I(4*q*q)-np.block([[zero,P],[D(P),zero]])
    C=np.block([[zero,M],[-D(K),zero]])
    return B,C,assemble(B,C)
def direct(B,C,L):
    n=len(B)
    F=np.kron(I(L),B)-np.kron(I(L,k=-1),I(n))
    R=np.kron(I(L),C)
    return np.linalg.slogdet(np.block([[F,R],[-D(R),D(F)]]))[1]
def ad(X):
    q=len(X)
    return np.kron(X,I(q))-np.kron(I(q),X.conj())
def polar(M):
    U,s,V=np.linalg.svd(M,full_matrices=False)
    assert min(s)>1.e-10
    return U@V
def check(q,L,near):
    n=4*q*q
    if near:
        U=np.array([np.diag(np.exp(1j*rng.uniform(-3,3,q)))@expm(1j*.02*herm(q)) for _ in range(5)])
    else:U=np.array([unit(q) for _ in range(5)])
    B,C,T=matrices(U)
    # Under unitary spin time reversal and color exchange the transfer is fixed.
    swap=I(q*q).reshape(q,q,q*q).transpose(1,0,2).reshape(q*q,q*q)
    J=np.kron(I(4),np.kron(basis[2],swap))
    close(J@J.conj(),-I(2*n))
    close(J@T.conj()@D(J),T)
    logB=np.linalg.slogdet(B)[1]
    M=np.linalg.matrix_power(T,L//2)
    F=polar(M[:,n:]); V=polar(np.linalg.inv(M)[:,:n])
    close(D(F)@V,np.zeros((n,n)))
    Q=F@D(F)
    close(J@Q.conj()@D(J),Q)
    openlog=L*logB+np.linalg.slogdet(D(M[:,n:])@M[:,n:])[1]
    close(openlog,direct(B,C,L))
    lam,U0=np.linalg.eigh(T)
    K=(U0*np.log(lam))@D(U0)
    top=lam>1
    assert openlog/L-logB<=tr(Q@K).real+1e-7
    assert tr(Q@K).real<=sum(np.log(lam[top]))+1.e-8
    W=(F+V)/sqrt(2); R=(F-V)/sqrt(2)
    close(D(W)@Q@W,I(n)/2)
    close(D(W)@Q@R,I(n)/2)
    C0=D(W)@Q@W
    H=np.diag([1,1,0,0,1,1,0,0])
    X=herm(q); Y=herm(q)
    A=np.kron(H,ad(X)); Z=np.kron(H,ad(Y))
    close(J@A.conj()@D(J),-A)
    close(tr(Q@A),0)
    close(tr(Q@(A@Z-Z@A)),0)
    cov=tr(Q@A@(I(2*n)-Q)@Z)
    close(cov.imag,0)
    V1=expm(1j*.46*A/q)
    E=D(V1)@Z@V1-Z
    close(tr(Q@E),0)
    assert np.linalg.norm(E,2)<=.46*np.linalg.norm(A@Z-Z@A,2)/q+1e-8
    # Source of the equal coefficient in the calibrated normalization.
    DX=np.kron(I(4),ad(X))/(sqrt(2)*q)
    DY=np.kron(I(4),ad(Y))/(sqrt(2)*q)
    DC=1j*(DX@DY-DY@DX)*q
    close(tr(C0@DX@(I(n)-C0)@DY),tr(X@Y)/q)
    Z0=1j*(X@Y-Y@X)
    close(tr(DC@DC)/4,tr(Z0@Z0)/(2*q))
    R1=expm(1j*.63*DX)@expm(-1j*.41*DY)
    full=I(2*n)+W@(R1-I(n))@D(W)
    val=np.linalg.det(D(F)@full@F)
    close(val,np.linalg.det((I(n)+R1)/2))
    if q==2:
        # Direct 2^16 equiprobable occupations, no determinant formula.
        occ=np.array(list(product((0,1),repeat=n)),float)
        v=occ@np.linalg.eigvalsh(DX)
        close(np.mean(v**2),1.)
        close(np.mean(v**4),3.-tr(np.linalg.matrix_power(DX,4))/8)
        close(np.mean(np.prod(np.where(occ,np.linalg.eigvals(R1),1),axis=1)),val)
    print(f'q={q} L={L} near={near!s:5} midpoint normalizer, two cuts and pulse identities passed. Site covariance {cov.real/q**2:.7f}')
if __name__=='__main__':
    for q in (2,3,4):
        for near in (True,False):check(q,4,near)

def symbol(z):
    # Vectorized block construction for uniform-grid quadrature.
    P=np.einsum('bi,jk->bjk',z,I(2))
    M=np.einsum('bi,ijk->bjk',z,G)
    K=np.einsum('bi,ijk->bjk',z,D(G))
    B=np.broadcast_to((5+b)*I(4),(len(z),4,4)).astype(complex)
    C=np.zeros_like(B)
    B[:,:2,2:]=-P;B[:,2:,:2]=-D(P)
    C[:,:2,2:]=M;C[:,2:,:2]=-D(K)
    T=assemble(B,C)
    lam,V=np.linalg.eigh(T)
    assert np.max(lam[:,3])<=b+1e-11 and np.min(lam[:,4])>=1/b-1e-11
    P=V[:,:,4:]
    return P@D(P)
if __name__=='__main__':
    z=np.exp(1j*rng.uniform(-3,3,5))
    _,_,T=matrices(np.array([np.diag([v,1]) for v in z]))
    lam,V=np.linalg.eigh(T[1::4,1::4])
    close(symbol(z[None,:])[0],V[:,4:]@D(V[:,4:]))
    H=np.diag([1,1,0,0,1,1,0,0])
    P=symbol(np.ones((1,5)))[0]
    close(tr(P@H@(I(8)-P)@H),1)
    print('Grid of phase pairs, projections onto growing transfer modes')
    print('side   gamma         variance site    variance both')
    for m in (4,6,8,10,12,16,20):
        phase=np.exp(2j*np.pi*np.arange(m)/m)
        # Stream the four-angle grid along first index, reducing peak memory.
        sl=np.array(list(product(phase,repeat=3)))
        tot=np.zeros(3)
        nxt=None
        for j in range(m+1):
            z=np.ones((len(sl),5),complex)
            z[:,0]=phase[j%m];z[:,1:4]=sl
            P=symbol(z)
            if nxt is not None:
                prev=nxt
                tot[0]+=sum(tr(prev@H@(I(8)-prev)@H)).real
                tot[1]+=2*sum(tr(prev@H@(I(8)-P)@H)).real
                tot[2]+=2*sum(tr(prev@(I(8)-P))).real
            nxt=P
        tot/=m**4
        print(f'{m:3d}    {tot[0]:.8f}     {tot[1]:.8f}       {tot[2]:.8f}')
        assert 0<tot[0]<1 and min(tot[1:])>0
    print('Fixed shifts on uniform lists are a deterministic control, not a force sample.')
