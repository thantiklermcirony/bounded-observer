"""Integer certificates for the two finite ranks used in Rigidity.md.
Rows are generated from ordered Pauli pairs. No fitting, data or search.
"""
from itertools import product
import numpy as np
from calibrate import words,P
paul = list(P.keys())
def single(a,b):
    if a=='I': return 1,b
    if b=='I': return 1,a
    if a==b: return 1,'I'
    return (1j if a+b in ('XY','YZ','ZX') else -1j), next(i for i in 'XYZ' if i not in (a,b))
def mword(p,q):
    phase=1
    word=''
    for a,b in zip(p,q):
        z,c=single(a,b)
        phase*=z
        word+=c
    return phase,word
def raw(a,b):
    return b if a=='I' else a if b=='I' else 'I' if a==b else a+b
sg=list(dict.fromkeys(raw(a,b) for a,b in product(paul,repeat=2)))
def act(h,p):
    for u,d in h.items():
        c,q=mword(u,p)
        if c.imag:yield int(-c.imag*d),q
def grow(k,h):
    ws=words(k)
    # A product of two old words has a symmetric or antisymmetric sign.
    # Index 0 for identity, then two slots per nonidentity Pauli word.
    def index(p,q):
        f,r=mword(p[:-1],q[:-1])
        j=ws.index(r)
        return ((2*j-int(f.imag==0 and j!=0))*10+sg.index(raw(p[-1],q[-1]))),int(f.real+f.imag)
    field=(2*len(ws)-1)*10
    def row(p,q):
        y=np.zeros(field,dtype=np.int64)
        for d,v in act(h,p):
            j,w=index(v,q)
            y[j]+=w*d
        for d,v in act(h,q):
            j,w=index(p,v)
            y[j]+=w*d
        return y
    table=[]
    for a,b in product(ws,repeat=2):
        seen={}
        for u,v in product(paul,repeat=2):
            r=raw(u,v)
            y=row(a+u,b+v)
            if r in seen:table.append(y-seen[r])
            else: seen[r]=y
    return np.stack(table)

def pivot_columns(rows):
    # Integer arithmetic modulo the small prime 101. Nonzero minors here
    # are nonzero over Q. Every entry is first reduced to [0,100].
    R=np.array(rows,dtype=np.int64)%101
    cols=[]
    for j in range(R.shape[1]):
        k=len(cols)
        candidates=np.flatnonzero(R[k:,j])
        if not len(candidates):
            continue
        cols.append(j)
        m=k+candidates[0]
        R[[k,m]]=R[[m,k]]
        R[k]=R[k]*pow(int(R[k,j]),-1,101)%101
        v=R[k+1:,j].copy()
        R[k+1:]=(R[k+1:]-v[:,None]*R[k])%101
    return cols


def static_and_derivative(h):
    W=words(len(next(iter(h))))
    m=len(W)
    # L/2 by columns, then its derivation on ordered pairs.
    A=np.zeros((m,m),dtype=np.int64)
    for j,p in enumerate(W):
        for d,u in act(h,p):
            A[W.index(u),j]+=d
    assert np.array_equal(A,-A.T)
    D=np.kron(A,np.eye(m,dtype=np.int64))+np.kron(np.eye(m,dtype=np.int64),A)
    seen={}
    rows=[]
    for j,(p,q) in enumerate(product(W,repeat=2)):
        t=tuple(map(raw,p,q))
        if t in seen:
            a=np.zeros(m*m,dtype=np.int64)
            a[j]=1
            a[seen[t]]=-1
            rows.append(a)
        else:
            seen[t]=j
    return np.array(rows),D


def exact_residual(h):
    # For this control use exact rational elimination as a *two-sided* check
    # that the iterates stop. A small modular rank alone would not suffice.
    from fractions import Fraction
    R,D=static_and_derivative(h)
    basis={}
    def add(r):
        a={i:Fraction(int(x)) for i,x in enumerate(r) if x}
        while a:
            j=min(a)
            factor=a[j]
            if j not in basis:
                basis[j]={i:x/factor for i,x in a.items()}
                break
            for i,x in basis[j].items():
                a[i]=a.get(i,0)-factor*x
                if not a[i]: del a[i]
    sizes=[]
    for _ in range(3):
        for r in R: add(r)
        sizes.append(len(basis))
        R=R@D.T
    return sizes


def main():
    T,D=static_and_derivative({'X':1,'Y':2,'Z':3})
    seed=np.vstack([T,T@D.T,T@D.T@D.T])
    assert len(pivot_columns(seed))==9
    print('One qubit through second derivatives, certified rank 9 of 16.')
    h0={'XX':1,'YY':2,'ZZ':3,'XI':1,'IY':2,'ZI':3,'IX':2,'IZ':1}
    R,D=static_and_derivative(h0)
    assert R.shape==(156,256)
    full=np.vstack([R,R@D.T])
    rank=len(pivot_columns(full))
    print("Pair, static + first derivative",full.shape,"rank at least",rank,"upper bound",256-31)
    assert rank==225
    A=grow(1,{'XX':1,'YY':2,'ZZ':3})
    rank=len(pivot_columns(A))
    assert A.shape==(96,70) and rank==39
    print("One vertex extension, projected first derivative",A.shape,"rank at least",rank,"upper bound",70-31)
    ranks=exact_residual({'XX':1,'YY':1,'ZZ':1})
    assert ranks==[156,206,206]
    print("Isotropic special case. Exact rational ranks through order two",ranks)
    print("No rank increase at the last step, so further derivatives cannot increase the span.")


if __name__=='__main__':
    main()
