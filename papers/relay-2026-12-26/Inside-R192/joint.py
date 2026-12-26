"""Same wave record, two currents. Synthetic coherent preparations only."""
import numpy as np
from components import X,Z,pauli,unitary,check,adj,dot
rng = np.random.default_rng(520)
m = 1.
for k in [1,2]:
    if k==2:
        B = np.kron(Z,np.eye(2))
        A = np.array([np.kron(X,a) for a in pauli])
    else:
        B = np.diag([1.,-1.,-1.,-1.])
        A = np.zeros((3,4,4))
        A[:,0,1:] = A[:,1:,0] = np.eye(3)
    for trial in range(60):
        P = rng.normal(size=(8,3))
        E = np.sqrt(1+np.sum(P*P,axis=1))
        waves = []
        for p,e in zip(P,E):
            ev,U=np.linalg.eigh(B+dot(p,A))
            W=U[:,np.abs(ev-e)<1e-10]@unitary(k)
            check(adj(W)@A@W,(p/e)[:,None,None]*np.eye(k))
            for T in waves:
                assert np.linalg.svd(adj(T)@W,compute_uv=False)[-1]>1e-7
            waves.append(W)
        U=np.hstack(waves)
        assert np.linalg.matrix_rank(U)==4
        V=np.repeat(np.column_stack([E,P]),k,axis=0)
        G=adj(U)@U
        K=((V[:,None,:]+V[None,:,:])/2)*G[:,:,None]
        J=np.moveaxis(adj(U)@np.concatenate([np.eye(4)[None],A])@U,0,-1)
        delta=(V[:,None,:]-V[None,:,:])*np.array([1,-1,-1,-1])
        check(np.sum(K*delta,axis=2))
        check(np.sum(J*delta,axis=2))
        assert np.max(abs(K-J))>.1
        z=rng.normal(size=len(V))+1j*rng.normal(size=len(V))
        z/=np.linalg.norm(z)
        xi=rng.normal(size=4)
        slope=np.vdot(z,(K@xi)@z)
        def port(t):
            b=U@(z*np.exp((t/2)*(V@xi)))
            return np.vdot(b,b)
        h=1e-6
        assert abs((port(h)-port(-h))/(2*h)-slope)<1e-7
    print(f"Rank 4, {k} positive polarization(s). 60 coherent tables pass all three comparisons.")
print("The surplus-channel alternative survives. Moving-frame consistency is a separate test.")
