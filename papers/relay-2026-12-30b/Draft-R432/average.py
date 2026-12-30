"""Check the two delay laws directly on eight-dimensional matrices."""
import numpy as np
from scipy.linalg import expm
from filter import kron, quad, comm, inner, norm, X, Y, Z, I, axes, strings

def run(H,K,settings,h):
    t,w=quad(h,96)
    w=w/h
    ell=h/np.sqrt(3)
    U=np.array([expm(-1j*z*H) for z in t])
    C=np.einsum('tiaib->tab',U.reshape(-1,4,2,4,2))/4
    B=(U-np.array([kron(np.eye(4),c) for c in C]))/(-1j*ell)
    terms=np.array([np.einsum('ij,tjaib->tab',P,B.reshape(-1,4,2,4,2))/4 for P in strings[1:]])
    c=t[:,None,None]*C/ell
    def real(m):
        D=m*np.sqrt(w[:,None,None]/2)
        return np.r_[D.real.ravel(),D.imag.ravel()]
    ref=np.r_[real(c),np.sqrt(max(0,1-real(c)@real(c)))]
    assert abs(ref@ref-1)<1e-12
    mat=np.array([np.r_[real(x),0] for x in terms])
    G=mat@mat.T
    freq=mat@ref
    active=strings[1:]
    support=np.array([1 if k%4==0 or k<4 else 2 for k in range(1,16)])
    k=np.array([inner(K,P) for P in active])
    true=np.linalg.norm(mat-k[:,None]*ref)
    residual=np.sum(support[:,None]*(mat-k[:,None]*ref)**2)
    assert true**2<=residual+1e-12
    assert abs(residual-support@(np.diag(G)-2*freq*k+k*k))<2e-12
    gram=[]
    slope=[]
    for A,D in [(A,A) for A in axes]+settings:
        a,d=kron(A,I),kron(D,I)
        f=np.einsum('ij,tkj,kl,tli->t',d,U.conj(),a,U,optimize=True).real/8
        base=inner(A,D)
        rev=np.einsum('ij,tkj,kl,tli->t',a,U.conj(),d,U,optimize=True).real/8
        second=w@(f+rev-2*base)/ell**2
        cross=np.array([[inner(comm(P,D),comm(Q,A)) for P in active] for Q in active])
        assert abs(second+(G*cross).sum())<2e-8
        correction=sum(z*m*inner(d,b.conj().T@(b@a-a@b)) for z,m,b in zip(t,w,B))
        first=(w*t)@(f-base)/ell**2+correction
        assert abs(first-sum(v*inner(D,comm(P,A)) for v,P in zip(freq,active)))<2e-10
        gram.append(second)
        slope.append(first)
    assert abs(-sum(gram[:6])/8-support@np.diag(G))<1e-8
    assert abs(2*slope[-2]+.25*slope[-1]+2*(support*k)@freq)<1e-10
    M=ell*true+h*h*norm(K@K)/(2*np.sqrt(5))
    def dist(z):
        W=kron(expm(1j*z*K),I)@expm(-1j*z*H)
        R=np.einsum('iaib->ab',W.reshape(4,2,4,2))/4
        return np.sqrt(max(0,2-np.linalg.svd(R,compute_uv=False).sum()))
    for T in np.linspace(-3*h,3*h,23):
        assert dist(T)<=np.sqrt(10)*np.ceil(abs(T)/h)*M+1e-7
    return true

K=kron(Z,Z)+.25*kron(X,I)
settings=[(kron(X,I),kron(Y,Z)),(kron(Y,I),kron(Z,I))]
for r in [0.,.02,.1]:
    H=kron(K,I)+19*kron(I,I,Y)+r*kron(X,Y,Z)
    for h in [.15,.04,.01]:
        b=run(H,K,settings,h)
        print(f"extra term {r:.2f}, window {h:.2f}, auxiliary norm error {b:.7f}")
print("9 models and windows. Gram, ramp correction, pooled coefficients and 207 distance bounds passed.")
print("Generated matrices only. The tested auxiliary error uses the matrices directly.")
