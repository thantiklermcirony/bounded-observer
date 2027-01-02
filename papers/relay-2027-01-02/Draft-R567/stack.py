"""Independent direct vs transfer inverses for Scale §8. Python, NumPy, SciPy."""
import os
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[var]='1'
from math import sqrt, exp, log
import numpy as np
from scipy.linalg import expm, svdvals
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(567838)
dag=lambda x:x.conj().T
op=lambda x:svdvals(x,check_finite=False)[0]
def close(x,y,tol=3e-10):
    e=np.linalg.norm(x-y)/max(1.,np.linalg.norm(y))
    assert e<tol,e

# Simplex in an orthonormal basis of the zero-sum hyperplane, chiral blocks.
R=np.zeros((5,4))
for k in range(1,5):
    R[:k,k-1]=1
    R[k,k-1]=-k
    R[:,k-1]*=sqrt(5/(4*k*(k+1)))
s=np.array([np.eye(2),1j*np.array([[0,1],[1,0]]),
            np.array([[0,1],[-1,0]]),1j*np.diag([1,-1])])
G=np.einsum('ij,jab->iab',R,s)
close(R@R.T,(5*np.eye(5)-np.ones((5,5)))/4)
for i,g in enumerate(G):
    for j,k in enumerate(G):
        close(g@dag(k)+k@dag(g),2*(R[i]@R[j])*np.eye(2))

def blocks(U,b):
    Q=[np.kron(u,u.conj()) for u in U]
    p=np.kron(np.eye(2),sum(Q))
    d=(5+b)*np.eye(len(p))
    B=np.block([[d,-p],[-dag(p),d]])
    M=sum(np.kron(g,w) for g,w in zip(G,Q))
    N=sum(np.kron(g,dag(w)) for g,w in zip(G,Q))
    C=np.block([[0*d,M],[-N,0*d]])
    return B,C

def solve(B,C,b,L,strip):
    n=len(B)
    I=np.eye(n)
    close(B,dag(B))
    assert np.linalg.eigvalsh(B)[0]>=b-1e-11
    # Direct full inverse in (hand, layer, internal) coordinates.
    D=np.kron(np.eye(L),B)-np.kron(np.eye(L,k=-1),I)
    A=np.kron(np.eye(L),C)
    W=np.block([[D,A],[-dag(A),dag(D)]])
    inv=np.linalg.inv(W)
    close(W@inv,np.eye(len(W)))
    close(inv@W,np.eye(len(W)))

    B1=np.linalg.inv(B)
    T=np.block([[B1,-B1@C],[-dag(C)@B1,B+dag(C)@B1@C]])
    H=np.block([[B1,0*I],[-dag(C)@B1,-I]])
    close(T,dag(T))
    close(np.linalg.inv(T)[:n,:n],B+C@B1@dag(C))
    lam,V=np.linalg.eigh(T)
    assert lam[0]>0
    # Only use positive numerical powers on the contracting subspace.
    S=V[:,lam<=1]
    U=V[:,lam>1]
    ls=lam[lam<=1]
    lu=lam[lam>1]
    def base(j):return np.hstack([S*ls**j,U*lu**(j-L)])
    boundary=np.vstack([base(0)[:n],base(L)[n:]])
    Z=np.linalg.inv(boundary)
    homogeneous=[base(j)@Z for j in range(L+1)]
    close(homogeneous[0][:n],np.eye(2*n)[:n])
    close(homogeneous[L][n:],np.eye(2*n)[n:])
    for j in range(L):close(T@homogeneous[j],homogeneous[j+1])
    assert op(homogeneous[0][n:,n:])<=b**(-L)*(1+1e-8)
    assert op(homogeneous[L][:n,:n])<=b**(-L)*(1+1e-8)
    # The constant from the Jensen split, including the reversed transfer.
    c=sqrt(b)+sqrt(max(lam[-1],1/lam[0]))
    bound=max(2.,2*c/sqrt(b)/(exp(1.)*abs(log(b))))
    for mat in homogeneous:
        for half in (mat[:,:n],mat[:,n:]):
            assert op(half)<=bound*b**(-L)
    if L<=5:
        # Short heights permit direct positive powers as a separate control.
        Wp=np.linalg.matrix_power(T,L)
        Wm=np.linalg.matrix_power(np.linalg.inv(T),L)
        for arr,sol in ((Wp[n:,n:],homogeneous[0][n:,n:]),
                        (Wm[:n,:n],homogeneous[L][:n,:n])):
            assert np.linalg.eigvalsh((arr+dag(arr))/2)[0]>=b**L-2e-8
            close(arr@sol,I,2e-8)

    # Build the response to all source vectors at once.
    rhs=np.eye(2*n*L).reshape(2,L,n,-1)
    forcing=[H@np.vstack([rhs[0,j],rhs[1,j]]) for j in range(L)]
    sf=np.zeros((len(ls),2*n*L),complex)
    ub=np.zeros((len(lu),2*n*L),complex)
    impulse=[S@sf]
    for f in forcing:
        sf=ls[:,None]*sf+dag(S)@f
        impulse.append(S@sf)
    for j in reversed(range(L)):
        ub=(ub-dag(U)@forcing[j])/lu[:,None]
        impulse[j]+=U@ub
    correct=np.vstack([impulse[0][:n],impulse[-1][n:]])
    x=[g-m@correct for g,m in zip(impulse,homogeneous)]
    transfer=np.vstack([a[:n] for a in x[1:]]+[a[n:] for a in x[:-1]])
    close(transfer,inv)
    close(W@transfer,np.eye(len(W)))
    size=op(inv)
    assert size<=(1+2*bound)*op(H)*L*b**(-L)
    if strip is not None:
        proj=np.kron(np.eye(2*L),strip)
        close(proj@W,W@proj)
        assert size>=b**(-L)*(1-1e-9)
        other=op(proj@inv@proj)
        assert other<=size*(1+1e-9)
        return size*b**L/L,other*b**L/L
    return size*b**L/L,None

def rand(q):return rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
def run():
    for kind,q,levels in [('coincident',2,[1,3,5,10]),('diagonal',2,[1,4,8]),
                          ('near',2,[2,5,12]),('mixed',2,[1,3,7,11]),
                          ('mixed',3,[1,4,7])]:
        U=[]
        for j in range(4):
            z=rand(q)
            if kind=='coincident':u=np.eye(q)
            if kind=='diagonal':u=np.diag(np.exp(1j*z[0].real))
            if kind=='near':u=expm(0.005j*(z+dag(z)))
            if kind=='mixed':u=np.linalg.qr(z)[0]
            U.append(u)
        U.append(np.eye(q))
        k=max(op(a@d-d@a) for a in U for d in U)
        assert (k>1e-8)==(kind in ('mixed','near'))
        om=np.eye(q).ravel()/sqrt(q)
        strip=np.kron(np.eye(4),np.eye(q*q)-np.outer(om,om))
        for b in (.5,.75):
            B,C=blocks(U,b)
            pairs=[solve(B,C,b,l,strip) for l in levels]
            m,z=np.max(pairs,axis=0)
            print(f"{kind:10s} q={q} b={b:.2f} heights={levels} comm={k:.6f} full={m:.6f} traceless={z:.6f}")
    # Additional B,C need not come from doors. They need only satisfy B>=bI.
    for b in (.5,.75):
        m=0
        for _ in range(6):
            r=rand(5)
            B=b*np.eye(5)+r@dag(r)/8
            C=rand(5)/3
            for l in (1,4,10):
                m=max(m,solve(B,C,b,l,None)[0])
        print(f"abstract hands b={b:.2f} 18 full inverses, max scaled norm={m:.6f}")
    print("34 door stacks and 36 extra hand stacks passed the full transfer and inverse comparisons.")

if __name__=='__main__':
    print("Maximum norm of the inverse multiplied by b^L/L on each height list.")
    run()
