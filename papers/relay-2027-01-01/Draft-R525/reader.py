"""Exact and numerical checks for Reader.md. Python 3.11 and NumPy."""
from fractions import Fraction as Q
from itertools import product
from math import comb, sqrt
import numpy as np


def exact(k, t, coeff, weights, lam):
    # Labels in (Z/k)^t and weighted scalar questions, allowing non-full images.
    X = list(product(range(k), repeat=t))
    assert sum(weights) == 1 and min(weights) > 0
    costs = {x: sum(w for w, b in zip(weights, coeff)
                    if sum(a*v for a, v in zip(x, b)) % k) for x in X}
    N = len(X)
    amp = {e: 1/(lam+h) for e, h in costs.items()}
    norm = sum(a*a for a in amp.values())
    B = sum(amp.values())/N
    eps = sum(h*amp[e]**2 for e, h in costs.items())/norm
    F = sum(amp.values())**2/(N*norm)
    assert F == (lam+eps)*B
    # Full copy construction indexed by final witness z and source x.
    compressed = []
    tally = Q(0)
    for z in X:
        row = []
        for x in X:
            e = tuple((i-j) % k for i, j in zip(x, z))
            row.append(amp[e])
            tally += costs[e]*amp[e]**2
        compressed.append(sum(row))
    assert sum(a*a for a in compressed)/(N*N*norm) == F
    assert tally/(N*norm) == eps
    # Fourier support check up to numerical precision.
    ff = np.fft.fftn(np.array([float(a*a) for a in amp.values()]).reshape((k,)*t))
    expected = N // sum(h == 0 for h in costs.values())
    assert np.max(abs(ff.imag)) < 1e-8 and np.min(ff.real) > -1e-8
    assert np.sum(ff.real > 1e-8) == expected
    return eps, F, expected


def step(state, k):
    x, r, a, w = state
    r = (r+x) % k
    a = (r-a) % k
    w = (w+a) % k
    r = (r-x) % k
    return x, r, a, w


def periodic():
    count = 0
    for k in range(2, 9):
        states = set(product(range(k), repeat=4))
        assert {step(s, k) for s in states} == states
        for s in states:
            x, r, a, w = s
            once = step(s, k)
            assert once[1] == r
            if r == w == 0:
                assert once == (x, 0, (x-a) % k, (x-a) % k)
            assert step(once, k) == (x, r, a, (w+x+r) % k)
            after = s
            for _ in range(2*k):
                after = step(after, k)
            assert after == s
            count += 1
    print(count, "basis states checked for permutation, receiver reset and recurrence")


def spectral():
    # Independently test the matrix inequality and its compression,
    # using incompatible projectors and general non-projective POVMs.
    rng = np.random.default_rng(525)
    cases = 0
    incompatible = 0
    saturated = 0
    for k, t, d, coeff in [(2, 2, 3, [[1,0],[0,1]]),
                           (2, 3, 2, [[1,0,0],[0,1,1],[1,1,1]]),
                           (3, 2, 3, [[1,0],[1,1],[1,2]]),
                           (4, 1, 4, [[2],[3]])]:
        X = np.array(list(product(range(k), repeat=t)))
        N = len(X)
        labels = X@np.array(coeff).T % k
        m = len(coeff)
        for rep in range(24):
            weights = rng.dirichlet(np.ones(m))
            costs = (labels != 0)@weights
            D = np.zeros((N,d,d), dtype=complex)
            effects = []
            for j in range(m):
                width = 1 if d == k and rep % 2 == 0 else d
                shape = (k*width,d)
                V, _ = np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))
                M = np.array([b.conj().T@b for b in np.split(V,k)])
                assert np.max(abs(M.sum(axis=0)-np.eye(d))) < 1e-10
                D += weights[j]*M[labels[:,j]]
                effects.append(M[0])
            A, B = effects[:2]
            incompatible += int(np.linalg.norm(A@B-B@A) > 1e-6)
            for degree in [1,2,4,9]:
                lhs = np.linalg.eigvalsh(np.linalg.matrix_power(D,degree).mean(axis=0))[-1]
                assert lhs <= np.mean((1-costs)**degree)+1e-9
            for lam in [.03,.25,2.0]:
                bound = np.mean(1/(lam+costs))
                blocks = (1+lam)*np.eye(d)-D
                compression = np.linalg.inv(blocks).mean(axis=0)
                assert np.linalg.eigvalsh(compression)[-1] <= bound+1e-9
                # Verify on the entire source/archive space, so covers mixed inputs.
                L = np.zeros((N,d,N,d), dtype=complex)
                L[np.arange(N),:,np.arange(N),:] = blocks
                P = np.kron(np.ones((N,N))/N,np.eye(d))
                gap = bound*L.reshape(N*d,N*d)-P
                assert np.linalg.eigvalsh(gap)[0] >= -1e-9
                # A commuting reader of one fixed answer attains the spectral limit
                # on a biased source. This exposes the need for uniform source labels
                # in the archive-size consequence.
                v = 1/(lam+costs)
                gap1 = np.diag(bound*(lam+costs))-np.ones((N,N))/N
                assert np.linalg.norm(gap1@v) < 1e-9
                assert np.ptp(v*v) > 1e-6
                saturated += 1
                cases += 1
    print(cases, "full matrix bounds on", incompatible, "incompatible families")
    print(saturated, "biased-source scalar countercontrols at equality")


def mean_bit(T, eps):
    weights = [comb(T, j)/2**T for j in range(T+1)]
    def evaluate(lam):
        a = [1/(lam+j/T) for j in range(T+1)]
        norm = sum(w*u*u for w,u in zip(weights,a))
        error = sum(j/T*w*u*u for j,(w,u) in enumerate(zip(weights,a)))/norm
        F = sum(w*u for w,u in zip(weights,a))**2/norm
        return error, F
    lo, hi = 0., 1.
    assert evaluate(hi)[0] > eps
    for _ in range(T+80):
        lam = (lo+hi)/2
        if evaluate(lam)[0] > eps:
            hi = lam
        else:
            lo = lam
    err,F = evaluate(hi)
    assert abs(err-eps) < 1e-9
    independent = (.5+sqrt(eps*(1-eps)))**T
    assert F >= max(independent, 2*eps+(1-2*eps)/2**T)-1e-9
    print(f"{T:3d}    {independent:.6e}    {F:.8f}")


if __name__ == "__main__":
    assert __debug__
    print("Synthetic calculations. No device observations.")
    q = Q(1,4)
    eps,F,dim = exact(2,2,[(1,0),(0,1)],[2*q,2*q],q)
    assert (eps,F,dim)==(Q(17,142),Q(49,71),4)
    assert 15*F-28*eps == 7
    print("Two bits: error",eps,"return",F,"minimum archive dimension",dim)
    print(f"16 perfect joint trials, inflation 0.01: risk <= {float((Q(35,43)+Q(1,100))**16):.9f}")
    count = 0
    for k,t,coeff in [
            (2,2,[(1,1)]), (2,2,[(1,0),(0,1)]), (2,4,[(1,1,0,0),(0,1,0,1)]),
            (3,3,[(1,0,0),(1,1,0),(1,1,1)]), (4,2,[(2,0),(0,1)]),
            (5,2,[(1,2),(2,3)]), (6,2,[(2,0),(3,3)])]:
        m=len(coeff)
        weights=[Q(2*i,m*(m+1)) for i in range(1,m+1)]
        for lam in [Q(1,20),q,Q(2)]:
            exact(k,t,coeff,weights,lam)
            count += 1
    print(count,"exact frontiers with Fourier support checks")
    periodic()
    spectral()
    print("Mean bit error 0.1")
    print("  T    Independent     Optimal")
    for T in [1,2,4,8,16,32,64,128]:
        mean_bit(T,.1)
