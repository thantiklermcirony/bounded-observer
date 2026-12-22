"""Exact joining of two records with independent unknown phases, plus mixed-state traps."""
import numpy as np
from itertools import product
from math import pi
if not __debug__:raise RuntimeError('Enable assertions')
def state(p,t):
    return np.sqrt(p)*np.exp(1j*t*np.log(p))
def link(p):
    d=len(p)
    q=min(p)
    H=np.exp(2j*pi*np.outer(np.arange(d),np.arange(d))/d)
    # Successful bras on the central two systems.
    v=np.array([np.diag(row*np.sqrt(q/(d*p))).ravel() for row in H])
    effect=v.conj().T@v
    assert np.linalg.eigvalsh(effect)[-1]<1+1e-10
    assert abs(np.linalg.eigvalsh(effect)[-1]-1)<1e-10
    for s,t in [(.21,.45),(4.,-3.),(0.,0.),(300.,2.)]:
        x=np.kron(np.diag(state(p,s)).ravel(),np.diag(state(p,t)).ravel()).reshape(d,d*d,d)
        target=np.diag(state(p,t+s))
        total=0
        for h,row in zip(H,v):
            answer=np.diag(h.conj())@np.einsum('abc,b->ac',x,row)
            total+=np.linalg.norm(answer)**2
            assert np.linalg.norm(answer-np.sqrt(q/d)*target)<1e-10
        assert abs(total-q)<1e-11
    print('middle measurement d=%d   optimal success %.9f'%(d,q))
for p in [[3,2],[3,2,1],[9,7,5,2]]:
    link(np.array(p)/sum(p))
for p in [[1,1],[1,1,2],[4,2,1],[2,2,2,1]]:
    p=np.array(p)/sum(p)
    d=len(p)
    leaves=sorted(set(p))
    B=np.array([np.diag((p==t)/np.sqrt((p==t).sum())).ravel() for t in leaves])
    w=np.array([t*(p==t).sum() for t in leaves])
    q=min(w)
    # A matrix on all four registers, compressing each probability eigenspace first.
    K=sum(np.sqrt(q/u)*np.outer(f,np.kron(f,f)) for f,u in zip(B,w))
    assert abs(np.linalg.svd(K,compute_uv=False)[0]-1)<1e-10
    for s,t in [(2,5),(.12,-7.1),(0,0)]:
        X=np.kron(np.diag(state(p,s)).ravel(),np.diag(state(p,t)).ravel())
        assert np.linalg.norm(K@X-np.sqrt(q)*np.diag(state(p,s+t)).ravel())<1e-12
    print('grouped weights',','.join('%.6f'%f for f in w),'   global success %.6f'%q)
p=np.array([3.,2.])/5
omega=lambda t:np.diag(state(p,t)).ravel()
pure=lambda v:np.outer(v,v.conj())
ref=pure(omega(0))
mixed=np.diag(np.diag(ref))
noisy=.7*ref+.3*pure(omega(3))
prod=np.kron(np.diag(p),np.diag(p))
# Two copies in A1 A2 B1 B2 order.
def twice(s):
    return np.kron(s,s).reshape([2]*8).transpose(0,2,1,3,4,6,5,7).reshape(16,16)
U=np.eye(4)
U[1:3,1:3]=np.array([[1,1],[1,-1]])/np.sqrt(2)
W=np.kron(U,U)
for name,s,keep in [('reference',ref,True),('modular',pure(omega(3)),True),('product',prod,True),
                    ('dephased',mixed,False),('mixture',noisy,False)]:
    X=twice(s)
    r=np.linalg.norm(W@X@W.T-X)
    assert bool(r<1e-10)==keep
    print('two-copy rotation   %-10s   matrix change %.8f'%(name,r+0.))
# Dropping locality. Replacing the entire pair by the reference fixes the reference alone.
assert np.linalg.norm(ref-pure(omega(3)))>.1
print('All link and two-copy checks passed.')
