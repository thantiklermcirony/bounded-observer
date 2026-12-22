"""Recover slots and influence from globally scrambled, anonymized loop data."""
from itertools import product
from math import sqrt
import numpy as np
from tolerance import kron, I, X, Y, Z, hs
if not __debug__: raise RuntimeError('Enable assertions')
rng=np.random.default_rng(483210)
tol=3e-11
P=[I,X,Y,Z]
V=(X+Y+Z)/sqrt(3)

def adj(a,b): return a@b@a.conj().T
def unit(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q@(np.diag(np.diag(r)/abs(np.diag(r))))
def gram(A,B):
    d=A.shape[-1]
    return A.reshape(len(A),-1).conj()@B.reshape(len(B),-1).T/d
def defects(A,B):
    # Pairwise quarter squared normalized Hilbert-Schmidt commutators.
    z=A[:,None]@B[None,:]-B[None,:]@A[:,None]
    return (np.abs(z)**2).sum(axis=(-1,-2))/(4*A.shape[-1])
def components(A):
    seen=set()
    groups=[]
    for i in range(len(A)):
        if i in seen: continue
        stack=[i]
        block=set()
        while stack:
            j=stack.pop()
            if j in block: continue
            block.add(j)
            stack.extend(np.flatnonzero(A[j]))
        groups.append(sorted(block))
        seen.update(block)
    return groups
def loops(F,atoms,V,U):
    # No coordinate factorization, gate schedule, or site labels used.
    d=F.shape[-1]
    assert len(F)==d*d
    assert np.max(abs(gram(F,F)-np.eye(d*d)))<tol
    for A in (F,V[None],U[None]):
        assert np.max(abs(A@A.conj().transpose(0,2,1)-np.eye(d)))<tol
    phases=1-2*defects(F,F)
    assert np.max(abs(phases@phases.T-len(F)*np.eye(len(F))))<tol
    for j,A in enumerate(F):
        assert np.max(abs(adj(A,F)-phases[j,:,None,None]*F))<tol
    com=defects(F,F[atoms])>tol
    blocks=[[atoms[j] for j in b] for b in components(com[atoms])]
    S=np.stack([np.any(defects(F,F[b])>tol,axis=1) for b in blocks],axis=1)
    assert np.all(S[atoms].sum(axis=1)==1)
    q=defects(adj(V,F),F)
    want=S@S.T
    assert np.array_equal(q>tol,want)
    if len(blocks)>=2:assert abs(q[want].min()-16/81)<tol
    # Reject an inadequate kit. Pauli changes alone cannot meet this test.
    assert np.any(want & (defects(F,F)<tol))
    def edges(W):
        B=defects(adj(W,F),F)>tol
        return np.array([[np.any(B[np.ix_(a,b)]) for b in blocks] for a in blocks])
    a=edges(U)
    assert np.array_equal(a,edges(U.conj().T).T)
    return blocks,a

def recover():
    n=3
    labels=list(product(range(4),repeat=n))
    plain=np.stack([kron(*(P[j] for j in lab)) for lab in labels])
    raw=np.array([i for i,l in enumerate(labels) if sum(j!=0 for j in l)==1])
    line=np.diag([(-1)**(a*b+b*c) for a,b,c in product(range(2),repeat=n)])
    cycle=np.eye(8)[:,[4*c+2*a+b for a,b,c in product(range(2),repeat=n)]]
    truth=np.array([[0,1,0],[0,0,1],[1,0,0]],bool)
    data=[(line,np.array([[1,1,0],[1,1,1],[0,1,1]],bool)),(cycle,truth),
          (np.eye(8),np.eye(3,dtype=bool)),(unit(8),np.ones((3,3),bool))]
    for U,ans in data:
        for _ in range(3):
            B=unit(8)
            order=rng.permutation(len(plain))
            atoms=rng.permutation(np.argsort(order)[raw])
            blocks,a=loops(adj(B,plain[order]),atoms,adj(B,kron(V,V,V)),adj(B,U))
            known=[{next(j for j,v in enumerate(labels[order[i]]) if v) for i in block} for block in blocks]
            assert all(len(s)==1 for s in known)
            perm=[s.pop() for s in known]
            assert sorted(perm)==list(range(n))
            assert np.array_equal(a,ans[np.ix_(perm,perm)])
    print('12 blinded recoveries of three sites and all nine directed tests passed.')
    print('Four ticks tested: CZ line, cyclic shift, identity, dense random unitary.')
    print('All Pauli-word pairs passed the overlap test. Signs alone failed.')

def mixtures():
    # Two independent, uniformly random Pauli sign changes, one on each side.
    F=np.stack([kron(P[i],P[j]) for i,j in product(range(4),repeat=2)])
    R=kron(V,V)
    A=defects(adj(R,F),F)
    mask=A>tol
    for _ in range(32):
        U,W=unit(4),unit(4)
        c=abs(gram(F,U[None])[:,0])**2
        d=abs(gram(F,W[None])[:,0])**2
        first=F@U@F
        second=F@W@F
        actual=np.mean(defects(adj(R,first),second))
        assert abs(actual-c@A@d)<tol
        assert actual+tol>=16/81*(c@mask@d)
    print('32 arbitrary coherent pairs, 256 sign pairs each, matched the overlap formula.')
    # Orthogonal-matrix minimax check, product rotations with two sites.
    for _ in range(1000):
        mats=[np.linalg.qr(rng.normal(size=(3,3)))[0] for _ in range(2)]
        assert all(abs(v).min()<=1/3+tol for v in mats)
        factors=[2*abs(v).min()**2-1 for v in mats]
        assert (1-np.prod(factors))/2<=16/81+tol
    print('1000 pairs of orthogonal matrices met the 16/81 worst-pair upper bound.')

def rotators():
    # Enumerate all 4^m labels. A bit-vector rank test replaces the other
    # label enumeration. Label 1=X, 2=Z and 3=Y in this binary encoding.
    for m in range(1,8):
        for lab in product(range(4),repeat=m):
            base=sum(x<<(2*i) for i,x in enumerate(lab))
            pivots={}
            for i,v in enumerate(lab):
                for d in (1,2):
                    a=0 if v==0 else 1+(v-1+d)%3
                    row=base^((v^a)<<(2*i))
                    while row:
                        bit=row.bit_length()
                        if bit in pivots: row^=pivots[bit]
                        else:
                            pivots[bit]=row
                            break
            assert len(pivots)==2*sum(x!=0 for x in lab)
    print('Optimal 2m axis permutations passed all 21844 labels for 1 to 7 sites.')

if __name__=='__main__':
    recover()
    mixtures()
    rotators()
