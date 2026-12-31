"""R525. Numerical tests of repeatability and the outgoing calibration bound."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from collections import Counter
from math import sqrt

import numpy as np


def dag(x):
    return x.conj().T


def tr(x):
    return float(np.trace(x).real)


def sq(x):
    return float(np.vdot(x, x).real)


def near(a, b):
    assert np.max(np.abs(np.asarray(a) - b)) < 3e-8, (a, b)


def up(k, e):
    x = min(max(0., e), k-1) / k
    return (sqrt(1-x)+sqrt((k-1)*x))**2


def low(k, e):
    x = min(max(0., e), 1.) / k
    return (sqrt(1-x)-sqrt((k-1)*x))**2


def iso(rng, rows, cols):
    a = rng.normal(size=(rows, cols)) + 1j*rng.normal(size=(rows, cols))
    return np.linalg.qr(a)[0]


def polar(x):
    left, _, right = np.linalg.svd(x, full_matrices=False)
    return left @ right


def round_sectors(L, A, B, e, census):
    """Construct the rounded sectors, including the small-E estimates."""
    k = len(A)
    n = len(A[0])
    eye = np.eye(n)
    D = sum(tr(a-a@a) for a in A)
    near(e, D + sum(sq(a-b) for a,b in zip(A,B))/2)
    V = np.vstack([f[0] for f in L])
    blocks = []
    for i,b in enumerate(B):
        vals, vecs = np.linalg.eigh(b)
        for j in range(n):
            blocks.append((vals[j], i, vecs[:,j]))
    blocks.sort(reverse=True, key=lambda v: v[0])
    basis = np.zeros_like(V, dtype=complex)
    for j, (_, i, v) in enumerate(blocks[:n]):
        basis[i*n:(i+1)*n,j] = v
    tail = sum(x[0] for x in blocks[n:])
    assert tail <= D+1e-8 and 2*tail*(1-tail) <= D+1e-8
    V0 = basis @ polar(dag(basis)@V)
    Q = [dag(w)@w for w in np.split(V0,k)]
    near(sum(Q), eye)
    for q in Q:
        near(q@q, q)
    J = sum(tr(a@(eye-q)) for a,q in zip(A,Q))
    K = sum(tr(b@(eye-q)) for b,q in zip(B,Q))
    assert J <= sq(V-V0)+1e-8 <= 2*D+2e-8
    assert K <= J+e-D+sqrt(max(0., 2*(e-D)*(2*J-D)))+1e-7
    loss = 0.
    err = 0.
    for q, (l,) in zip(Q, L):
        vals, cols = np.linalg.eigh(q)
        z = cols[:,vals>.5]
        comp = dag(z)@l@z
        g = z@polar(comp)@dag(z)
        near(g@dag(g), q)
        near(dag(g)@g, q)
        loss += z.shape[1]-sq(comp)
        err += sq(l-g)
    assert loss <= J+K+1e-8
    assert err <= 2*loss+1e-8
    assert err <= (5+sqrt(15))*e+1e-8
    if tail < 1 and J+K < 1:
        assert J <= 2*tail/(1+sqrt(1-tail))+1e-8
        assert err <= 2*(J+K)/(1+sqrt(1-J-K))+1e-8
        census["refined"] += 1
    census["rounding"] += 1
    return err


def check(L, U, census, sharp=None):
    k, r, n = len(L),len(L[0]),len(U[0])
    eye = np.eye(n)
    A = [sum(dag(l)@l for l in f) for f in L]
    B = [sum(l@dag(l) for l in f) for f in L]
    near(sum(A), eye)
    S = sum(B)
    e = sum(tr(b@(eye-a)) for a,b in zip(A,B))
    ordered = np.linalg.eigvalsh(S)
    direct = sum(sq(m@l) for i,fi in enumerate(L) for j,fj in enumerate(L)
                 if i != j for l in fi for m in fj)
    near(direct,e)
    ceiling = r*up(k,e/r)
    assert ordered[-1] <= ceiling+1e-8
    if r == 1:
        assert ordered[0] >= low(k,e)-1e-8
        err = round_sectors(L,A,B,e,census)
        if sharp == "upper" and k==2:
            assert err+1e-8 >= e
    if sharp == "lower":
        near(ordered[0],low(k,e))
    if sharp == "upper":
        near(ordered[-1],ceiling)
    if sharp == "reset":
        near(ordered[-1],r)
        near(e,0.)
    success = [l@u for f,u in zip(L,U) for l in f]
    for u in U:
        near(dag(u)@u, eye)
    state = S/n
    for t in range(1,9):
        state = sum(j@state@dag(j) for j in success)/k
        cap = min(1., (ceiling/k)**t)
        assert tr(state) <= cap+1e-8
        if sharp in ("upper","reset"):
            near(tr(state),cap)
            census["equalities"] += 1
        census["depths"] += 1
    census["instruments"] += 1


def extremal(k,e,sign):
    eye = np.eye(k)
    v = np.ones(k)/sqrt(k)
    L, U = [], []
    for a in eye:
        b = sqrt(1-e/k)*a+sign*sqrt(e/k)*(np.ones(k)-a)/sqrt(k-1)
        L.append([np.outer(b,a)])
        h = (a-v)/np.linalg.norm(a-v)
        U.append(eye-2*np.outer(h,h))
    return L,U


def hidden(k,r):
    eye = np.eye(k*r)
    L, U = [], []
    for i in range(k):
        L.append([np.outer(eye[i*r],eye[i*r+j]) for j in range(r)])
        target = list(range(i*r,i*r+r))
        other = [j for j in range(k*r) if j not in target]
        labels = list(range(0,k*r,r))
        rest = [j for j in range(k*r) if j not in labels]
        u = np.empty_like(eye)
        u[labels+rest] = eye[target+other]
        U.append(u.T)
    return L,U


def fair_test(rng, census):
    # A separately prepared pure state with uniform first label.
    for k in (2,3,5):
        n = 2*k
        eye = np.eye(n)
        for t in (.0001,.01,.1,.5,1.):
            labels = [eye[:,i::k] for i in range(k)]
            display = [(q@q.T) for q in labels]
            x = sum(q[:,0] for q in labels)/sqrt(k)
            V = [polar((1-t)*eye+t*iso(rng,n,n)) for _ in labels]
            L = [u@p for u,p in zip(V,display)]
            G = [l@iso(rng,n,n) for l in L]
            e = sum(sq(m@l) for i,l in enumerate(L) for j,m in enumerate(L) if i!=j)
            errors = sum(sq(m@l@x) for i,l in enumerate(L) for j,m in enumerate(L) if i!=j)
            v = np.column_stack([l@x for l in L])
            near(np.diag(dag(v)@v),1/k)
            state = v@dag(v)
            assert np.linalg.eigvalsh(state)[-1] <= up(k,k*errors)/k+1e-8
            for T in range(1,9):
                state = sum(g@state@dag(g) for g in G)/k
                assert tr(state)<= n*up(k,k*errors)*up(k,e)**(T-1)/k**(T+1)+1e-8
                census["fair"] += 1


def main():
    rng = np.random.default_rng(525)
    census = Counter()
    for k in (2,3,4,5,6):
        for sign,cap,tag in [(1,k-1,"upper"),(-1,1,"lower")]:
            for u in [0.,1e-5,.001,.01,.1,.3,.5,.9,1.]:
                check(*extremal(k,cap*u,sign),census,tag)
        for r in range(1,k+2):
            check(*hidden(k,r),census,"reset")
    for k,n,r in [(2,2,1),(3,2,1),(2,5,1),(4,7,1),(2,3,2),(3,5,2),(4,6,3)]:
        base = np.zeros((k*r*n,n),dtype=complex)
        for j in range(n):
            base[(j%k)*r*n+j,j] = 1
        for u in (.0001,.01,.05,.2,.5,1.):
            for _ in range(10):
                w = polar((1-u)*base+u*iso(rng,k*r*n,n))
                check(w.reshape(k,r,n,n),[iso(rng,n,n) for _ in range(k)],census)
    fair_test(rng,census)
    print("Synthetic matrices only. No measurements.")
    print("Instruments",census["instruments"],"depth checks",census["depths"])
    print("Sharp probability equalities",census["equalities"])
    print("Sector roundings",census["rounding"],"with refinement",census["refined"])
    print("Additional fair-launch depth checks",census["fair"])
    print("Binary immediate disagreement 0.01, sharp factor",f"{up(2,.02)/2:.8f}")
    print("All checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
