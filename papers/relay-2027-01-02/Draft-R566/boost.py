"""Independent finite-chain tests. Python 3, NumPy, SciPy. No external files."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from math import pi,sin,sqrt,exp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
if not __debug__:raise RuntimeError("Enable assertions")

def spin(n,i,j):
    # h_ij = SWAP/2 - I/4. Site zero is the least significant bit.
    d=2**n
    k=np.arange(d)
    different=((k>>i)^(k>>j))&1
    flipped=k^(different*((1<<i)+(1<<j)))
    return coo_matrix((np.r_[np.full(d,-.25),np.full(d,.5)],
                       (np.r_[k,flipped],np.r_[k,k])),shape=(d,d)).tocsr()

def chain(n,delta=0.):
    return sum((1+(-1)**i*delta)*spin(n,i,i+1) for i in range(n-1))

def modular(n,delta=0.):
    L=n//2
    return sum(4*(n/pi)*sin(pi*(L-i-1)/n)*(1+(-1)**i*delta)
               *spin(L,i,i+1).toarray() for i in range(L-1))

def amplitude(n,delta=0.,seed=98904):
    H=chain(n,delta)
    rng=np.random.default_rng(seed)
    e,u=eigsh(H,k=1,which="SA",v0=rng.normal(size=2**n),tol=1e-14)
    psi=u[:,0]
    assert np.linalg.norm(H@psi-e[0]*psi)<1e-11
    M=psi.reshape(2**(n//2),-1).T
    assert abs(np.linalg.norm(M)-1)<1e-12
    return M

def fidelity(M,K):
    # rho=M M^dagger. Singular values avoid squaring small eigenvalues.
    e,U=np.linalg.eigh(K)
    w=np.exp(e[0]-e)
    w/=w.sum()
    return np.linalg.svd((np.sqrt(w)[:,None]*U.T)@M,compute_uv=False).sum()**2

def static():
    print("N, squared fidelity against uniform chord")
    for n,ref in zip((6,8,10,12,14,16),(.99950,.99970,.99974,.99981,.99983,.99986)):
        f=fidelity(amplitude(n),modular(n))
        assert abs(f-ref)<5.1e-6
        print(f"{n:2}  {f:.9f}")
    print("delta, uniform chord, same chord with actual couplings, beta=4 fixed")
    for d in [-.9,0.,.9,1.]:
        m=amplitude(10,d)
        f0=fidelity(m,modular(10))
        f=fidelity(m,modular(10,d))
        print(f"{d:+.1f}  {f0:.9f}  {f:.9f}")
        if d==.9:assert f0<.82 and f>.999997
        if d==-.9:assert f0<.37 and f>.999
        if d==1.:
            exact=1.
            for r in (4,2):exact/=1+3*exp(-8*10/pi*sin(pi*r/10))
            assert abs(f-exact)<1e-12 and f>.999999

def flow(seed):
    M=amplitude(12,seed=seed)
    V,s,_=np.linalg.svd(M,full_matrices=False)
    assert s[-1]>1.e-9
    rho=M@M.T
    e,U=np.linalg.eigh(modular(12))
    e=e-e[0]
    E=-2*np.log(s/s[0])
    # Swap sites 2 and 3 of the left half, then test the same pair for spin zero.
    P=.25*np.eye(64)-spin(6,2,3).toarray()
    W=np.eye(64)-2*P
    assert np.linalg.norm(P@P-P)<1.e-14
    r=W@rho@W.T
    results=[]
    for t in [0,1,3,5,9]:
        def observe(X,u):
            A=(X*np.exp(-1j*u*t))@X.T
            val=np.trace(P@A@r@A.conj().T)
            assert abs(val.imag)<1e-11
            return val.real
        results.append((t,observe(V,E),observe(U,e)))
    assert results[-1][1]>.78 and results[-1][2]<.19
    # A subspace check that does not require the smallest Schmidt values.
    keep=s>1.e-7
    mass=1-np.trace(V[:,keep].T@r@V[:,keep])
    truncated=observe(V[:,keep],E[keep])
    assert mass<.0011 and truncated-mass-2*sqrt(mass)>.72
    return np.array(results),mass,truncated

def propagation():
    n=8
    H=chain(n).toarray()
    bonds=[spin(n,i,i+1).toarray() for i in range(5)]
    def comm(a,b):return a@b-b@a
    def norm(a):return np.linalg.norm(a)/sqrt(2**n)
    A=bonds[0]
    for r in range(1,5):
        assert abs(norm(comm(A,bonds[r]))-sqrt(3)/(4*2**(r/2)))<1e-12
        assert all(norm(comm(A,b))<1.e-14 for b in bonds[r+1:])
        A=comm(H,A)
    print("Leading nested-commutator norms through displacement four passed.")
    # Magnetization sectors lower cost of the complete Hilbert-space trace.
    blocks=[]
    for k in range(n+1):
        ids=[j for j in range(2**n) if j.bit_count()==k]
        sub=lambda M:M[np.ix_(ids,ids)]
        vals,R=np.linalg.eigh(sub(H))
        B=[R.T@sub(M)@R for M in bonds]
        blocks.append((vals,B))
    def curves(t):
        out=np.zeros(4)
        for vals,B in blocks:
            z=np.exp(1j*vals*t)
            A=z[:,None]*B[0]*np.conj(z)
            out+=np.array([np.linalg.norm(comm(A,b))**2 for b in B[1:]])
        return np.sqrt(out/(2**n))
    times=np.arange(141)/40
    table=np.array([curves(t) for t in times])
    print("threshold, first crossings at displacements 1-4, reciprocal fitted slope")
    for threshold in [.001,.01,.025,.05,.1,.15]:
        crossings=table>=threshold
        assert crossings.any(axis=0).all()
        arr=times[np.argmax(crossings,axis=0)]
        v=1/np.polyfit(np.arange(1,5),arr,1)[0]
        print(f"{threshold:.3f}  "+" ".join(f"{a:.3f}" for a in arr)+f"  {v:.5f}")
        if threshold==.05:
            assert np.allclose(arr,[0,.25,.85,1.525],atol=1e-9)
            assert abs(v-1.932)<.0006

if __name__=="__main__":
    static()
    x,mass,tau=flow(98904)
    y,_,_=flow(413)
    assert np.linalg.norm(x-y)<1.e-6
    print("Modular time, spin-zero probability under exact state generator and chord")
    for t,f,g in x:print(f"{t:.0f}  {f:.6f}  {g:.6f}")
    print(f"Omitted mass {mass:.7f}, retained contribution at time nine {tau:.6f}")
    propagation()
