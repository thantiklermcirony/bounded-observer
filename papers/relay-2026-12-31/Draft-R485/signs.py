"""Finite model checks for the stationary sign criterion and error inequality."""
import numpy as np
from itertools import product
from math import sqrt
from fractions import Fraction
adj = lambda a:a.conj().T
sq = lambda a:float(np.vdot(a,a).real)
close = np.testing.assert_allclose


def blocks(a,d,h):
    return [z/sqrt(d) for z in a.reshape(d,h,d,h).transpose(0,2,1,3).reshape(-1,h,h)]


def embed(a,pos,n,d,h):
    dims = [d]*n+[h]
    rest = [j for j in range(n) if j!=pos]
    order = [pos,n]+rest
    idx = np.arange(d**n*h).reshape(dims).transpose(order).ravel().argsort()
    v = np.kron(a,np.eye(d**(n-1)))
    return v[idx,:][:,idx]


def experiment(a,b,d,h):
    # Each button is supplied as joint Kraus matrices, fresh noise on every call.
    n = 2 if b is None else 3
    dims = [d]*n+[h]
    N = d**n*h
    I = np.eye(N)
    S = I[np.arange(N).reshape(dims).swapaxes(0,n-1).ravel()]
    plus,minus=(I+S)/2,(I-S)/2
    first = [embed(u,0,n,d,h) for u in a]
    middle = [I] if b is None else [embed(u,1,n,d,h) for u in b]
    last = [embed(u,n-1,n,d,h) for u in a]
    change = comm = 0.
    for x,y,z in product(first,middle,last):
        t = z@y@x
        change += (sq(plus@t@minus)+sq(minus@t@plus))/N
        comm += sq(S@t-t@S)/(4*N)
    close(comm,change,atol=2e-12)
    return change


def stability(u,v,d,h):
    A,B = blocks(u,d,h),blocks(v,d,h)
    I = np.eye(h)
    x = [(adj(a)@c,c@adj(a)) for a in A for c in A]
    delta = sum(sq(q-I*np.trace(q)/h) for q,_ in x)/h
    R = np.array([[np.vdot(a,c)/h for c in A] for a in A])
    close(delta,1-sq(R),atol=1e-10)
    # Each of the random trials has scalar joint commutant. Test the gap.
    g = sum(np.kron(y,y.conj()) for y in A+B)/2
    eig = np.linalg.eigvalsh(np.eye(h*h)-(g+adj(g))/2)
    assert abs(eig[0])<1e-10 and eig[1]>1e-7
    p = []
    for group,op in [([I],None),(A,u),(B,v)]:
        raw = sum(sq(a@b@c-c@b@a) for a,b,c in product(A,group,A))/(4*h)
        alt = sum(sq(q@b-b@r) for q,r in x for b in group)/(4*h)
        p.append(experiment([u],None if op is None else [op],d,h))
        close([raw,alt],[p[-1]]*2,atol=1e-10)
    e = sum((sqrt(p[0])+sqrt(v))**2 for v in p[1:])/2
    assert delta <= 2*e/eig[1]+1e-9
    # Construct a product of unitary polar factors.
    m = u.reshape(d,h,d,h).transpose(0,2,1,3).reshape(d*d,h*h)
    l,s,r = np.linalg.svd(m,full_matrices=False)
    def polar(a):
        l,_,r = np.linalg.svd(a)
        return l@r
    z = np.kron(polar(l[:,0].reshape(d,d)),polar(r[0].reshape(h,h)))
    assert sq(z-u)/(d*h)<=4*delta+1e-9



def four_state():
    """Nonunital example. The stationary law of random letters is faithful."""
    from itertools import product
    letters = 'ABC'
    states = list(product(range(2), repeat=2))
    weight = {(x, flag): Fraction(2-flag, 6) for x, flag in states}

    def step(state, a):
        x, flag = state
        if a == 'A':
            return (x, 0), x
        if a == 'B':
            return (x, 1), 0
        return (x ^ flag, 0), 0

    for s in states:
        assert weight[s] > 0
        assert sum(weight[t]/3 for t in states for a in letters if step(t,a)[0]==s) == weight[s]

    def alarm(state, word):
        table = []
        for a in word:
            state, z = step(state, a)
            table.append(z)
        return Fraction(int(table[0] != table[-1]), 2)

    short = [a+a for a in letters] + [a+b+a for a in letters for b in letters]
    assert all(alarm(s, w)==0 for s in states for w in short)
    assert all(alarm(s, 'ABCA')==Fraction(1,2) for s in states)
    print('Faithful stationary average: 48 silent short tests, ABCA change 1/2 from each of four states.')


if __name__=="__main__":
    I = np.eye(2)
    X,Z = I[::-1],np.diag([1,-1])
    U = np.diag([1,1,1,-1])
    V = np.kron(I,X)
    W = np.eye(4)[[0,2,1,3]]
    samp = [experiment([U],b,2,2) for b in [None,[np.eye(4)],[V]]]
    samp.append(experiment([W],None,2,2))
    close(samp,[0,0,1/2,3/8],atol=1e-12)
    print('Adjacent a, idle middle, hidden flip, one-button swap:',*[str(Fraction(v).limit_denominator()) for v in samp])
    for r in [1,2,3,10,25]:
        # Repeated interrupted test: the hidden bit is flipped, both inputs have same alarm.
        assert abs((1-samp[2])**r-2**(-r))<1e-12
    dephase = [np.eye(4)/sqrt(2),np.kron(I,Z)/sqrt(2)]
    motions = [a@U for a in dephase]
    close(experiment(motions,dephase,2,2),0,atol=1e-12)
    close(experiment(motions,[V],2,2),.5,atol=1e-12)
    fresh = [np.kron(p,I)/2 for p in [I,X,Z,X@Z]]
    close(experiment(fresh,None,2,2),3/8,atol=1e-12)
    print('Joint unital noise: fixed labels pass, hidden flip 1/2, fresh Pauli alarm 3/8.')
    rng = np.random.default_rng(485)
    for d,h in [(2,2),(2,3),(3,2),(3,3)]:
        def unitary():
            t = rng.normal(size=(d*h,d*h))+1j*rng.normal(size=(d*h,d*h))
            return np.linalg.qr(t)[0]
        for _ in range(12):
            stability(unitary(),unitary(),d,h)
    print('48 complex pairs passed direct sign, commutator, purity, spectral and product-unitary bounds.')

    four_state()
