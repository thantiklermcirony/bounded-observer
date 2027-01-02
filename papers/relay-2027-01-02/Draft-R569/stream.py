"""Synthetic semicircular matrices, tracial echo, and decoding."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.special import j1
from scipy.optimize import brentq
if not __debug__: raise RuntimeError('enable assertions')
D=lambda x:x.conj().T
rng=np.random.default_rng(569071)
z=brentq(lambda x:j1(2*x),1.,2.)
assert abs(j1(2*z))<1.e-13
print(f'root {z:.9f}')
def letter(q):
    x=rng.standard_normal((q,q))+1j*rng.standard_normal((q,q))
    v,b=np.linalg.eigh((x+D(x))/(2*np.sqrt(q)))
    return (b*np.exp(1j*z*v))@D(b)
def echo(A,B):
    return .5*(1-np.vdot(B@A,A@B).real/len(A))
def words(A,B,U,n):
    q=len(U)
    x=np.eye(q)[None,:,:]
    for _ in range(n):
        x=np.concatenate([(U@A)@x,(U@B)@x])
    return x.reshape(2**n,q*q).T/np.sqrt(q)
def decode(V,explicit=False):
    m=V.shape[1]
    G=D(V)@V
    lam,R=np.linalg.eigh(G)
    assert min(lam)>-1.e-9 and abs(sum(lam)-m)<1.e-8
    lam=lam.clip(0,m)
    j=round(np.pi*np.sqrt(m)/4-.5)
    b=np.sqrt(lam)*np.sin((2*j+1)*np.arcsin(np.sqrt(lam/m)))
    good=(R*b)@D(R)
    loss=2-2*b.mean()
    p=np.mean(abs(good.diagonal())**2)
    assert 1-p<=loss+1.e-8
    if explicit:
        # Store the path label before its inverse word. Projection onto good is then
        # the direct sum of projections onto the corresponding code columns.
        state=np.broadcast_to(V[None,:,:],(m,*V.shape)).copy()/np.sqrt(m)
        def amplitudes(Y):
            return np.einsum('iy,yix->yx',V.conj(),Y)
        for _ in range(j):
            state-=2*V.T[:,:,None]*amplitudes(state)[:,None,:]
            state=2*state.mean(axis=0,keepdims=True)-state
        assert np.linalg.norm(amplitudes(state)-good)<2.e-9
        target=V.T[:,:,None]*np.eye(m)[:,None,:]
        assert abs(np.linalg.norm(target-state)**2/m-loss)<1.e-10
    return np.mean(abs(lam-1))/2,p,np.count_nonzero(lam>1.e-8)
print('q   n   M    minus      trace dist  success    rank')
for q in (4,8,16,32,64):
    A,B,J,K=[letter(q) for _ in range(4)]
    U=K@J
    x=echo(A,D(U)@B@U)
    assert abs(echo(np.kron(A,np.eye(2)),np.kron(np.eye(q),np.diag([1,-1]))))<1.e-11
    for n in ([3,6,8] if q<=8 else [4,6]):
        dist,p,rank=decode(words(A,B,U,n),q<=8 and n<=6)
        assert rank<=q*q and p<=q*q/(2**n)+1.e-9
        assert dist>=1-q*q/(2**n)-1.e-9
        print(f'{q:2d} {n:3d} {2**n:4d}  {x:.6f}   {dist:.6f}   {p:.6f}   {rank:3d}')
    diag=[np.diag(np.exp(1j*rng.normal(size=q))) for _ in range(3)]
    assert decode(words(*diag,4))[2]<=5
print('Exact commuting control rank at most 5 at four ticks. Synthetic, uncoded histories.')
