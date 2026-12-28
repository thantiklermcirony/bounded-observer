"""R341. Synthetic checks of speed, sharp transfer, coherent blanks and writing. Python/Numpy/Scipy."""
from math import pi, acos, cos, sin, sqrt, comb, ceil
import numpy as np
from scipy.linalg import expm
from scipy.fft import dst

rng=np.random.default_rng(341)
tol=2.e-11
X=np.array([[0,1],[1,0]],float)

def band_checks():
    ratios=[]
    for j in range(128):
        n=int(rng.integers(4,23))
        s=np.sort(rng.uniform(0.,10.,n))
        b=rng.uniform(1.,6.)
        A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        H=(A+A.conj().T)*(np.abs(s[:,None]-s)<=b)
        gap=np.abs(s[:,None]-s)[H!=0].max()
        if gap==0: continue
        D=np.ptp(np.linalg.eigvalsh(H))/2
        ratio=np.linalg.norm(H*(s[:,None]-s),2)/(gap*D)
        assert ratio<=1+tol
        ratios.append(ratio)
    assert abs(np.linalg.norm(np.diag([0.,1.])@X-X@np.diag([0.,1.]),2)-1)<tol
    print(f"Random real-score bands {len(ratios)}. Largest normalized commutator {max(ratios):.6f}. Exact two-level ratio 1.")

def ladder():
    for n in range(1,17):
        hops=np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))/n
        H=np.diag(hops,1)+np.diag(hops,-1)
        E,P=np.linalg.eigh(H)
        weights=P[0,:]**2
        assert max(abs(E-np.linspace(-1,1,n+1)))<tol
        expected=np.array([comb(n,j)/2**n for j in range(n+1)])
        assert max(abs(weights-expected))<tol
        T=pi*n/2
        assert abs(abs(expm(-1j*T*H)[-1,0])-1)<tol
        for j in range(n):
            assert abs(np.dot(weights*E**j,np.exp(-1j*T*E)))<tol
        for t in np.linspace(0,2*T,29):
            assert abs(abs(np.dot(weights,np.exp(-1j*t*E)))**2-cos(t/n)**(2*n))<tol
    print("16 exact ladders. Transfer, zero moments, equal spacing, binomial weights and survival law checked.")

def approx_ladder():
    # The polynomial vanishes at the internal grid points and has the sign of the sine.
    n=4
    poly=lambda s: np.prod([j-s for j in range(1,n)],axis=0)/(n**(n-1))
    H=np.diag(np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))/n,1)
    H=H+H.T+np.diag([0.,.01,-.014,.004,.011])
    E,V=np.linalg.eigh(H)
    T=n*pi/np.ptp(E)
    s=n*(E-E.min())/np.ptp(E)
    err=1-abs(expm(-1j*T*H)[-1,0])**2
    cert=np.dot(V[0,:]**2,np.sin(pi*s)*poly(s))
    assert 0<cert<=sqrt(err)+tol
    print(f"Disturbed four-step ladder. Spectral witness {cert:.8f} <= sqrt(missed transfer) {sqrt(err):.8f}.")

def two():
    # Same two independent blank qubits. Use the actual four-dimensional basis.
    u=3-2*sqrt(2)
    T=acos(u)
    a,d=cos(pi/8),sin(pi/8)
    p=(1-sqrt(1-2*u))/2
    blank=np.kron([sqrt(1-p),sqrt(p)],[sqrt(p),sqrt(1-p)])
    e=np.eye(4)
    mid=blank.copy()
    mid[[0,3]]=0
    mid/=np.linalg.norm(mid)
    B=np.stack([e[0],mid,e[3]],axis=1)
    K=np.array([[0,a,0],[-a,0,d],[0,-d,0]])
    H=1j*B@K@B.T
    swap=e[[3,1,2,0]]
    score=np.array([0,1,1,2])
    assert abs(blank**2@score-1)<tol
    for op,target in ((H,e[0]),(swap@H@swap,e[3])):
        assert np.max(np.abs(op-op.conj().T))<tol
        assert max(abs(np.linalg.eigvalsh(op)-[-1.,0,0,1]))<tol
        assert np.max(abs(score[:,None]-score)[abs(op)>tol])==1
        assert np.linalg.norm(expm(-1j*T*op)@blank-target)<tol
    for t in np.linspace(.001,pi/2,51):
        for j in range(8):
            xi=rng.uniform(-1.,1.,21)
            w=rng.uniform(.1,1.,len(xi))
            w/=sum(w)
            z=w@np.cos(t*xi)
            v=w@abs(np.exp(1j*t*xi)-z-1j*xi*sin(t))**2
            assert v<=(1-z)*(z-cos(t))+tol
    print(f"Two readers, common product blank. p={p:.9f}, optimum Delta T={T:.9f}. Both exactly written. 408 residual bounds.")

def full_clock():
    # Full controlled Hamiltonian, including all possible reader inputs.
    M,w=2,1
    T=M+2*w
    J=np.arange(-w-1,T+w+2)
    N=len(J)
    dim=2**(2*M)
    mask=np.arange(dim)
    E=np.eye(dim)
    C=np.array([int(j).bit_count() for j in mask])
    half=np.cos(pi/(N+1))
    for b in (0,1):
        H=np.zeros((N*dim,N*dim),complex)
        q=M
        for j,l in enumerate(J[:-1]):
            U=E
            if 0<=l-w<q:
                i=l-w+b*M
                U=E[mask^(1<<i)]
            H[(j+1)*dim:(j+2)*dim,j*dim:(j+1)*dim]=.5j*U
        H+=H.conj().T
        assert np.max(abs(np.linalg.eigvalsh(H)[[0,-1]]-np.array([-half,half])))<tol
        s=np.tile(C,N)
        assert max(abs(s[:,None]-s)[H!=0])==1
        init=np.kron(1.*(J==0),E[(1<<M)-1])
        final=(expm(-1j*T*H)@init).reshape(N,dim)
        v=packet(M,w,detail=True)
        target=0 if b==0 else dim-1
        assert np.max(abs(final[:,target]-v*(J>=w+M)))<tol
    print("Explicit controls for 4 readers. Both full branch matrices agree with the reduced transport calculation.")

def packet(M,w,detail=False):
    T=M+2*w
    j=np.arange(-w-1,T+w+2)
    N=len(j)
    v=np.maximum(0.,1.-(j/w)**2)**4
    norm=np.linalg.norm(v)
    v/=norm
    gauge=(1j)**(np.arange(N)%4)
    freq=np.cos(pi*np.arange(1,N+1)/(N+1))
    def sine(x):return dst(x,type=1,norm="ortho")
    final=gauge*sine(np.exp(-1j*T*freq)*sine(gauge.conj()*v))
    if detail:return final
    assert abs(np.linalg.norm(final)-1)<tol
    miss=np.linalg.norm(final[j<w+M])**2
    # Duhamel estimate for the sampled packet.
    poly=np.poly1d([1,0,-1])**4
    g=np.polyder(poly,3)
    z=np.polyint(g*g)
    derivative=z(1.)-z(-1.)
    bound=T*T*derivative/(24*norm**2*w**5)
    ideal=np.maximum(0.,1.-((j-T)/w)**2)**4/norm
    error=np.linalg.norm(ideal-final)**2
    assert miss<=error+tol and error<=bound+tol
    D=np.cos(pi/(N+1))
    assert 1-2*miss<=D*T/M+tol
    return D*T/M,miss,bound

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Require assertions.")
    band_checks()
    ladder()
    approx_ladder()
    two()
    full_clock()
    print("Packet writer. Large rows use the exact clock reduction, not a full bit matrix.")
    print("   m      w     2 Delta T/m      any error       bound")
    for M in (1024,4096,16384,65536):
        w=ceil(sqrt(M))
        ratio,miss,bound=packet(M,w)
        print(f"{2*M:6d}   {w:4d}    {ratio:11.7f}     {miss:.4e}    {bound:.4e}")
    print("All checks passed. Numerical tolerance 2e-11.")

