"""Check intermediate readout on several degenerate and hidden-route models."""
from math import comb,pi
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(391)
tol=1.e-10

def check(n):
    # Two observed labels per layer. One accessible superposition per layer.
    N=2*(n+1)
    U=np.eye(N,dtype=complex)
    for i in range(0,N,2):
        U[i:i+2,i:i+2]=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    H=np.zeros((N,N))
    idx=np.arange(0,N,2)
    H[idx[:-1],idx[1:]]=np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))
    H+=H.T
    # Internal states orthogonal to the launch ladder have different dynamics.
    H[1::2,1::2]=np.diag(rng.uniform(-.2,.2,n+1))+.12*(np.eye(n+1,k=1)+np.eye(n+1,k=-1))
    H=U@H@U.conj().T
    H+=.42*np.eye(N)
    assert abs(np.ptp(np.linalg.eigvalsh(H))-2*n)<tol
    start,goal=U[:,0],U[:,-2]
    Q=np.kron(np.eye(n+1),np.ones((1,2)))
    edges=np.max(np.abs(H).reshape(n+1,2,n+1,2),axis=(1,3))>1e-12
    assert np.all(edges==(abs(np.subtract.outer(np.arange(n+1),np.arange(n+1)))<=1))
    T=pi/2
    assert abs(abs(np.vdot(goal,expm(-1j*H*T)@start))-1)<tol
    for u in [.03,.14,.25,.5,.72,.96,1]:
        t=u*T
        pre=expm(-1j*t*H)@start
        post=expm(-1j*(T-t)*H)
        p=np.sin(t)**2
        probs=np.array([comb(n,j)*p**j*(1-p)**(n-j) for j in range(n+1)])
        assert np.linalg.norm(Q@abs(pre)**2-probs)<tol
        branches=(pre[:,None]*Q.T)
        result=post@branches
        F=np.linalg.norm(result[-2:,:])**2
        assert abs(F-probs@probs)<tol
        flag=Q[:n//2+1].sum(axis=0)
        a=sum(probs[:n//2+1])
        actual=sum(np.linalg.norm((post@(pre*b))[-2:])**2 for b in [flag,1-flag])
        assert abs(actual-(a*a+(1-a)**2))<tol
        e=rng.normal(size=(n+1,4))+1j*rng.normal(size=(n+1,4))
        e/=np.linalg.norm(e,axis=1)[:,None]
        exact=np.linalg.norm((result@e)[-2:])**2
        cost=np.sum(np.outer(probs,probs)*np.linalg.norm(e[:,None]-e[None,:],axis=-1)**2)/2
        assert abs(1-exact-cost)<tol
        if u==.5:
            assert abs(F-comb(2*n,n)/4**n)<tol
            print(f"{n:2d}     {F:.8f}      {actual:.8f}      {exact:.8f}")

print("Steps  halfway layer   binary flag     random partial")
for n in [1,2,3,4,5,8,12,24,60]:check(n)
print("63 time checks. Exact layer probabilities, full target, binary flag and partial mark agree.")
print("Random partial flags are different fixed normalized vectors for each tested time and layer.")
