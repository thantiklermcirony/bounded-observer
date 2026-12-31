"""Projector measurements, trace contractions and complete small parity tables."""
from itertools import product, permutations
import numpy as np
from reference import words, sign

def perm(d, p):
    n=len(p)
    labels=np.arange(d**n).reshape([d]*n).transpose(np.argsort(p))
    return np.eye(d**n)[labels.ravel()]

def readout():
    d=2
    I=np.eye(d**7)
    terms=[]
    for row in words:
        effect=I
        for s in row.split():
            a,b=(int(x)-1 for x in s)
            p=list(range(7))
            p[a],p[b]=p[b],p[a]
            S=perm(d,p)
            plus,minus=(I+S)/2,(I-S)/2
            effect=plus@effect@plus-minus@effect@minus
        e=np.trace(effect.reshape(64,d,64,d),axis1=1,axis2=3)/d
        avg=np.zeros_like(e)
        for p,q in product(permutations(range(3)),repeat=2):
            g=perm(d,p+tuple(x+3 for x in q))
            avg+=sign(p)*sign(q)*g@e@g.T
        terms.append(avg)
    R=perm(2,(1,2,0))
    exact=np.kron(R-R.T,R-R.T)
    assert np.array_equal(4*terms[0]+16*terms[1]+64*terms[2],36*exact)
    print('Seven qubits, signed projector effects agree exactly on all 4096 entries.')

def unitary(d,rng):
    return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]

def coeff(paths):
    a,b,c=paths
    x,y,z=a.conj().T@b,b.conj().T@c,c.conj().T@a
    return (x.trace()*y.trace()*z.trace()-(x@z@y).trace()).real

def triple(t):
    return np.kron(np.kron(*t[:2]),t[-1])

def close(d):
    rng=np.random.default_rng(4830+d)
    r=perm(d,(1,2,0))
    q=r-r.T
    l=d**3-d
    assert np.trace(q@q)==-2*l
    n=d**3
    for k in range(4):
        a,b,v=[[unitary(d,rng) for _ in range(3)] for _ in range(3)]
        if k==0:v=[v[0]]*3
        u=[x@y.conj().T for x,y in zip(a,b)]
        delta,resp=coeff(u),coeff(v)/l
        V=triple(v)
        p=triple(u)
        true=-8*l*l*resp*delta/d**12
        # The signed science input is (U tensor U*) P / D^6 after evolution.
        if d==2:
            sigma=np.kron(p,p.conj().T).reshape(n,n,n,n).transpose(0,1,3,2)
            ref=np.kron(q,V@q@V.conj().T).reshape(n,n,n,n)
            m=np.kron(q,q).reshape(n,n,n,n)
            raw=np.einsum('abcd,efgh,cgae,dhbf->',sigma,ref,m,m,optimize=True)/d**12
            assert abs(raw-true)<1e-11
        direct=np.trace(q@q)*np.trace(q@V@q@V.conj().T)*np.trace(q@p@q@p.conj().T)
        assert abs(direct/d**12-true)<1e-11
        if k==0:assert abs(resp-1)<1e-11
        L=q/(2j)
        H=(r+r.T)/2
        marker=L/np.trace(L@L)
        assert abs(np.trace(marker@L)-1)<1e-12
        for x,y in product([H,L],repeat=2):
            val=np.trace(y@V@x@V.conj().T)
            assert abs(val.imag)<1e-10
            if d==2 and x is not y: assert abs(val)<1e-10
    print('D',d,'four contractions and marker normalization passed.')

def parity():
    # Three stations, a one-end reference, parallel labels and a joint source.
    cols=[0,1,3,5,6,6,7]
    n=len(cols)
    def boundary(x):
        y=0
        for j,c in enumerate(cols):
            if (x>>j)&1:y^=c
        return y
    closed=[x for x in range(1<<n) if boundary(x)==0]
    def odd(x):return x.bit_count()&1
    flips={sum(odd(x&c)<<j for j,c in enumerate(cols)) for x in range(8)}
    assert len(flips)==8 and len(closed)==16
    checked=0
    for support in range(1<<n):
        available=[x for x in closed if x&support==x]
        allowed={x&support for x in flips}
        for diff in range(1<<n):
            if diff&support!=diff:continue
            assert all(odd(diff&x)==0 for x in available)==(diff in allowed)
            checked+=1
    assert checked==3**n
    print('All',checked,'support and sign choices agree with station changes.')
    print('Full support needs 7 squared magnitudes and 4 independent signs.')

if __name__=='__main__':
    readout()
    for d in range(2,6):close(d)
    parity()
