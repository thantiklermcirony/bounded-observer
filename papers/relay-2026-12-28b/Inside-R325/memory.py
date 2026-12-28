"""R325. One fixed unitary, an internally persistent register and a full-length phase test."""
from itertools import product
from math import sqrt,pi
from functools import reduce
import numpy as np
assert __debug__
rng=np.random.default_rng(325)
norm=np.linalg.norm
adj=lambda M:M.conj().T
tensor=lambda xs:reduce(np.kron,xs)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])

def inner_shift(P,D):
    # Project a generic matrix onto the intertwiners between the two lists.
    d=len(P[0])
    T=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    for j,A in enumerate(P):
        B=P[(j+1)%len(P)]
        M=T.copy()
        for _ in range(1,D):
            M=B@M@adj(A)
            T=T+M
        T=T/D
    assert norm(T)>1.e-7
    G=T*sqrt(d)/norm(T)
    assert norm(G@adj(G)-np.eye(d))<1.e-10
    for j,A in enumerate(P):
        assert norm(G@A@adj(G)-P[(j+1)%len(P)])<1.e-10
    return G

def binary(K):
    m=K//2
    Q=[tensor([Z]*j+[P]+[np.eye(2)]*(m-1-j)) for j in range(m) for P in [X,Y]]
    if K%2:Q.append(tensor([Z]*m))
    G=inner_shift(Q,2)
    P=[1j*A@Q[(j+1)%K] for j,A in enumerate(Q)]
    assert norm(reduce(np.matmul,P)-1j**K*np.eye(2**m))<1.e-11
    return P,G

def odd(D,K):
    m=K//2
    assert K==2*m+1
    q=np.exp(2j*pi/D)
    I=np.eye(D)
    X0=np.roll(I,1,axis=0)
    Z0=np.diag(q**np.arange(D))
    P=[]
    for j in range(m):
        P.append(tensor([I]*j+[Z0]+[I]*(m-1-j)))
        P.append(tensor([I]*j+[X0]+([X0.T]+[I]*(m-j-2) if j<m-1 else [])))
    P.append(np.exp(1j*pi*(D-1)/D)*adj(reduce(np.matmul,P)))
    for j,A in enumerate(P):
        assert norm(np.linalg.matrix_power(A,D)-np.eye(D**m))<1.e-10
        for k,B in enumerate(P):
            phase=q if k==(j+1)%K else q.conjugate() if j==(k+1)%K else 1.
            assert norm(A@B-phase*B@A)<1.e-10
    return P,inner_shift(P,D)

def words(D,K,P,G):
    d=len(G)
    E=np.eye(d)
    branches=np.array([np.linalg.matrix_power(P[0],j)@G for j in range(D)])
    # Index zero is the last call. No clock or adaptive gate inside the simulator.
    W=np.array(list(product(range(D),repeat=K)))
    V=np.array([reduce(np.matmul,branches[x]) for x in W])
    F=V.reshape(len(V),-1)/sqrt(d)
    return W,V,F@adj(F),branches

def exact(D,K,P,G,pauli=False):
    d=len(G);N=D**K
    W,V,Gram,C=words(D,K,P,G)
    # Gram contains the overlaps of all private paths. Inserting one complete
    # dephasing on an arbitrary call multiplies by the corresponding mask.
    assert np.max(abs(np.diag(Gram)-1))<2.e-11
    for j in range(K):
        mask=(W[:,None,j]==W[None,:,j])
        assert np.max(abs(Gram*mask-np.eye(N)))<2.e-11
    Diffs=(W[:,None,:]-W[None,:,:])%D
    mask=np.all(Diffs==Diffs[:,:,:1],axis=2)
    assert np.max(abs(abs(Gram)-mask.astype(float)))<2.e-11
    vals=np.linalg.eigvalsh(Gram)
    assert np.sum(vals>1.e-7)==N//D
    assert abs(abs(vals-1).sum()/(2*N)-(1-1/D))<2.e-11
    # Recycle a single coherent input D-level signal through all K calls.
    same=np.array([np.linalg.matrix_power(U,K) for U in C]).reshape(D,-1)/sqrt(d)
    repeated=same@adj(same)/D
    assert np.linalg.eigvalsh(repeated)[-1]>1-2.e-11
    for k in range(1,K):
        short=np.array([np.linalg.matrix_power(U,k) for U in C]).reshape(D,-1)/sqrt(d)
        assert norm(short@adj(short)-np.eye(D))<2.e-11
    if pauli:
        O=-tensor([X]+[Y]*(K-2)+[X])
        assert np.max(abs(Gram-(np.eye(N)+O)))<2.e-11
        for j in [0]+[2**(K-1-a) for a in range(K-1)]:
            assert abs(Gram[N-1-j,j]-O[N-1-j,j])<2.e-11
        if K%2==0:
            A=reduce(np.matmul,P[::2])
            assert abs(np.trace(A))<1.e-10
            assert max(norm(p@A-A@p) for p in P)<1.e-10
    print(f"{D:2d} {K:2d} {d:5d} {N//D:9d}    {1-1/D:.6f}   {('binary' if pauli else 'cyclic')}")
    return C

def robustness(C,K):
    N=2**K
    d=len(C[0])
    s=2**(K-1)
    H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    H=H+adj(H)
    ev,Q=np.linalg.eigh(H/norm(H,2))
    M=K//2
    W=np.array(list(product(range(2),repeat=K)))
    for size in [1.e-4,2.e-3,.01,.05]:
        B=C.copy()
        B[1]=(Q*np.exp(1j*ev*size))@adj(Q)@B[1]
        V=np.array([reduce(np.matmul,B[x]) for x in W])
        F=V.reshape(N,-1)/sqrt(d)
        Gram=F@adj(F)
        # For the frame test, set the earliest call x[K-1] to zero.
        rho=Gram[::2,::2]/s
        eps=abs(np.linalg.eigvalsh(rho)-1/s).sum()/2
        S=1j**K
        eta=0.
        for a in [-1]+list(range(K-1)):
            j=0 if a<0 else 2**(K-1-a)
            phase=S*(-1 if a>0 else 1)
            eta=max(eta,(1-(Gram[N-1-j,j]*phase.conjugate()).real)/2)
        # The central product agrees with column zero except specified ones.
        j=sum(2**(K-1-a) for a in range(0,K,2))
        A=V[j]@adj(V[0])
        tau=abs(np.trace(A))/d
        U=V[::2]@adj(V[0])
        mean=(norm(A@U-U@A)**2)/(d*s)
        bound=16*M*M*K*(K-1)*eta
        assert mean<=bound+1.e-9
        base=(N*(1-eps-mean/4))/(1+tau*tau)
        assert base<=d*d+1.e-8
        cert=(N*(1-eps-4*M*M*K*(K-1)*eta))/(1+tau*tau)
        assert cert<=base+1.e-8
    return 4

def pure_queue(D,K):
    W=np.array(list(product(range(D),repeat=K)))
    E=W[W.sum(axis=1)%D==0]
    # Pure coherent version and diagonal mixture have identical visible Gram.
    q=np.exp(2j*pi/D)
    V=q**((W@E.T)%D)/sqrt(len(E))
    R=V@adj(V)
    M=(W[:,None,:]-W[None,:,:])%D
    assert np.max(abs(R-np.all(M==M[:,:,:1],axis=2)))<1.e-11
    assert np.linalg.matrix_rank(R,tol=1.e-8)==D**(K-1)
    # The first K-1 labels are fully readable on the pure launch.
    assert norm(R[::D,::D]-np.eye(len(E)))<1.e-10


def tagged(K,p):
    N=2**K
    L=np.array(list(product(range(2),repeat=K)))
    O=-tensor([X]+[Y]*(K-2)+[X])
    I=np.eye(N)
    s=sqrt(1-p)
    t=sqrt(p)
    c=2*s*t
    for independent in (True,False):
        tags=tensor([np.array([[s,t],[t,s]])]*K) if independent else s*I+t*I[::-1]
        probs=abs(tags)**2
        err=np.einsum('ij,ijk->ik',probs,L[:,None,:]!=L[None,:,:])
        assert np.max(abs(err-p))<1.e-11
        H=tags@tags.T
        out=(I+O)*H/N
        gap=np.abs(np.linalg.eigvalsh(out-I/N)).sum()/2
        target=c**K if independent else c
        assert abs(gap-target/2)<1.e-12
        assert abs(np.trace(out@O)-target)<1.e-12
        assert np.max(abs(np.diag(H[:,::-1])-target))<1.e-12
    # Random coherent tags with a potentially correlated pattern of errors.
    for _ in range(10):
        A=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3))
        A/=norm(A,axis=1)[:,None]
        tags=np.hstack([s*I,t*A])
        H=tags@adj(tags)
        assert np.max(abs(np.diag(H[:,::-1])))<=c+1.e-12
    if K==6 and p==.1:
        print(f"K=6, 90% tags. Equal-prior success independent {(.5+.25*c**K):.6f}, common {(.5+.25*c):.6f}")

if __name__=='__main__':
    print(" D  K   room rank(probe) gap       family")
    checks=0
    for K in range(2,9):
        C=exact(2,K,*binary(K),pauli=True)
        if K%2==0:checks+=robustness(C,K)
    for D,K in [(2,3),(3,3),(4,3),(5,3),(6,3),(3,5),(4,5)]:
        exact(D,K,*odd(D,K))
    for D,K in [(2,3),(2,4),(3,3),(4,3),(3,5)]:
        pure_queue(D,K)
    print("All path pairs, all choices of one dephased call and single-probe returns passed.")
    print("5 pure queues and",checks,"perturbed even binary devices passed.")
    for K in [4,6,8]:
        M=K//2
        eps=.01
        eta={4:5.e-4,6:5.e-5,8:5.e-6}[K]
        tau=.02
        lo=2**K*(1-eps-4*M*M*K*(K-1)*eta)/(1+tau*tau)
        assert (2**M-1)**2<lo<=(2**M)**2
        print(f"K={K}  eps={eps} eta={eta} tau={tau} implies d^2 >= {lo:.4f}, d >= {2**M}")

    for K in (2,3,4,6,8):
        for p in (0.,.025,.1,.25,.5):tagged(K,p)
    print("50 coherent tag arrays passed. Every copied bit has its specified accuracy.")
