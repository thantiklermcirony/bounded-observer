"""A withheld time and a delayed rival. The records are synthetic."""
from two import np,records,system,truth,axes
from math import sqrt
assert __debug__

X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([-1.,1.])
F=Z
H=1.1*X-.2*Z
K=np.block([[F,np.eye(2)],[np.eye(2),H]])
V=np.kron(X,np.eye(2))
e,Q=np.linalg.eigh(K)
U=(Q*np.exp(-1j*e))@Q.conj().T
L,b,P=system(records(F,H,1.))
w=np.linalg.lstsq(L,b,rcond=None)[0]
s=np.linalg.svd(L,compute_uv=False)[-1]
errL=errB=1e-3
assert s>errL
radius=(np.linalg.norm(L@w-b)+errB+errL*np.linalg.norm(w))/(s-errL)
print("Synthetic data, no sampling noise added. Assumed norm allowances =",errL)
print(f"Train at 1 and 2, sigma {s:.5f}, certified radius {radius:.6f}")
for tag,end in (("control",None),("delayed",V)):
    J,h,_=system(records(F,H,1.,ns=(3,),last=end))
    res=np.linalg.norm(J@w-h)
    lim=errB+errL*np.linalg.norm(w)+(np.linalg.norm(J,2)+errL)*radius
    print(f"{tag}   tick 3 residual {res:.6f}   limit {lim:.6f}")
    assert (res<=lim)==(tag=="control")
def misses(U,W,D,stop):
    d=len(U)
    M=np.eye(d*D,dtype=complex)[:,:d]
    target=np.eye(d)
    out=[]
    for j in range(stop):
        M=W@M
        target=U@target
        A=target.conj().T@M.reshape(D,d,d)
        ej=np.trace(A,axis1=1,axis2=2)/d
        out.append(np.linalg.norm(A-ej[:,None,None]*np.eye(d))/sqrt(d))
    return np.array(out)
for D in range(2,16):
    W=np.kron(np.roll(np.eye(D),1,axis=0),U)
    W[:4,-4:]=V@U
    assert np.linalg.norm(W.conj().T@W-np.eye(4*D))<1e-12
    out=misses(U,W,D,D)
    assert out[:-1].max()<1e-11 and abs(out[-1]-1)<1e-11
    # Verify a time-independent generator using simultaneous commuting real and imaginary parts.
    _,basis=np.linalg.eigh(((1+.371j)*W+(1-.371j)*W.conj().T)/2)
    theta=np.angle(np.diag(basis.conj().T@W@basis))
    assert np.linalg.norm((basis*np.exp(1j*theta))@basis.conj().T-W)<1e-9
    assert max(abs(theta))<=np.pi
print("14 delayed counters. First failure at exactly the hidden dimension.")
rng=np.random.default_rng(3291)
for D in range(1,7):
    for i in range(24):
        A=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D))
        R=np.linalg.qr(A)[0]
        A=rng.normal(size=(4*D,4*D))+1j*rng.normal(size=(4*D,4*D))
        en,Q=np.linalg.eigh(A+A.conj().T)
        W=((Q*np.exp(-1j*en*10**(-i%6-6)))@Q.conj().T)@np.kron(R,U)
        out=misses(U,W,D,D+1)
        assert out[-1]<=((D/2+2)*2**D-1)*out[:-1].max()+1e-10
print("144 perturbed unitaries verified against the finite memory inequality.")
