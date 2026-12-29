"""A field on, a wait, a field off. Work and single-sector coercivity."""
import numpy as np
from scipy.linalg import expm
from dimensions import choose

def basis(n,k,edges):
    states = list(choose(2**n-1,k))
    num = [np.diag([(b>>i)&1 for b in states]) for i in range(n)]
    hops = []
    for i,j in edges:
        h = np.zeros((len(states),len(states)))
        for idx,b in enumerate(states):
            if b>>j&1 and not (b>>i&1):
                h[states.index(b^(1<<i)^(1<<j)),idx]=1
        hops.append(h)
    return np.eye(len(states)),num,[num[i]@num[j] for i,j in edges],hops

def check(label,parts,H,B,x,t,want_zero,alias=False):
    Id,N,D,A=parts
    beta=.5
    e,V=np.linalg.eigh(H)
    p=np.exp(-beta*(e-min(e)))
    p/=p.sum()
    rho=(V*p)@V.conj().T
    F=H-x*B
    U=expm(-1j*t*F)
    W=np.trace(H@(U@rho@U.conj().T-rho)).real
    def comm(M):
        return H@M-M@H
    def norm2(Y):
        return np.linalg.norm(Y)**2
    margin=beta*p.min()
    gain=margin*norm2(comm(U))/2
    lower=2*margin*(x*t/np.pi)**2*norm2(comm(B))
    assert W>=gain-1e-10
    assert (abs(W)<1.e-10)==want_zero
    diameter=np.ptp(np.linalg.eigvalsh(F))
    if alias:
        assert diameter*t>np.pi and lower>0.01
        print("Aliased long pulse, W below 1e-10 despite commutator norm",round(np.linalg.norm(comm(B)),5))
        return
    assert diameter*t<=np.pi and gain>=lower-1e-10
    words=np.stack([Id,*N,*D,*[h+h.T for h in A],*[1j*(h-h.T) for h in A]])
    M=comm(words).reshape(len(words),-1)
    _,s,_=np.linalg.svd(np.hstack([M.real,M.imag]),full_matrices=False)
    use=s>1.e-8
    sigma=min(s[use])
    # Project the chosen B coefficients by the minimum-norm preimage of its commutator.
    C=comm(B).ravel()
    distance=np.linalg.norm(np.linalg.lstsq(np.hstack([M.real,M.imag]).T,
                            np.hstack([C.real,C.imag]),rcond=1.e-9)[0])
    assert distance*sigma<=np.linalg.norm(C)+1e-9
    cap=np.pi/(sigma*abs(x)*t)*np.sqrt(max(0,W)/(2*margin))
    assert distance<=cap+1.e-7
    print(f"{label:16} {len(s)-sum(use):4} {sigma:8.4f} {max(W,0) if W>1e-10 else 0:12.5e} {lower:12.5e} {distance:9.4f} {cap if W>1e-10 else 0:9.4f}")

if __name__=="__main__":
    print("n=6 k=3 unless specified, beta=0.5. Nullity, singular value, W, work lower bound, distance, distance cap")
    edges=[(i,i+1) for i in range(5)]
    p=basis(6,3,edges)
    I,N,D,A=p
    H=sum(a+a.T for a in A)+.6*D[0]+.2*N[3]
    check('Common scale',p,H,.8*H+.2*sum(N),.8,.3,True)
    check('Alter one bond',p,H,.8*H+D[0],.8,.3,False)
    check('Long wait',p,H,H-N[0],1,2*np.pi,True,True)
    p=basis(6,3,edges+[(5,0)])
    I,N,D,A=p
    H=sum(a+a.T for a in A)
    B=1j*sum(a-a.T for a in A)
    check('Ring current',p,H,B,.8,.22,True)
    for b in [.01,.1,1]:
        check(f"Break ring {b}",p,H+b*D[0],B,.8,.22,False)
    for k in [2,3,4]:
        p=basis(6,k,[(i,j) for i in [0,1] for j in range(2,6)])
        I,N,D,A=p
        H=sum(a+a.T for a in A)
        B=sum(a+a.T for a in A[:4])
        check(f"Two hubs k={k}",p,H,B,.8,.22,k==3)
    print("All finite work bounds passed within 1e-10. Zero work entries denote |W|<1e-10.")
