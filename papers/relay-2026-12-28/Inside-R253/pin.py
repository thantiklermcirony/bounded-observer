"""Recover a finite-range commuting Hamiltonian from a single local pin."""
import numpy as np
from local import build

def comm(A,B):return A@B-B@A
def system(C,terms,D):
    def val(X):
        v=np.trace(C@X)
        assert abs(v.imag)<1e-8
        return v.real
    probes=[comm(D,T) for T in terms]
    M=np.array([[val(comm(T,Q)) for T in terms] for Q in probes])
    b=-np.array([val(comm(D,Q)) for Q in probes])
    assert abs(M-M.T).max()<1.e-8
    return (M+M.T)/2,b

def ring(L,lam,g):
    C,A,B,D=build(L,lam,g)
    # Only nine entries of the site list, or the whole ring when smaller.
    i=np.unique(np.arange(-4,5)%L)
    def sub(M):return M[np.ix_(i,i)]
    return system(sub(C),[sub(A),sub(B)],sub(D))

def spin(beta,a,b,g):
    I=np.eye(2); Z=np.diag([1.,-1.]); X=np.array([[0.,1.],[1.,0.]])
    # Open 5-spin Ising chain. Pin in the middle. Stationary Gibbs state.
    def at(j,R):
        t=np.ones((1,1))
        for k in range(5):t=np.kron(t,R if k==j else I)
        return t
    z=[at(j,Z) for j in range(5)]
    A=sum(z);B=sum(u@v for u,v in zip(z,z[1:]));D=at(2,X)
    H=a*A+b*B+g*D
    E,W=np.linalg.eigh(H)
    weights=np.exp(-beta*(E-E.min()))
    C=(W*(weights/weights.sum()))@W.T
    full=system(C,[A,B],D)
    # Three-site reduced state, with all outside spins traced out.
    reduced=np.einsum('aibajb->ij',C.reshape(2,8,2,2,8,2))
    z0=np.kron(np.kron(I,Z),I)
    s=np.kron(np.kron(Z,I),I)+np.kron(np.kron(I,I),Z)
    x0=np.kron(np.kron(I,X),I)
    M,rhs=system(reduced,[z0,z0@s],x0)
    assert max(abs(M-full[0]).max(),abs(rhs-full[1]).max())<1.e-12
    return M,rhs

def bounds(M,b,eps):
    # eps is an entry-wise absolute error for the measured 2x2 M and b.
    gap=np.linalg.eigvalsh(M)[0]
    if gap<=2*eps:return None
    estimate=np.linalg.solve(M,b)
    radius=eps*(np.sqrt(2)+2*np.linalg.norm(estimate))/(gap-2*eps)
    return estimate,radius

if __name__=='__main__':
    count=0
    rng=np.random.default_rng(253)
    good=bad=0
    for L in (6,8,10,12,16,24,32,48,64,96,128):
        for lam in (0.,.1,.25,.5,.75,.95,1.):
            for g in (.005,.02,.1,.32,.7,1.,2.,10.):
                M,b=ring(L,lam,g)
                x=np.array([1.,lam])/g
                answer=bounds(M,b,0)
                assert answer is not None
                assert np.linalg.norm(answer[0]-x)<1e-7*np.linalg.norm(x)
                count+=1
                for eps in (1.e-6,1.e-4,1.e-2):
                    noise=rng.uniform(-eps,eps,(2,2))
                    val=bounds(M+(noise+noise.T)/2,b+rng.uniform(-eps,eps,2),eps)
                    if val is None:bad+=1
                    else:
                        assert np.linalg.norm(val[0]-x)<=val[1]+1e-10
                        good+=1
                if L==64 and lam==.5:
                    print(f'64 sites, pin {g:.3f}, relative coefficients {answer[0][0]:.6g} {answer[0][1]:.6g}, minimum eigenvalue {np.linalg.eigvalsh(M)[0]:.6g}')
    print(count,'ring tests using at most nine sites.')
    print(good,'perturbations bounded,',bad,'unresolved.')
    count=0
    for beta in (.1,.4,.8,1.5):
        for a in (-.7,0.,.3,1.):
            for b in (-.6,0.,.8):
                for g in (.2,1.,2.):
                    M,rhs=spin(beta,a,b,g)
                    x,err=bounds(M,rhs,0)
                    assert np.linalg.norm(x-[a/g,b/g])<1.e-9
                    count+=1
    print(count,'five-spin thermal states. Three sites reproduce every full-chain equation.')
    M,rhs=spin(0.,1.,.5,.2)
    assert bounds(M,rhs,1e-10) is None
    print('Infinite temperature loses the signal as required.')
