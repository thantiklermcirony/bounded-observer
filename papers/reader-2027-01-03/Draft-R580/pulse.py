"""Hermitian wave walks. Compute finite order-of-operations certificates."""
from itertools import product
import numpy as np
from numpy.linalg import norm,eigh,eigvalsh
I=np.eye(2,dtype=complex)
X=np.array([[0.,1.],[1.,0.]],complex)
Y=np.array([[0.,-1j],[1j,0.]],complex)
Z=np.diag([1.,-1.])
def expi(t,P):
    return np.cos(t)[:,None,None]*I+1j*np.sin(t)[:,None,None]*P
def dag(A):return A.conj().swapaxes(-1,-2)
def walk(k):
    a=expi(k[:,0],X)@expi(k[:,1],Y)
    return a@expi(k[:,2],Z) if k.shape[1]==3 else a
def symbol(W,S):
    # Row-major vectorization of K -> W K S^* at each Fourier point.
    return np.einsum('kij,klm->kiljm',W,S.conj()).reshape(len(W),4,4)
def setup(N,n,M):
    grid=np.array(list(product(range(N),repeat=n)))
    k=grid*(2*np.pi/N)
    steps=np.array(list(product(range(-M,M+1),repeat=n)))
    E=np.exp(1j*(k@steps.T))/len(k)**.5
    assert norm(E.conj().T@E-np.eye(len(steps)))<1.e-11
    return grid,k,E
def loss(W,S,E,H):
    size=4*E.shape[1]
    T0=symbol(dag(W),dag(S))
    T=T0.copy()
    total=np.zeros((size,size),complex)
    for _ in range(H):
        B=np.einsum('ka,kij,kb->aibj',E.conj(),T,E,optimize=True).reshape(size,size)
        total+=np.eye(size)-dag(B)@B
        T=T@T0
    return total/H
def estimate(N,n,M,H,opposite):
    grid,k,E=setup(N,n,M)
    W=walk(k)
    S=dag(W) if opposite else walk(2*k)
    minimum=1; c=0; nullity=0
    # Scaled incident column norm at k=0.
    row=np.kron(np.ones((1,E.shape[1])),np.eye(4))
    for offset in grid:
        V=walk(k+offset*(2*np.pi/N))
        G=loss(V,S,E,H)
        assert norm(G-dag(G))<1.e-9
        lam,U=eigh(G)
        assert lam[0]>-1e-10 and lam[-1]<1+1e-10
        minimum=min(minimum,lam[0])
        live=lam>1.e-8
        assert np.all((lam[live]>1e-5))
        assert norm(row@U[:,~live])<1.e-7
        nullity+=int(sum(~live))
        c=max(c,norm((row@U[:,live])/np.sqrt(lam[live]),2)**2)
    mean=(H+1)/2
    print("opposite" if opposite else "speed 1 v 2","period",N,"axes",n,"port",M,"horizon",H,
          "kernel",nullity,"loss/s %.7f"%(max(0.,minimum)), "lower Delta/s %.7f"%(max(0.,2*minimum/mean)),
          "loss/s0 %.7f"%(1/c), "lower Delta/s0 %.7f"%(2/(mean*c)))
    if M==0 and not opposite:assert minimum>1-1.e-12 and abs(c-1)<1.e-12
    if opposite:assert nullity>0
    else:assert minimum>0
estimate(7,2,0,1,False)
estimate(7,2,1,3,False)
estimate(9,2,2,5,False)
estimate(5,3,1,4,True)

# Opposite handedness. Trace equality everywhere and a nonzero local
# successful subchannel, yet the node is absent from every branch.
grid,k,E=setup(5,3,1)
W=walk(k);S=dag(W)
t=W.trace(axis1=1,axis2=2)
assert np.max(abs(t-S.trace(axis1=1,axis2=2)))<1.e-13
A=np.array([[1.,0.],[0.,0.]],complex)
K=(W@A+A@S-t[:,None,None]*A)/2
assert norm(K[0])==0 and norm(K)>1 and np.max(np.linalg.svd(K,compute_uv=False))<=1+1e-12
assert norm(W@K-K@S)<1.e-12
v=K.reshape(len(k),4)
assert norm(v-E@(E.conj().T@v))<1e-12
assert norm(symbol(dag(W),dag(S))@v[:,:,None]-v[:,:,None])<1e-12
# Directly test all shifted trace matches including a possible tick phase.
matching=[]
for g in grid:
    t2=walk(k+2*np.pi*g/5).trace(axis1=1,axis2=2)
    for phase in [1,-1]:
        if np.max(abs(t-phase*t2))<1.e-10:matching.append((tuple(g),phase))
assert matching==[((0,0,0),1)]
print("Opposite senses: spectra identical, unique aligned shift, local event vanishes at zero")
# Finite-group example that passes unregistered but fails a matched origin.
q=np.array([2*np.pi/3,0])
grid,k,E=setup(9,2,1)
V=walk(k+q);W=walk(k)
assert norm(loss(V,V,E,3)@np.kron(np.eye(1,9,4).ravel(),I.ravel()))<1.e-11
assert norm(loss(W,V,E,3)@np.kron(np.eye(1,9,4).ravel(),I.ravel()))>0
print("Shifted matching and incompatible controls passed")
