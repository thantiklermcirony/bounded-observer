"""An autonomous path Hamiltonian, simulated before observing either pointer or clock."""
import numpy as np
from math import pi,cos,sin,sqrt
from scipy.sparse import bmat,csr_matrix,diags
from scipy.sparse.linalg import expm_multiply

tol=3e-10


def switch(a,b):
    diff=a-b
    return np.eye(len(a))-np.outer(diff,diff.conj())


def machine(m,r,phase):
    # States 01,1 ; 10,1 ; 11,0 ; 00,2. The bare energy is 2g on all four.
    u,v,a,b=np.eye(4)
    S,T=(u-v)/sqrt(2),(u+v)/sqrt(2)
    C=np.column_stack([S,T,a,b])
    A=switch(u,a)@switch(v,b)
    B=switch(u,b)@switch(v,a)
    V=np.diag([1,1,np.exp(1j*phase),np.exp(-1j*phase)])
    empty,yes,no=np.eye(3)
    write=switch(np.kron(S,empty),np.kron(u,yes))@switch(np.kron(T,empty),np.kron(u,no))
    def basic(G):
        return csr_matrix(np.kron(np.eye(m),np.kron(G,np.eye(3))))
    slot=np.zeros((m*4,m*4),complex)
    for i in range(m):
        j=(i-1)%m
        slot[j*4:(j+1)*4,i*4:(i+1)*4]=B if i==0 else V
    gates=[basic(C),basic(A)]+[csr_matrix(np.kron(slot,np.eye(3)))]*m
    gates+=[csr_matrix(np.kron(np.eye(m),write))]+[basic(np.eye(4))]*(r-1)
    D=len(gates)+1
    h=12*m
    for O in gates:
        assert np.max(abs((O.conj().T@O).toarray()-np.eye(h)))<tol
    rows=[[None for _ in range(D)] for _ in range(D)]
    for i,G in enumerate(gates):
        rows[i+1][i]=G
        rows[i][i+1]=G.conj().T
    H=bmat(rows,format='csr',dtype=complex)
    X=np.zeros((H.shape[0],m),complex)
    for n in range(m):
        X[n*12,n]=1
    # Dressed histories for the bare-energy launch space, independent of the direct propagation.
    Y=[X[:h]]
    for G in gates:
        Y.append(G@Y[-1])
    return H,X,np.array(Y)


def main():
    m,r=5,10
    H,X,Y=machine(m,r,pi/8)
    D,h,_=Y.shape
    P=np.arange(m)*pi/8
    for n in range(m):
        target=np.zeros(h,dtype=complex)
        target[n*12+1]=-cos(P[n])
        target[n*12+2]=1j*sin(P[n])
        assert np.max(abs(Y[-r:,:,n]-target))<tol
    data=expm_multiply(-1j*H,X,start=0.,stop=25.,num=51)
    for value in data:
        A=value.reshape(D,m,4,3,m)
        dist=(abs(A)**2).sum(axis=(0,1,2))
        ready=(abs(A[-r:])**2).sum(axis=(0,1,2,3))
        assert max(ready)-min(ready)<tol
        assert np.max(abs(dist[2]-ready*np.sin(P)**2))<tol
        assert np.max(abs(dist[1]-ready*np.cos(P)**2))<tol
        assert np.max(abs(dist[0]+ready-1))<tol
    print('Full Hamiltonian dimension',H.shape[0],'readings checked',len(data)*m)
    j=np.arange(1,D+1)
    eigen=np.sqrt(2/(D+1))*np.sin(pi*np.outer(j,j)/(D+1))
    ready=np.sum(eigen[-r:]**2,axis=0)
    assert abs(ready@eigen[0]**2-(r+.5)/(D+1))<tol
    for q in range(D):
        vec=eigen[:,q,None,None]*Y
        en=2*cos((q+1)*pi/(D+1))
        Z=vec.reshape(D*h,m)
        assert np.max(abs(H@Z-en*Z))<tol
        Z=Z.copy()
        Z[0:(D-r)*h]=0
        # Removal of the unready coordinates leaves exact overlap ready[q] with this mode.
        again=np.einsum('j,jhm->hm',eigen[:,q],Z.reshape(D,h,m))
        assert np.max(abs(again-ready[q]*Y[-1]))<tol
    for blank,expected in [(0.,1.),(.5,.5)]:
        F=diags(np.tile([blank,1.,0.],D*m*4))
        K=(H@F-F@H).tocsr()
        nz=np.flatnonzero(K.getnnz(axis=1))
        assert abs(np.linalg.norm(K[nz,:][:,nz].toarray(),ord=2)-expected)<tol
    print('All',D,'clock modes checked. Long mean ready',format((r+.5)/(D+1),'.8f'))
    print('Pointer commutator norms in units of hopping, 1 and 0.5.')
    for m,r in [(5,72),(9,120),(9,1200)]:
        D=m+3+r
        print('Lag choices',m,'ready sites',r,'mean ready',format((r+.5)/(D+1),'.8f'))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    main()
