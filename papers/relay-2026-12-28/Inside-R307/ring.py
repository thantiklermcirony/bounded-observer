"""Finite one-count reader on an eight-site ring. See Light.md.

NumPy proposes measurement frames and dual factors. All matrix checks
use integer pairs. No stored data, random choices or SDP solver.
"""
import os
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from math import isqrt, log
from fractions import Fraction
import numpy as np

Q = 10**30
N = 70

# Integer beat construction adapted from R303 reader.py, now eight ticks.
def zeros(shape):
    return np.zeros(shape, dtype=object)


def mul(X, Y):
    a, b = X
    c, d = Y
    return (a@c-b@d)//Q, (a@d+b@c)//Q


def power32(X):
    for _ in range(5):
        X = mul(X, X)
    return X


def evolution(H):
    """Scale by 32, use degree 24, square back."""
    assert max(abs(H).sum(1)) <= 16*Q
    a = Q*np.eye(len(H), dtype=object)
    b = zeros(a.shape)
    re, im = a, b
    for r in range(1, 25):
        a, b = (H@b)//(32*r*Q), (-H@a)//(32*r*Q)
        re, im = re+a, im+b
    return power32((re, im))


def sites(w):
    return [s for s in range(256) if s.bit_count() == w]


def beat(w):
    labels = sites(w)
    fields = [isqrt(k*Q*Q) % Q for k in (2, 3, 5, 7, 11, 13, 17, 19)]
    H = zeros((len(labels), len(labels)))
    K = zeros(H.shape)
    for i, x in enumerate(labels):
        for j in range(8):
            if not (x >> j) & 1:
                continue
            H[i, i] += (4*fields[j])//5
            K[i, i] += (13*Q//10)*((x >> ((j+1)%8)) & 1)
            for step in (-2, -1, 1, 2):
                dest = 1 << ((j+step)%8)
                if not dest & x:
                    H[i, labels.index(x - (1 << j) + dest)] = (
                        Q if abs(step) == 1 else 3*Q//5)
    assert (H == H.T).all()
    A = mul(evolution(H), evolution(K))
    for _ in range(3):
        A = mul(A, A)
    return A


def norm2(A):
    x, y = A
    return x*x+y*y



def quiet(w, U):
    """Eight consecutive null ports, then double block length three times."""
    labels = sites(w)
    F = Q*np.eye(len(labels), dtype=object), zeros(U[0].shape)
    for j in range(1, 9):
        F = mul(U, F)
        rows = [i for i, s in enumerate(labels) if (s >> (j % 8)) & 1]
        for part in F:
            part[rows] = 0
    for _ in range(3):
        F = mul(F, F)
    f = Fraction(norm2(F).sum(), Q**2)
    assert f < Fraction(19, 10000)
    print("weight", w, "silent 64, squared Frobenius", format(float(f), ".9g"))


def grid(X):
    quantize = np.vectorize(lambda x: int(round(x*10**15))*10**15, otypes=[object])
    return quantize(X.real), quantize(X.imag)


def adj(X):
    return X[0].T, -X[1].T


def residual(A):
    r, i = A
    delta = r-Q*np.eye(len(r), dtype=object)
    assert (delta*delta + i*i).sum()*10**24 < Q**2


def guess(V):
    weights = np.ones(N)
    for _ in range(512):
        X = V*weights
        e, z = np.linalg.eigh(X@X.conj().T)
        Y = ((z*e**-.5)@z.conj().T)@X
        weights = np.real((V.conj()*Y).sum(axis=0))
    return (grid(Y), grid((z*e**-.25)@z.conj().T),
            grid((z*e**.25)@z.conj().T))


def dual(V, C, D):
    residual(mul(C, D))
    assert norm2(C).sum() <= 400*Q**2
    m = max(norm2(mul(C, V)).sum(0))
    assert m * 10**9 <= (10**9+1)*Q**2
    return Fraction(10**9+2, 10**9) * Fraction(norm2(D).sum(), Q**2*N)


def information(V):
    Y = V.copy()
    for _ in range(128):
        M = Y.conj().T@V
        p = abs(M)**2
        posterior = p/np.maximum(p.sum(1)[:, None], 1e-300)
        grad = V@(M*np.log(np.maximum(posterior, 1e-300))).conj().T
        T = Y + .25*(grad+3*Y)
        e, z = np.linalg.eigh(T@T.conj().T)
        Y = ((z*e**-.5)@z.conj().T)@T
    return grid(Y)


S = 10**20


def ln_mantissa(x, unit):
    # 1 <= x/unit <= 2. Compute S times 2 atanh((x-unit)/(x+unit)).
    v = S*(x-unit)//(x+unit)
    square = v*v//S
    total = 0
    for j in range(1, 44, 2):
        total += v//j
        v = (v*square)//S
    return 2*total


LN2 = ln_mantissa(2, 1)


def ln_scaled(x):
    n = int(x).bit_length()-1
    return n*LN2+ln_mantissa(x, 1 << n)


def xlogx(x):
    return x * ln_scaled(x) if x else 0


def report(name, rows):
    a = np.vstack(rows)
    r = a.sum(1)
    total = r.sum()
    assert abs(total-N*Q**2)*10**10 < N*Q**2
    success = Fraction(sum(a[i, i % N] for i in range(2*N)), total)
    relabel = Fraction(a.max(1).sum(), total)
    info = Fraction(total*ln_scaled(N) + sum(map(xlogx, a.flat))
                    - sum(map(xlogx, r)), total*LN2)
    print(name, "indexed, relabelled, bits",
          *(format(float(x), ".9f") for x in (success, relabel, info)))
    return success, info


def haar():
    H = lambda m: sum(1/j for j in range(1, m+1))
    I = log(N)-H(71)+(36*H(36)+35*H(35)-35*(H(69)-1))/71
    print("Haar PGM mean indexed, bits", format(36/71, ".9f"), format(I/log(2), ".9f"))


def second(U3, U4, first):
    # Store packet one coherently. Count packet two only.
    upper = Fraction(0)
    baseline = Fraction(0)
    trace_sum = Fraction(0)
    rows = []
    for bit in range(2):
        pieces = []
        for a, V in enumerate(first):
            labels = sites(4-a)
            # Empty port zero, keeping the first packet as a spectator.
            col = [i for i, x in enumerate(labels) if not (x & 1)]
            row = [i for i, x in enumerate(labels) if ((x >> 1) & 1) == bit]
            step = tuple(t[np.ix_(row, col)] for t in (U3 if a else U4))
            pieces.append(mul(step, V))
        block = tuple(np.vstack(pair) for pair in zip(*pieces))
        X = (block[0].astype(float)+1j*block[1].astype(float))/float(Q)
        Y, C, D = guess(X)
        residual(mul(Y, adj(Y)))
        upper += dual(block, C, D)
        amplitudes = mul(adj(Y), block)
        tr = Fraction(amplitudes[0].trace(), N*Q) - Fraction(1, 10**10)
        assert tr > 0
        baseline += tr*tr
        trace_sum += tr
        rows.append(norm2(amplitudes))
    p, _ = report("second only, guess", rows)
    assert Fraction("0.77117165") + Fraction(1, 10**9) < p
    assert upper < Fraction("0.77117167")
    assert baseline >= Fraction("0.766927") and trace_sum > 1
    leakage = (trace_sum**2-1)**2/4
    print("second PGM lower rounded down", int(baseline*10**6), "/ 10^6")
    print("second compression leakage lower rounded down", int(leakage*10**6), "/ 10^6")
    print("dual upper rounded upward", (upper*10**10).__ceil__(), "/ 10^10")


def main():
    for w in range(1, 5):
        U = beat(w)
        quiet(w, U)
        if w == 3:
            U3 = U
    upper = Fraction(0)
    first = []
    results = {"PGM": [], "guess": [], "information": []}
    for bit in range(2):
        rows = [i for i, x in enumerate(sites(4)) if x % 2 == bit]
        V = U[0][rows], U[1][rows]
        first.append(V)
        X = (V[0].astype(float)+1j*V[1].astype(float))/float(Q)
        Y, C, D = guess(X)
        upper += dual(V, C, D)
        for name, frame in zip(results, (V, Y, information(X))):
            residual(mul(frame, adj(frame)))
            results[name].append(norm2(mul(adj(frame), V)))
    p, i = report("PGM", results["PGM"])
    q, j = report("guess", results["guess"])
    _, k = report("information", results["information"])
    assert Fraction("0.51808559") + Fraction(1, 10**9) < q
    assert upper < Fraction("0.51808560")
    assert q-p > Fraction("0.00933") and j-i > Fraction("0.074")
    assert k-i > Fraction("0.198") and k > Fraction("2.64996")
    print("dual upper rounded upward", (upper*10**10).__ceil__(), "/ 10^10")
    haar()
    second(U3, U, first)


if __name__ == "__main__":
    main()
