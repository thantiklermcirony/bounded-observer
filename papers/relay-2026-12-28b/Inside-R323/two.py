"""Two-time energy tomography from observed data."""
from math import pi,sqrt
import numpy as np
assert __debug__

def axes(d):
    I=np.eye(d)
    pairs=[(a,b,z) for a in range(d) for b in range(a) for z in (1,1j)]
    basis=np.array([np.diag(x) for x in I]+[
        (z*np.outer(I[a],I[b])+z.conjugate()*np.outer(I[b],I[a]))/sqrt(2) for a,b,z in pairs])
    states=np.array(list(I)+[(I[a]+z*I[b])/sqrt(2) for a,b,z in pairs])
    return basis,states

def records(F,H,t,samples=None,rng=None,ns=(1,2),last=None):
    d=len(F)
    K=np.block([[F,np.eye(d)],[np.eye(d),H]])
    en,V=np.linalg.eigh(K)
    B,S=axes(d)
    rho=S[:,:,None]*S.conj()[:,None,:]
    rows=[]
    for k in ns:
        Q=(V*np.exp(-1j*t*k*en))@V.conj().T[:,:d]
        if last is not None: Q=last@Q
        a,b=Q[:d],Q[d:]
        x=np.einsum('ji,nij->n',a.conj().T@b,rho).real*2
        Y0=a@rho@a.conj().T
        Y1=b@rho@b.conj().T
        if samples:
            # Independent projective settings on fresh copies.
            est=[]
            for Y in (Y0,Y1):
                P=np.einsum('si,nij,sj->ns',S.conj(),Y,S).real
                freq=rng.binomial(samples,P.clip(0,1))/samples
                G=np.einsum('si,kij,sj->sk',S.conj(),B,S).real
                est.append(np.einsum('nk,kij->nij',np.linalg.solve(G,freq.T).T,B))
            Y0,Y1=est
            x=2*rng.binomial(samples,((1+x)/2).clip(0,1))/samples-1
        rows.append((Y0-rho,Y1,x))
    return rows

def system(rows):
    d=rows[0][0].shape[1]
    D,_=axes(d)
    X=np.vstack([np.hstack([np.einsum('aij,bji->ab',Y,D).real
                            for Y in (A,B)]) for A,B,_ in rows])
    y=-np.concatenate([z for _,_,z in rows])
    g=np.tile(np.r_[np.ones(d),np.zeros(d*d-d)],2)
    P=np.linalg.svd(g[None,:],full_matrices=True)[2][1:].T
    assert np.linalg.norm(g@P)<1e-12
    return X@P,y,P

def recover(rows):
    A,y,P=system(rows)
    sd=np.linalg.svd(A,compute_uv=False)
    d=rows[0][0].shape[1]
    c=P@np.linalg.lstsq(A,y,rcond=1e-11)[0]
    FH=np.einsum('ij,jkl->ikl',c.reshape(2,-1),axes(d)[0])
    return FH,sd

def truth(F,H):
    return np.array([F,H])-np.trace(F+H).real/(2*len(F))*np.eye(len(F))

def test():
    rng=np.random.default_rng(4323)
    print("Two unknown blocks / one starting side / units of the common coupling")
    total=0
    for d in range(2,8):
        for case in range(12):
            F,H=np.einsum('ij,jkl->ikl',rng.normal(size=(2,d*d)),axes(d)[0])/sqrt(d)
            t=rng.uniform(.8,2.8)
            obs=records(F,H,t)
            A,y,P=system(obs[:1])
            assert A.shape==(d*d,2*d*d-1)
            pred,s=recover(obs)
            assert s[-1]>1e-10
            error=np.linalg.norm(pred-truth(F,H))
            assert error<1e-6
            total+=1
        print("   d =",d,"  12 reconstructions with norm error below 1e-6")
    print("Random tests passed",total)
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([-1.,1.])
    F=Z+0.7*np.eye(2)
    H=1.1*X-0.2*Z-0.9*np.eye(2)
    print("Short times. sigma = least singular value after removing total trace")
    print(" t       sigma         sigma/t^4   log2 ratio")
    s0=None
    for j in range(8):
        t=0.4/2**j
        A,y,P=system(records(F,H,t))
        s=np.linalg.svd(A,compute_uv=False)[-1]
        a=np.log2(s0/s) if s0 else 0.
        print(f"{t:8.6f} {s:.5e}    {s/t**4:.6f}   {a:.4f}")
        s0=s
    assert 3.98<a<4.02
    print("R322 active plane at gT=pi/2")
    for m in (2,3,4,6,8,12,20):
        n=2*m*m-1
        g=3/(4*n)
        F=np.diag([-1.,2.])/g
        HB=F+4*sqrt(n+1)*X
        A,y,P=system(records(F,F,pi/2))
        assert np.linalg.matrix_rank(A,tol=1e-8)==4
        obs=records(F,HB,pi/2)
        pred,s=recover(obs)
        assert s[-1]<5e-9
        # Same tick, a different fixed physical switch coupling.
        g=1.5
        F=np.diag([-1.,2.])/g
        HB=F+2*sqrt(n+1)/n*X
        rr,sv=recover(records(F,HB,pi*n))
        assert sv[-1]>1e-3
        assert np.linalg.norm(rr-truth(F,HB))<1e-9
        print(f" m={m:2}   weak sigma < 5e-9  resonant sigma {sv[-1]:.6f}")
    print("Failure controls")
    F,H=Z,2*Z
    A,y,P=system(records(F,H,1.))
    assert np.linalg.matrix_rank(A)==6
    print(" commuting pair loses an independent offset")
    # Noncommuting K with eigenvalues ±sqrt(1+a²±sqrt(2)*a) at F=aZ, H=aX.
    # Choose ratio two for the two positive energies.
    a=(5*sqrt(2)-sqrt(14))/6
    t=2*pi/sqrt(1+a*a-sqrt(2)*a)
    A,y,P=system(records(a*Z,a*X,t))
    assert np.linalg.norm(A)<1e-12 and np.linalg.norm(y)<1e-12
    print(" a noncommuting pair at a joint revival gives no energy equations")
    F,H=Z,1.1*X-.2*Z
    print("Synthetic independent projective shots per setting. 100 trials each")
    for t in (0.2,1.0,2.0):
        for shots in (1000,100000):
            err=[]
            for _ in range(100):
                pred,s=recover(records(F,H,t,samples=shots,rng=rng))
                err.append(np.linalg.norm(pred-truth(F,H))/np.linalg.norm(truth(F,H)))
            print(f" t={t:.1f}   shots {shots:6}   relative error median {np.median(err):.4f}   p90 {np.quantile(err,.9):.4f}")
    print("PASS")
if __name__=="__main__":
    test()
