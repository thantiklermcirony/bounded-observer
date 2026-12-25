"""R165. Exact Pauli calculations and direct simulated comparisons."""
from itertools import product,combinations
import numpy as np
from math import pi
rng=np.random.default_rng(165)
def strings(n):return list(product(range(4),repeat=n))
def support(p):return frozenset(i for i,a in enumerate(p) if a)
def mul(p,q):
    a=1
    for x,y in zip(p,q):
        if x*y and x!=y:a*=1j if y==x%3+1 else -1j
    return a,tuple(x^y for x,y in zip(p,q))
def comm(p,q):
    a,r=mul(p,q)
    return a-a.conjugate(),r
def site(n,j,a):return tuple(a if i==j else 0 for i in range(n))
def deriv(K,a):
    out={}
    for p,k in K.items():
        t,b=comm(p,a)
        if t:
            assert b not in out
            out[b]=1j*t*k
    return out
def edge(K,p,route):
    n=len(p)
    T=support(p)
    j=min(T)
    a=site(n,j,p[j]%3+1)
    t,b=comm(p,a)
    q=[x%3+1 if x else 1 for x in b]
    if len(T)%2==0:
        j=route[0]
        q[j]=b[j]
    elif route:
        j,k=route
        q[j]=0
        q[k]=b[k]
    q=tuple(q)
    u,r=comm(b,q)
    factor=1j*t*u
    assert abs(factor)==4
    val=0
    for letter,k in deriv(K,a).items():
        phase,dest=comm(letter,q)
        if dest==r:val+=phase*k
    assert val==factor*K.get(p,0)
    full=frozenset(range(n))
    expected=(full,full)
    if len(route)==1:expected=(full,full-set(route))
    if len(route)==2:expected=(full-{route[0]},full-{route[1]})
    assert (support(q),support(r))==expected
    return q,r,val,factor
def coeff(K,p,j):return edge(K,p,[j])[2]/edge(K,p,[j])[3]
def test_entries():
    count=0
    for n in range(1,5):
        keys=strings(n)[1:]
        K={p:i%17-8 for i,p in enumerate(keys)}
        for p in keys:
            T=support(p)
            routes=([[]]+list(combinations(T,2))) if len(T)%2 else [[j] for j in T]
            for r in routes:edge(K,p,r);count+=1
    print(count,'Pauli entries using all target strings through four sites.')
def test_masks():
    # All graphs on 5 sites. Integer strengths include both zero and cancellation.
    n=5
    keys=[tuple(1 if i in t else 0 for i in range(n)) for t in combinations(range(n),2)]
    tags={keys[0]:1,keys[-1]:1}
    total=0
    for k in product((-1,0,1),repeat=len(keys)):
        K=dict(zip(keys,k))
        B={p:x+tags.get(p,0) for p,x in K.items()}
        for q in keys:
            if q in tags:
                assert B[q]**2-K[q]**2-1==2*K[q]
            else:
                p=next(p for p in tags if support(p)&support(q))
                assert B[p]*B[q]-K[p]*K[q]==K[q]
        total+=1
    print(total,'five-site signed graphs. Two fixed disjoint pair tags.')
    n=4
    # A shared odd term transports sign between two disjoint even terms.
    P,Q,V=(1,2,0,0),(0,0,3,1),(1,0,2,3)
    K={P:-3,Q:4,V:2}
    v=edge(K,V,(0,2))
    assert coeff(K,P,0)*v[2]/v[3]*coeff(K,Q,2)==-24
    print('Three-edge closed product transports sign through a triple.')
I,X,Y,Z=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],np.diag([1,-1])],dtype=complex)
def mat(p):
    x=np.array([[1]],dtype=complex)
    for a in p:x=np.kron(x,(I,X,Y,Z)[a])
    return x
def evol(H,t):
    e,v=np.linalg.eigh(H)
    return (v*np.exp(-1j*t*e))@v.conj().T
def trial(K,seq):
    n=len(next(iter(K)))
    H=sum(k*mat(p) for p,k in K.items())
    F=sum(mat(site(n,j,1)) for j in range(n))
    R=sum((j+1)*mat(site(n,j,3)) for j in range(n))
    U=np.eye(2**n)
    for a,t in seq:U=evol(H+(0,F,R)[a],t)@U
    return abs(np.trace(evol(H,-sum(t for a,t in seq))@U)/(2**n))**2
def test_paths():
    count=0
    for n in (2,3,4):
        for _ in range(10):
            K={p:rng.uniform(-1,1) for p in strings(n)[1:]}
            flip={p:(x if len(support(p))%2 else -x) for p,x in K.items()}
            seq=list(zip([1,0,2,1,2,0,1],rng.uniform(.01,1,7)))
            assert abs(trial(K,seq)-trial(flip,seq))<1e-11
            count+=1
    for _ in range(15):
        terms={(1,2,0,0):.8,(1,0,0,0):.37,(0,0,3,1):-.9,(0,0,0,3):.41}
        seq=list(zip([2,0,2,1,0,1,2],rng.uniform(.01,2,7)))
        p=trial(terms,seq)
        for a,b in product([1,-1],repeat=2):
            t=terms.copy()
            t[1,2,0,0]*=a
            t[0,0,3,1]*=b
            assert abs(p-trial(t,seq))<1e-11
            count+=1
    print(count,'direct comparisons under global and independent group reversals.')
    for sign in (1,-1):
        q=trial({(3,3):.75*(sign+1)},[(1,pi)])
        assert abs(q-(.04 if sign==1 else 1))<1e-11
    from fractions import Fraction as Fr
    def atmost1(r):return (1-r)**12+12*r*(1-r)**11
    false=1-atmost1(Fr(1,100))
    miss=atmost1(Fr(47,100))
    assert max(false,miss)<Fr(7,1000)
    print('Calibrated comparison: 1 and 1/25. Twelve trials, risks below 0.7 percent.')
def test_units():
    pauli=[I,X,Y,Z]
    inner=lambda x,y:np.trace(x.conj().T@y)/2
    L=[np.array([[inner(a,h@b-b@h) for b in pauli] for a in pauli]) for h in pauli[1:]]
    P=sum(h@h for h in L)/8
    assert np.array_equal(P,np.diag([0,1,1,1]))
    for j,k in product(range(3),repeat=2):
        E=P*int(j==k)-L[j]@L[k]/4
        v=np.zeros((4,4))
        v[k+1,j+1]=1
        assert np.array_equal(E,v)
    print('Nine local matrix units and the support projector agree.')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    test_entries()
    test_masks()
    test_units()
    test_paths()
    print('PASS. Constructed examples only.')
