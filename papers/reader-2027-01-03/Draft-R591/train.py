"""Autonomous recorded passage. Explicit one-register dynamics with return paths.
The 60-sign result uses exact factorization and integer binomial arithmetic."""
from fractions import Fraction
from math import comb
import numpy as np
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import expm_multiply

def clock():
    n=120
    # All signs after 60 gates, positions 60..120.
    for p in (Fraction(1,2),Fraction(3,4),Fraction(9,10),Fraction(1)):
        failure=sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(60))
        print('120 links, arrival fraction',p,'miss %.12g'%float(failure))
        if p>=Fraction(3,4):assert failure<Fraction(1,10**8)
    assert failure==0
def main():
    clock()
    # Full one-sign field with i=0,1, j=0,1,2, times one blank two-state meter.
    # Evaluated on every field column, both meter states and every readout position.
    h=np.array([i%2+i//2 for i in range(6)])
    J=np.zeros((6,6));K=J.copy()
    for j in range(3):
        J[2*j+1,2*j]=1
        if j<2:
            for i in [0,1]:K[2*j+i+2,2*j+i]=np.sqrt(2)
    D=(J.T@K-J@K.T)/(1j*np.sqrt(2))
    minus=(D@D-D)/2
    V=np.eye(12)+np.kron(minus,np.fliplr(np.eye(2))-np.eye(2))
    assert np.linalg.norm(V@V-np.eye(12))<1e-12
    H0=np.diag(np.repeat(1.724*h+.128,2))
    assert np.linalg.norm(H0@V-V@H0)<1e-12
    rng=np.random.default_rng(591)
    rows=0
    for j in (3,6,9):
        n=12
        for r in range(4):
            A=np.zeros((n+1,n+1),complex)
            b=np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))
            if r:
                b=b*rng.uniform(.2,1.25,n)*np.exp(1j*rng.normal(size=n))
                A+=np.diag(rng.normal(size=n+1)*2)
            A+=np.diag(b,-1)+np.diag(b.conj(),1)
            # Direct block propagation, with the gate on the edge (j-1,j).
            H=np.kron(A,np.eye(12))+np.kron(np.eye(n+1),H0)
            H[j*12:(j+1)*12,(j-1)*12:j*12]=b[j-1]*V
            H[(j-1)*12:j*12,j*12:(j+1)*12]=b[j-1].conj()*V
            assert np.linalg.norm(H-H.conj().T)<1e-12
            U=np.eye(H.shape[0],dtype=complex)[:,:12]
            for t in (.563,np.pi/2,2.71):
                direct=expm_multiply(-1j*t*csc_matrix(H),U)
                prop=expm_multiply(-1j*t*A,np.eye(n+1)[:,0])
                free=np.diag(np.exp(-1j*t*H0.diagonal()))
                desired=np.vstack([a*(V@free if k>=j else free) for k,a in enumerate(prop)])
                assert np.linalg.norm(direct-desired)<1.e-10
                rows+=direct.shape[1]
    print(rows,'full input columns, direct evolution and conditional formula agree')
    print('Three contact positions, tuned and disordered paths, before and after first transfer')
if __name__=='__main__':main()
