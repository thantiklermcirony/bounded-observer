"""Fixed-seed exercises of the proofs, including arbitrary pointer correlations."""
import numpy as np
from scipy.linalg import expm,polar
from networks import H as adj
rng=np.random.default_rng(353)
def matrix(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def unit(n):return np.linalg.qr(matrix(n,n))[0]
def close(X,Y):assert np.max(abs(X-Y)) < 2.e-10
def norm(X):return np.linalg.norm(X,2)
def mass(X):return np.vdot(X,X).real
Z=np.diag([1,-1])
X=np.array([[0.,1],[1,0]])
H=(Z+X)/np.sqrt(2)
def stats(U):
    d=len(U)
    A=np.kron(Z,np.eye(d//2))
    P=[(np.eye(d)+a*A)/2 for a in (1,-1)]
    W=U@U
    D=U@A@U
    off=[P[1-i]@W@P[i] for i in range(2)]
    diag=[p@D@p for p in P]
    m=sum(mass(P[1-i]@U@b@U@P[i]) for b in P for i in range(2))/d
    u=sum(map(mass,off))/d
    v=sum(map(mass,diag))/d
    close(2*(m-u),1-u-v)
    return A,P,u,v,max(map(norm,off)),max(map(norm,diag))
def check(U,ideal=False):
    d=len(U)
    A,P,u,v,a,b=stats(U)
    n=d//2
    if ideal:close(a+b,0.)
    r=a+b
    assert r<1
    # Construct the tensor basis even for a perturbed tick.
    B=U.conj().T@A@U
    J=polar(B[:n,n:])[0]
    O=np.zeros_like(J)
    Y=np.block([[O,J],[J.conj().T,O]])
    h=r+1-np.sqrt(1-r*r)
    assert h+a<1 and norm(B-Y)<=h+2.e-12
    C=(A+Y)/np.sqrt(2)
    L=U@C
    T=(L+A@L@A+Y@L@Y+A@Y@L@Y@A)/4
    M=polar(T)[0]
    close(M@Y,Y@M)
    close(M@A,A@M)
    assert norm(U-M@C)<=2*(h+a)+1.e-11
    # The input is generally entangled with both pointer and a three-state reference.
    psi=matrix(d*2,3)
    psi/=np.sqrt(mass(psi))
    I=np.eye(2)
    GP,GM=(I+X)/2,(I-X)/2
    motion=np.kron(U,I)@(np.kron(P[0],I)+np.kron(P[1],X))@np.kron(U,I)
    close(motion,np.kron(U@U,GP)+np.kron(U@A@U,GM))
    total=bad=0.
    for i,p in enumerate(P):
        for j,q in enumerate(P):
            final=np.kron(q,I)@motion@np.kron(p,I)@psi
            total+=mass(final)
            bad+=mass(np.kron(np.eye(d),GM if i==j else GP)@final)
            if ideal:
                y=final.reshape(d,2,3)
                close(y[:,0,:],y[:,1,:]*(1 if i==j else -1))
                b0,b1=(q@U@s@U@p for s in P)
                close(b0,b1*(1 if i==j else -1))
                close(b0.conj().T@b0,p/4)
    close(total,1.)
    assert bad <= max(a,b)**2+2.e-12
for n in (1,2,3,4,8):
    for i in range(12):
        J=unit(n)
        O=np.zeros_like(J)
        Q=np.block([[unit(n),O],[O,J]])
        U=Q@np.kron(H,unit(n))@Q.conj().T
        check(U,True)
        M=matrix(2*n,2*n)
        M=M+M.conj().T
        for k in (.0001,.01,.055):
            check(expm(1j*k*M/norm(M))@U)
        stats(unit(2*n))
print("60 exact and 180 perturbed tensor fits, pointer checks and 60 arbitrary-unitary identities passed.")
for e in np.linspace(-.8,.8,81):
    U=expm(-1j*np.array(adj)*((np.pi/2+e)/np.sqrt(2)))
    _,_,u,v,a,b=stats(U)
    close(u,np.sin(2*e)**2/2)
    close(v,1-np.cos(e)**4)
    close(u,a*a)
    close(v,b*b)
    if abs(e)<1.e-12:check(U,True)
print("16-vertex generator, full time evolution, both errors matched at 81 phase offsets.")
for n in range(1,7):
    for b in range(n+1,10):
        d=n+b
        G=np.diag([1]*n+[-1]*b)
        M=matrix(n,b)
        L=np.block([[np.zeros((n,n)),M],[M.conj().T,np.zeros((b,b))]])
        U=expm(-1j*L)
        for _ in range(12):
            selector=rng.integers(0,2,d)
            A=np.diag(2*selector-1)
            T=G@U
            close(T,T.conj().T)
            close(np.trace(T),n-b)
            P=(np.eye(d)+A)/2
            Q=np.eye(d)-P
            W=U@U; D=U@A@U
            assert mass(Q@W@P)+mass(P@W@Q)+mass(P@D@P)+mass(Q@D@Q)>=b-n-1.e-10
print("Graded motion: obstruction checked for 396 partitions, including unequal ranks.")
