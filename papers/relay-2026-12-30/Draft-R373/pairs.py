"""Pair-only recovery from measured signs. Sector bases are hard-core strings."""
from itertools import combinations
import numpy as np
from scipy.linalg import expm, null_space
import math

def space(n,k):
    return [sum(1<<i for i in occ) for occ in combinations(range(n),k)]

def probes(n,k):
    """I, Z_i, and for each pair Z_i Z_j and phase swaps at 0 and pi/2."""
    states=space(n,k)
    eye=np.eye(len(states))
    Z=[np.diag([1-2*((x>>i)&1) for x in states]) for i in range(n)]
    ops=[eye]+Z
    for i,j in combinations(range(n),2):
        ops.append(Z[i]@Z[j])
        for phase in [1,1j]:
            S=eye.astype(complex)
            for a,x in enumerate(states):
                if ((x>>i)&1)==1 and ((x>>j)&1)==0:
                    b=states.index(x^(1<<i)^(1<<j))
                    S[a,a]=S[b,b]=0
                    S[a,b],S[b,a]=phase,phase.conjugate()
            ops.append(S)
    ops=np.array(ops)
    assert np.allclose(ops@ops,eye)
    return ops

def central(n):
    p=1+n+3*math.comb(n,2)
    R=np.zeros((3,p))
    R[0,0]=1
    R[1,1:n+1]=1
    R[2,n+1::3]=1
    return R

def normed(X):
    return X/np.linalg.norm(X)

def common_basis(n):
    """Remove I,Q,Q^2 coefficient directions."""
    return null_space(central(n)).T

def data(A,B,rho):
    """All sequential sign products for a list of early probes A and later B.
    Also sample a few joint probabilities directly as a formula cross-check.
    """
    rhoA=A@rho
    p,d,_=A.shape
    R=(rhoA.reshape(p,-1)@B.transpose(0,2,1).reshape(p,-1).T).real
    for i,j in [(1,4),(6,5),(p-2,p-1),(8,8)]:
        xy=total=0.
        for x in [-1,1]:
            P=(np.eye(d)+x*A[i])/2
            for y in [-1,1]:
                Q=(np.eye(d)+y*B[j])/2
                pr=np.trace(P@rho@P@Q).real
                assert pr>=-1.e-12
                total+=pr
                xy+=x*y*pr
        assert abs(total-1)<1.e-11 and abs(xy-R[i,j])<1.e-11
    return R

def experiment(n,k,F,rho,wait):
    # F is the array of apparatus coefficients in the probe basis.
    W=probes(n,k)
    A=np.kron(W,np.eye(F.shape[1]))
    G=sum(np.kron(w,f) for w,f in zip(W,F))
    assert np.allclose(G,G.conj().T)
    assert wait*np.ptp(np.linalg.eigvalsh(G))<np.pi
    U=expm(-1j*wait*G)
    B=U.conj().T@A@U
    R=data(A,B,rho)
    gram=data(A,A,rho)+data(B,B,rho)-R-R.T
    direct=np.einsum('iab,jba->ij',(A-B)@rho,A-B).real
    assert np.max(abs(gram-direct))<1.e-10
    return gram

def algebra(n,x):
    Z=common_basis(n)
    coeffs=[]
    for k in (1,2):
        A=probes(n,k)
        B=sum(c*a for c,a in zip(x,A))
        C=(B@A-A@B).reshape(len(A),-1)
        coeffs.extend([C.real,C.imag])
    return np.hstack(coeffs).T@Z.T

def solve(n,gram):
    Z=common_basis(n)
    vals,V=np.linalg.eigh(Z@gram@Z.T)
    assert min(vals)>-1.e-10
    return vals,V.T@Z

def true_h(n):
    H=np.zeros(len(probes(n,1)))
    for i in range(n):
        H[1+i]=.13*i
    for l,(i,j) in enumerate(combinations(range(n),2)):
        if j!=i+1:
            continue
        t=.7+.1*i
        s=.1*(i+1)
        H[n+1+3*l:n+4+3*l]=[-(t+s)/2+.05,t,s]
    return H

def analyse(n,F,seed,label,ref=None,blind=False):
    rng=np.random.default_rng(seed)
    def density(d):
        P=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        r=P@P.conj().T/d+np.eye(d)
        return r/r.trace()
    d=F.shape[1]
    M=[]
    for k in [1,2]:
        s=math.comb(n,k)
        rho=density(s*d) if not blind else np.kron(np.eye(s)/s,np.diag([1.,0.]))
        M.append(experiment(n,k,F,rho,.12))
    sizes=[sum(solve(n,m)[0]<1.e-9) for m in M]
    w,V=solve(n,sum(M))
    null=sum(w<1.e-9)
    text=f"{label:19} separate {sizes[0]:2} {sizes[1]:2}  joint {null:2}, gap {w[null]:.6f}"
    if null==1:
        sv=np.linalg.svd(algebra(n,V[0]),compute_uv=False)
        text+=f", commuting directions {sum(sv<1.e-7):2}"
        if ref is not None:
            Z=common_basis(n)
            x=normed(Z.T@Z@ref)
            assert abs(abs(x@V[0])-1)<1.e-11
    print(text)
    return null, V

def main():
    n=5
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    H=true_h(n)
    F=H[:,None,None]*(np.eye(2)+.4*X)
    F[0]+=Z
    F+=.07*central(n)[2,:,None,None]*Z
    p=len(H)
    print("n=5. Nullities omit the three inevitable central directions. Gaps are numerical.")
    q,V=analyse(n,F,13,"One clock",H)
    assert q==1
    assert np.linalg.matrix_rank(algebra(n,H))==p-4
    F[1]+=.55*Z
    q,_=analyse(n,F,8,"Add local field")
    assert q==0
    D=H[:,None,None]*np.eye(2)
    D[2]+=np.diag([0.,.8])
    q,_=analyse(n,D,7,"Dark branch",H,blind=True)
    assert q==1
    q,_=analyse(n,D,7,"Populate branch")
    assert q==0
    F=np.zeros((p,n-1,n-1))
    for l,(i,j) in enumerate(combinations(range(n),2)):
        if j==i+1:
            F[n+2+3*l,i,i]=1.
    ref=np.zeros(p)
    ref[n+2::3]=1
    q,V=analyse(n,F,33,"Permutation trap",ref)
    assert q==1 and np.linalg.matrix_rank(algebra(n,ref))<p-4
    print("All probe records and the two separate uniqueness tests passed.")

if __name__=="__main__":
    main()
