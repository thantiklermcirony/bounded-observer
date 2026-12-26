"""Precision.md. Synthetic matrix checks and exact finite-sample Bayes risks."""
from fractions import Fraction as F
from itertools import product
from math import comb, log, sqrt, ceil

import numpy as np

rng = np.random.default_rng(20416)
eye = np.eye
diag = np.diag
adj = lambda a: a.conj().T
op = lambda a: max(abs(np.linalg.eigvalsh(a)))
tr = lambda a: float(np.trace(a).real)


def unitary(d):
    x = rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d))
    return np.linalg.qr(x)[0]


def effect(d):
    v = unitary(d)
    return v @ diag(rng.random(d)) @ adj(v)


def states(d):
    ket = list(eye(d, dtype=complex))
    ket += [(ket[i]+s*ket[j])/sqrt(2)
            for s in (1.,1j) for i in range(d) for j in range(i+1,d)]
    return np.array([np.outer(v,v.conj()) for v in ket])


def square(x): return x@x


def jordan(x,y): return (x@y+y@x)/2


def regularized(t,eps,d):
    def out(x):
        return (t(x)+eps*tr(x)*eye(d))/(1+d*eps)
    return out


def positive(x):
    assert np.linalg.norm(x-adj(x)) < 1.e-10
    assert np.linalg.eigvalsh(x).min() >= -1.e-10


def matrix_checks(d):
    rho = states(d)
    v = unitary(d)
    delta = .00005
    sigma = []
    for a in rho:
        b = effect(d)
        sigma.append((1-delta)*v@a@adj(v)+delta*b/tr(b))
    # T comparison in a common Hermitian basis. Full body distance <= delta.
    design = np.array([[tr(a@b) for b in rho] for a in rho])
    target = np.array([[tr(a@b) for b in rho] for a in sigma])
    def comparison(matrix):
        def image(x):
            coeff = np.linalg.solve(design, np.array([tr(a@x) for a in rho]))
            return np.tensordot(matrix@coeff, rho, axes=1)
        return image
    s = comparison(np.linalg.solve(design,target))
    sinv = comparison(np.linalg.solve(target,design))
    kappa = 1 + 2*sqrt(2)*(d-1)  # elementary upper bound
    eps = kappa * delta
    eps2 = eps/(1-2*eps)
    f = regularized(s,eps,d)
    r = regularized(sinv,eps2,d)
    c = 1/((1+d*eps)*(1+d*eps2))
    defect = (1-c)/c
    assert op(f(eye(d))-eye(d)) < 1.e-12
    assert op(r(eye(d))-eye(d)) < 1.e-12
    for _ in range(120):
        w = unitary(d)[:,0]
        a,b = np.outer(w,w.conj()), effect(d)
        fa,fb = f(a),f(b)
        assert op(sinv(s(a))-a)<1.e-11
        assert op(s(a)-fa) <= d*eps+1.e-11
        for h in (f,r):
            positive(h(a))
            positive(eye(d)-h(a))
        for g,h in ((f,r),(r,f)):
            z = g(h(a))-c*a
            positive(z)
            assert op(z-tr(z)*eye(d)/d) < 1.e-11
        gap = f(square(a))-square(fa)
        positive(gap)
        assert op(gap)<=defect+1.e-11
        assert op(f(jordan(a,b))-jordan(fa,fb))<=defect+1.e-11
        assert op(f(a@b@a)-fa@fb@fa)<=8*defect+1.e-11
        for x,y in zip(rho,sigma):
            q,qp = tr(y@square(a)),tr(x@square(fa))
            t,tp = tr(y@a@b@a),tr(x@fa@fb@fa)
            assert abs(tr(y@a)-tr(x@s(a))) < 1.e-11
            assert abs(q-qp)<=d*eps+defect+1.e-11
            assert abs(t-tp)<=d*eps+8*defect+1.e-11
            if q>d*eps+defect:
                assert qp>0 and abs(t/q-tp/qp)<=(2*d*eps+9*defect)/q+1.e-10
    print(f'd={d}  D upper {defect:.7f}  conditional bound at q=.25 {(2*d*eps+9*defect)/.25:.6f}')


for dim in [2,3,4]:
    matrix_checks(dim)
print('360 pairs of effects, 3480 conditional rows including small-success checks.')


def radius(a):
    # min_{|v|=1} |a^T v|_infinity = 1 / max_{s in {-1,+1}^3} |a^-T s|_2
    w = max((np.linalg.solve(a.T,s) for s in product([-1.,1.],repeat=3)),
            key=np.linalg.norm)
    return 1/np.linalg.norm(w),w/np.linalg.norm(w)


for _ in range(180):
    a = rng.normal(size=(3,3))
    a = a/np.linalg.norm(a,axis=0)
    r,v = radius(a)
    proj = eye(3)-np.outer(v,v)
    b = proj@a
    assert np.linalg.matrix_rank(b,tol=1.e-11)==2
    assert abs(max(abs((a-b).T@v))-r)<1.e-10
    assert max(np.linalg.norm(a-b,axis=0)) <= r+1.e-10
    # Trace-norm witness: contrast extremal in lost direction.
    w = np.linalg.solve(a,v)
    w /= np.linalg.norm(w,ord=1)
    assert abs(np.linalg.norm(a@w)-np.linalg.norm(b@w)-r)<1.e-10
    err = .05*r
    h = rng.normal(size=(3,3))
    h /= np.linalg.norm(h,axis=0)
    target = (1-err/2)*a+(err/2)*h
    u,_,vt = np.linalg.svd(target@np.linalg.inv(a))
    assert np.linalg.norm(target@np.linalg.inv(a)-u@vt,2) <= err/r+1.e-10
print('180 qubit frames, sharp rank-loss witness and polar bounds.')
r,_ = radius(eye(3))
assert abs(r-1/sqrt(3)) < 1.e-13
print(f'Orthogonal frame collapse radius {r/2:.9f}')

def risk(b,n):
    """For p=1/b. Integer binomial weights with common denominator (2b)^n."""
    u,v = b**n,(b-1)**n
    overlap = 0
    for j in range(n+1):
        overlap += min(u,v)
        u = u*(n-j)//(j+1)
        v = v*(n-j)*(b+1)//((j+1)*(b-1))
    return F(overlap,2*(2*b)**n)


def tagged(b,n):
    return F(1,2)*F(2*b-1,2*b)**n


def certify(fun,b,guess):
    alpha = F(1,20)
    n = guess
    if fun(b,n)>alpha:
        while fun(b,n)>alpha: n+=1
    else:
        while fun(b,n-1)<=alpha: n-=1
    lo,hi = fun(b,n-1),fun(b,n)
    assert lo>alpha>=hi
    return n,lo,hi


def trial(b):
    # Approximate starting indices only. Both final comparisons are rational.
    for name,fun,guess in (('raw',risk,round(10.822*b*b)),
                        ('flag',tagged,ceil(log(.10)/log(1-1/(2*b))))):
        n,lo,hi = certify(fun,b,guess)
        print(f'p=1/{b}  {name:4}  N={n:5d}  risk(N-1)={float(lo):.9f}  risk(N)={float(hi):.9f}')


for b in (5,10,20):
    for n in range(10):
        p = F(1,b)
        direct = sum(comb(n,j)*min(F(1,2)**n, ((1+p)/2)**j*((1-p)/2)**(n-j))
                     for j in range(n+1))/2
        assert risk(b,n)==direct
    trial(b)
print('Bayes thresholds certified by exact integer and rational arithmetic.')

