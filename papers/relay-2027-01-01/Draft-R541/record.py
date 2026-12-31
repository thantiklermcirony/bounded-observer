"""Stationary count, fault and clock controls. Python 3.11 and NumPy."""
import numpy as np
from cycles import lists
from transport import ring
from math import comb, pi, gcd
from itertools import product
rng=np.random.default_rng(541007)

def flags(k):
    # Verify the pointer rule for every list, changing just two flags,
    # on every pattern of 13 hits. Registers are residues mod k+1.
    masks=np.asarray(lists(k),dtype=int)
    patterns=np.arange(8192)
    counts=np.array([i.bit_count() for i in patterns],dtype=int)
    total=0
    for a,b in zip(masks,np.roll(masks,-1)):
        j=counts[patterns & ~a]
        change=((patterns & (a & ~b))!=0).astype(int)-((patterns & (b & ~a))!=0)
        new=counts[patterns & ~b]
        assert np.all(j+change==new)
        total+=len(patterns)
    for j,u,b in product(range(k+1),range(k+1),range(k+1)):
        assert ((j+b+u-j)%(k+1)-u)%(k+1)==b
    print(k,'pointer transitions over all binary patterns',total)

def anchored(m):
    d=4
    labels=rng.integers(0,d,size=m)
    # Physical address = (list x, displayed count plus offset mod d).
    T=np.zeros((m*d,m*d))
    for x in range(m):
        for b in range(d):T[x*d+(b+labels[x])%d,x*d+b]=1
    H=ring(m,np.array([[1j]]))
    K=T@np.kron(H,np.eye(d))@T.T
    ee,U=np.linalg.eigh(H)
    blocks=np.zeros_like(K)
    for r in range(m):
        v=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        blocks+=np.kron(np.outer(U[:,r],U[:,r].conj()),v@v.conj().T)
    rho=T@blocks@T.T/np.trace(blocks)
    assert np.max(abs(rho@K-K@rho))<1.e-10
    by_offset=np.diag(T.T@rho@T).reshape(m,d).real
    assert np.max(abs(by_offset-by_offset.mean(axis=0)))<1.e-10
    assert abs(1-by_offset[:,0].sum()-m*by_offset[0,1:].sum())<1.e-10
    # The ordinary physical pointer projector changes, unlike the offset.
    D=np.diag(np.tile([1,0,0,0],m))
    assert np.linalg.norm(D@K-K@D)>1.e-6
    P=T@D@T.T
    assert np.linalg.norm(P@K-K@P)<1.e-10
    # Zero flux: a completely wrong counter can hide its error at the anchor.
    s=np.sin(2*pi*np.arange(m)/m)*np.sqrt(2/m)
    v=T@np.kron(s,[0,1,0,0])
    R=T@np.kron(ring(m,np.array([[1]])),np.eye(d))@T.T
    assert np.linalg.norm(R@v-2*np.cos(2*pi/m)*v)<1.e-10
    assert abs(np.linalg.norm(v)-1)<1.e-10 and np.linalg.norm(v[:d])==0 and np.linalg.norm(P@v)==0
    # A changing reference can agree perfectly in a stationary state.
    bell=np.eye(m).ravel()/np.sqrt(m)
    G=np.kron(H,np.eye(m))-np.kron(np.eye(m),H.T)
    assert np.linalg.norm(G@bell)<1.e-10
    assert np.allclose(abs(bell.reshape(m,m))**2,np.eye(m)/m)
    # Arbitrary positive inputs with nonzero energy coherences.
    gap=np.min(np.diff(ee))
    for i in range(6):
        v=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
        d0=v@v.conj().T
        d0/=np.trace(d0)
        tv=np.sum(abs(d0.diagonal()-1/m))/2
        assert tv<=np.sqrt(m)*np.linalg.norm(H@d0-d0@H)/(2*gap)+1.e-10
    # Finite averaging by convolution of two-time choices.
    vals=np.array([ee[i]-ee[j] for i in range(m) for j in range(i)])
    h=np.prod((1+np.exp(1j*pi*vals[:,None]/vals[None,:]))/2,axis=1)
    assert np.max(abs(h))<1.e-10

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    for k in [8,9]:flags(k)
    for m in [3,5,7,9,13]:anchored(m)
    print('5 stationary counter models: anchor identity, wrong offset and changing reference checked')
    print('30 commutator bounds and 5 exact-design numerical checks passed')
