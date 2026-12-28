"""R348. Compress the faithful-device stopping time to the first rank equality.
Python 3.11 + NumPy, using the fixed R347 laboratory and observer under test.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Inside-R347'))
import predict as lab
import numpy as np
if not __debug__:raise RuntimeError("Assertions required.")
adj=lab.adj
check=lab.check
rng=np.random.default_rng(348911)

def factors(G):
    vals,U=np.linalg.eigh(G)
    assert min(vals)>-1.e-10
    keep=vals>1.e-11
    return np.sqrt(vals[keep,None])*adj(U[:,keep])

def train(s,ask):
    P=[()]
    v=np.ones((1,1),complex)
    start=np.eye(s,dtype=complex)[:,0]
    sizes=[1]
    while True:
        words=[p+(a,) for p in P for a in range(s*s)]
        G=ask(words,words)
        w=factors(G)
        r=w.shape[0]
        assert len(P)<=r
        sizes.append(r)
        inv=np.linalg.inv(v)
        L=np.block([[w[:,(s*i+j)::s**2]@inv for j in range(s)] for i in range(s)])
        check(adj(L)@L,np.eye(s*len(P)))
        if r==len(P):break
        jj=lab.choose(w,r)
        P=[words[j] for j in jj]
        v=w[:,jj]
        start=L@start
    # Coordinates in the SAME output basis, obtained by overlaps with appended words.
    prefixed=[(a,)+p for a in range(s*s) for p in P]
    Gcross=ask(words,prefixed)
    right=np.linalg.pinv(adj(w),rcond=1.e-11)@Gcross
    check(adj(w)@right,Gcross)
    R=[k@inv for k in np.hsplit(right,s*s)]
    T=[adj(L)@np.kron(np.eye(s),b) for b in R]
    check(adj(start)@start,1)
    return sizes,start,T

def encode(model,w):
    _,v,T=model
    for k in reversed(w):v=T[k]@v
    return v

def observer(s,model,ctrl):
    # Forward updates of forms, dual to prepending one history letter.
    _,v,T=model
    r=len(v)
    mats=np.array(T).reshape(s,s,r,r)
    state=np.zeros((2*s,2*s,r,r),complex)
    state[0,0]=np.eye(r)
    for R in ctrl:
        a=np.einsum('ij,jklp,mk->imlp',R.conj(),state,R,optimize=True)
        a=a.reshape(s,2,s,2,r,r)
        state=np.einsum('uxia,xpyqij,vyjb->upvqab',mats.conj(),a,mats,
                        optimize=True).reshape(2*s,2*s,r,r)
    return np.einsum('a,ijab,b->ji',v.conj(),state,v)

def test(name,s,U,C):
    actual=lab.lab(lab.blocks(s,U),C)
    queries=[]
    def ask(p,q):
        queries.append((len(p[0]),len(p),len(q)))
        return actual(p,q)
    model=train(s,ask)
    sizes,v,T=model
    m=len(sizes)-2
    assert max(z[0] for z in queries)==m+1
    assert len(queries)==m+2
    for k in (0,m,m+1,m+2,2*m+7,2*m+37):
        paths=[tuple(w) for w in rng.integers(0,s*s,size=(12,k))]
        a=np.column_stack([encode(model,w) for w in paths])
        check(adj(a)@a,actual(paths,paths))
    for k in (m+2,2*m+7,2*m+19,2*m+37):
        ctrl=[lab.unitary(2*s) for _ in range(k)]
        check(observer(s,model,ctrl),lab.observer_actual(s,U,C,ctrl))
    print('%-20s m=%d old=%d new=%d longest=%d ranks'%(name,m,2*m+1,m+1,2*m+37),sizes)

if __name__=='__main__':
    unitary,initial,conveyor,swap_classes=lab.unitary,lab.initial,lab.conveyor,lab.swap_classes
    fixtures=[
        ('Binary',2,unitary(4),initial([.6,.4])),
        ('Ternary',3,unitary(6),initial([.7,.3])),
        ('Hidden qutrit',2,unitary(6),initial([.45,.35,.2])),
        ('Two sectors',2,swap_classes(),initial([.4,.3,.2,.1])),
        ('Full dimension four',2,unitary(8),initial([.4,.3,.2,.1])),
        ('Five positions',2,conveyor(5),initial([5,4,3,2,1])),
        ('Nearly pure qubit',2,unitary(4),initial([.999999,.000001])),
        ('Nearly singular',2,conveyor(),np.diag(np.sqrt([.999998,.000001,.000001]))),
        ('Product',2,np.kron(unitary(2),unitary(2)),initial([.73,.27]))]
    for fixture in fixtures:test(*fixture)
    print("3888 held-out entries at three future lengths, plus 36 coherent observer states.")
    print("Lab seed 347311. History seed 348911. Absolute tolerance 1e-7.")
