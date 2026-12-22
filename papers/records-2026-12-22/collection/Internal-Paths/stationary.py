"""Energy-block readout. Dense independent check using eigenvalue clusters."""
import numpy as np
from scipy.linalg import expm
from equilibrium import adj,K,E,model,Xclose

def pinched(aw,bw,beta,load=None):
    H,S,_=model(aw,bw)
    P=np.zeros_like(H)
    P[-len(S):,-len(S):]=S
    if load is not None:
        G,R=load
        H=K(E(len(H)),G)+K(H,R)
        P=K(P,E(len(G)))
    d=len(H)
    w,U=np.linalg.eigh(H)
    centers=np.r_[0,1+np.flatnonzero(np.diff(w)>1.e-8),d]
    blocks=[U[:,a:b] for a,b in zip(centers,centers[1:])]
    rho=expm(-beta*H);rho/=np.trace(rho)
    Xclose(P@P@P,P)
    effects=[(P@P+P)/2,(P@P-P)/2,E(d)-P@P]
    iso=[]
    out=np.zeros_like(rho)
    raw=[]
    for A in effects:
        F=np.zeros_like(A)
        root=np.zeros_like(A)
        for V in blocks:
            W=adj(V)@A@V
            val,T=np.linalg.eigh(W)
            assert min(val)>-1.e-12
            F+=V@W@adj(V)
            root+=((V@T)*np.sqrt(val.clip(min=0)))@adj(V@T)
        Xclose(root@root,F)
        Xclose(F@H,H@F)
        Xclose(root@H,H@root)
        Xclose(np.trace(rho@F),np.trace(rho@A))
        raw.append(np.trace(rho@F).real)
        out+=root@rho@root
        iso.append(root)
    Xclose(out,rho)
    V=np.vstack(iso)
    Xclose(adj(V)@V,E(d))
    Xclose(K(E(3),H)@V,V@H)
    print(d,len(blocks),' '.join('%.8f'%p for p in raw),'mean %.8f'%(raw[0]-raw[1]))
if __name__=='__main__':
    d=E(2);p=np.diag([1.,0.]);a=np.diag([1,1j]);plus=np.ones((2,2))/2
    print('dimension distinct_energies plus minus no_sign signed')
    for env in [None,(np.array([[.15,.14],[.14,.25]]),np.diag([.2,1.2]))]:
        for x,y in [([d,d],[d,d]),([a,d],[d,d]),([-a,d],[d,d]),([a,p],[plus,a])]:
            pinched(x,y,12,env)
    print('PASS all three laws, energy conservation, isometry, unconditioned Gibbs return')
