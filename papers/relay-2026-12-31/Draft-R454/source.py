"""R454. Local spin realization versus the spectral string Hamiltonian.
Python 3.11, NumPy and SciPy. No external inputs.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"

from itertools import combinations
from math import pi,sqrt
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply


def check(ok):
    if not ok:
        raise ArithmeticError("Local source comparison failed")


def eye(n):
    return sp.eye(n,format="csr")


def kron(*factors):
    a=sp.csr_matrix([[1.]])
    for b in factors:
        a=sp.kron(a,b,format="csr")
    return a


def entry(n,i,j):
    return sp.csr_matrix(([1.],([i],[j])),shape=(n,n))


def column(n,i):
    return sp.csr_matrix(([1.],([i],[0])),shape=(n,1))


def chain(M,A):
    # Lanczos basis with full reorthogonalization against roundoff.
    p=np.ones(M)/M
    c=p
    for _ in range(3):
        c=np.convolve(c,p)
    d=len(c)
    D=(np.arange(d)-d//2)*pi/2
    g=c/(2*c[d//2])
    gamma=np.linalg.norm(g)
    U=np.zeros((d,d))
    y=g.copy()
    for j in range(d):
        for _ in range(2):
            y-=U@(U.T@y)
        U[:,j]=y/np.linalg.norm(y)
        y=D*U[:,j]
    T=U.T@(D[:,None]*U)
    beta=np.diag(T,1)
    check(min(beta)>0 and max(beta)<=pi*(M-1))
    check(np.linalg.norm(T-np.diag(beta,1)-np.diag(beta,-1))<1e-10)
    check(np.linalg.norm(U.T@g-gamma*np.eye(d)[0])<1e-10)
    # Full chain including sectors with many excitations.
    base=A+1
    n=base**d
    hop=sum(kron(entry(base,0,a),entry(base,a,0)) for a in range(1,A+1))
    H=sum(b*kron(eye(base**i),hop+hop.T,eye(base**(d-2-i))) for i,b in enumerate(beta))
    vals=np.linalg.eigvalsh(H.toarray())
    expected=[]
    for r in range(d+1):
        for combo in combinations(D,r):
            expected.extend([sum(combo)]*A**r)
    check(np.max(abs(vals-np.sort(expected)))<1e-10)
    check(abs(vals[-1]-pi*(M-1)*(2*M-1)/2)<1e-10)
    rows=[a*base**(d-1-j) for a in range(1,A+1) for j in range(d)]
    embedding=sp.csr_matrix((np.ones(A*d),(rows,np.arange(A*d))),shape=(n,A*d))
    slot=embedding@kron(eye(A),U.T)
    head=[kron(entry(base,a,0),eye(n//base)) for a in range(1,A+1)]
    return H,slot,head,D,g


def compare(M,A,k):
    H,slot,head,D,g=chain(M,A)
    gamma=np.linalg.norm(g)
    n,len_slot=slot.shape
    spin=(k+1)*n**k
    string=sum(len_slot**r for r in range(k+1))
    # Port ordering is outermost, then depth and chains 1 to k.
    B=np.array([[.23,.70-.11j],[.70+.11j,-.23]])
    jumps=[np.array([[0,1.],[0.,0]]),np.array([[0.,0.],[.67j,0.]])][:A]
    S=sum(J.conj().T@J for J in jumps)
    check(np.linalg.norm(S@B-B@S)>0.1)
    baths=sum(kron(eye(n**i),H,eye(n**(k-i-1))) for i in range(k))
    local=kron(B,eye(spin))+kron(eye(2*(k+1)),baths)
    up=sp.csr_matrix(local.shape,dtype=complex)
    for i in range(k):
        for a,J in enumerate(jumps):
            up+=gamma*kron(J,entry(k+1,i+1,i),eye(n**i),head[a],eye(n**(k-1-i)))
    local+=up+up.getH()
    cap=kron(S/2,entry(k+1,k,k),eye(n**k))
    # The independent stack stores the NEWEST slot first.
    e=np.tile(D,A)
    energies=[np.zeros(1)]
    maps=[]
    vac=column(n,0)
    for r in range(k+1):
        if r:
            energies.append((e[:,None]+energies[-1]).ravel())
        blocks=[slot]*r+[vac]*(k-r)
        permutation=np.arange(len_slot**r).reshape([len_slot]*r).T.ravel()
        maps.append(kron(column(k+1,r),*blocks)[:,permutation])
    V=kron(eye(2),sp.hstack(maps,format="csr"))
    check(sp.linalg.norm(V.getH()@V-eye(2*string))<1e-10)
    stack=kron(B,eye(string))+kron(eye(2),sp.diags(np.concatenate(energies)))
    for a,J in enumerate(jumps):
        prof=kron(column(A,a),g[:,None])
        creation=sp.block_diag([kron(prof,eye(len_slot**r)) for r in range(k)],format="coo")
        creation=sp.csr_matrix((creation.data,(1+creation.row,creation.col)),shape=(string,string))
        Q=kron(J,creation)
        stack+=Q+Q.getH()
    top=kron(S/2,sp.diags(np.r_[np.zeros(string-len_slot**k),np.ones(len_slot**k)]))
    # Offset bands do not mix. Testing each block tests their coherent direct sum.
    for x in (-1.6,.8):
        K=local+x*cap
        L=stack+x*top
        check(sp.linalg.norm(K-K.getH())<1e-12)
        check(sp.linalg.norm(K@V-V@L)<2e-10)
        psi=np.kron(np.array([1.,1j])/sqrt(2),np.eye(string)[0])
        sol=expm_multiply(-.83j*K,V@psi)
        ans=expm_multiply(-.83j*L,psi)
        check(np.linalg.norm(sol-V@ans)<1e-10)
        check(np.linalg.norm(sol-V@(V.getH()@sol))<1e-10)
        check(np.linalg.norm(ans.reshape(2,string)[:,-len_slot**k:])>1e-5)
    print(f"{M:2d} {A:2d} {k:2d} {2*string:10d} {2*spin:10d} {2*k*(M-1):11d} {k*(M-1)*(2*M-1):10d}")


if __name__=="__main__":
    print("Private dimensions include two offsets. Free widths in units of pi.")
    print(" M  A  k     sector       full    sector W     full W")
    for triplet in ((2,1,1),(2,2,1),(2,1,2),(3,1,1)):
        compare(*triplet)
    print("All one-chain eigenvalues checked, including sectors with multiple excitations.")
    print("Eight offset blocks passed full intertwining and evolution tests.")
    print("Frobenius tolerance 2e-10 for intertwining, vector tolerance 1e-10 for evolution.")
    print("Synthetic model calculations only.")
