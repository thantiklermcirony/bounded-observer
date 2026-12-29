"""R367. Exact Lie rank lower bounds via integer Hamiltonians. NumPy only."""
import itertools
import numpy as np
from functools import reduce
from math import isqrt
from random import Random
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
Y=1j*X@Z
def kron(a):return reduce(np.kron,a)
def dagger(a):return a.conj().T
p=1009
assert all(p%i for i in range(2,isqrt(p)+1))

def generators(n,edges,seed):
    # P(x,z)=i^(x.z) X^x Z^z. Root toggles project H onto four classes.
    d=4**n
    root=(1<<n)+1
    rng=Random(seed)
    g=np.zeros((4,d),dtype=np.int64)
    for j in range(1,d):
        support=tuple(k for k in range(n) if j&(root<<k))
        if len(support)==1 or support in edges:
            g[(j&1)+2*((j>>n)&1),j]=rng.randrange(1,98)
    return g

def adjoint(g,n):
    d=len(g)
    out=np.zeros((d,d),dtype=np.int64)
    a=np.arange(d)
    count=np.array([int(i).bit_count() for i in range(d)])
    y=count[(a>>n)&a]
    for b in np.flatnonzero(g):
        # P_b P_a has phase i^k relative to P_(a xor b).
        k=(y[b]+y-y[a^b]+2*count[(b>>n)&a])%4
        out[a,a^b]=g[b]*np.array([0,1,0,-1])[k]
    assert not out[:,0].any() and np.array_equal(out,-out.T)
    return out

def lower(g,n):
    # At every stage carry only traceless Pauli coefficients.
    # Each lifted commutator word is integral. Independence modulo p implies
    # independence over the rationals and over the reals.
    d=4**n-1
    ops=[adjoint(h,n)[1:,1:] for h in g]
    rows=np.empty((0,d),dtype=np.int64)
    piv=[]
    add=g[:,1:]%p
    while len(add):
        # Reduce modulo the old span, in which pivot columns form identity.
        if piv:add=(add-add[:,piv]@rows)%p
        new=[]
        start=0
        for col in range(d):
            choices=np.flatnonzero(add[start:,col])
            if not len(choices):continue
            j=start+choices[0]
            add[[j,start]]=add[[start,j]]
            add[start]=add[start]*pow(int(add[start,col]),-1,p)%p
            used=np.flatnonzero(add[:,col])
            used=used[used!=start]
            add[used]=(add[used]-add[used,col,None]*add[start])%p
            new.append(col)
            start+=1
            if start==len(add):break
        if not new:break
        extra=add[:start]
        rows=(rows-rows[:,new]@extra)%p
        rows=np.vstack([rows,extra])
        piv.extend(new)
        assert np.array_equal(rows[:,piv],np.eye(len(piv),dtype=np.int64))
        if len(piv)==d:break
        add=np.vstack([extra@a for a in ops])%p
    return len(piv)

def check():
    axes=[I,X,Z,Y]
    def pauli(j):return np.kron(axes[(j&1)+2*((j>>2)&1)],axes[((j>>1)&1)+2*((j>>3)&1)])
    for i in range(16):
        M=adjoint(np.eye(16,dtype=np.int64)[i],2)
        for j in range(16):
            assert np.array_equal((pauli(i)@pauli(j)-pauli(j)@pauli(i))/(2j),M[j,i^j]*pauli(i^j))
    networks=0
    for n in (2,3,4):
        edges=list(itertools.combinations(range(n),2))
        passed=0
        for keep in itertools.product([False,True],repeat=len(edges)):
            selected=[e for k,e in zip(keep,edges) if k]
            seen={0}
            for _ in range(n):
                for a,b in selected:
                    if a in seen or b in seen:seen.update([a,b])
            if len(seen)!=n:continue
            g=generators(n,selected,3675+passed)
            rank=lower(g,n)
            assert rank==4**n-1,(n,selected,rank)
            passed+=1
        networks+=passed
        print('%d qubits, %d connected labelled graphs, exact Lie rank %d'%(n,passed,4**n-1))
    assert networks==43
    g=np.zeros((4,16),dtype=np.int64)
    g[1,3]=g[2,12]=g[3,15]=1
    assert lower(g,2)==3
    assert all(not (g@adjoint(h,2)).any() for h in g)
    print('Commuting example: 3 of 15 infinitesimal directions.')
    # Redefine which physical system implements the visible algebra.
    w=np.kron((I+Z)/2,I)+np.kron((I-Z)/2,X)
    h=np.kron(X,X)+np.kron(Z,Z)
    assert np.array_equal(w@h@dagger(w),np.kron(X,I)+np.kron(I,Z))
    assert np.array_equal(w@np.kron(X,I)@dagger(w),np.kron(X,X))
    print('Unanchored root: one genuine bond and zero bonds are equivalent after encoding.')
    # The root stays anchored but the encoded interaction becomes three-body.
    def string(p):return kron([dict(X=X,Y=Y,Z=Z,I=I)[c] for c in p])
    c=np.kron(I,w)
    assert np.array_equal(c@string('XXI')@c,string('XXX'))
    assert all(np.array_equal(c@string(p+'II')@c,string(p+'II')) for p in 'XYZ')
    print('Allowing arbitrary many-body terms: a root bond can become a triple.')
    # Arbitrarily bad aliases with unbounded energy, even with irrational time ratio.
    p,q=1,0
    for _ in range(9):
        p,q=8*p+21*q,3*p+8*q
        assert p*p-7*q*q==1
    assert q%2==1 and 44*10**10<7*(2*p-1)
    print('Odd alias q =',q,'second wait operator error < 1e-10, quarter-wait Pauli switch.')
if __name__=='__main__':check()
