"""R302. Generate two rational subspace witnesses and verify their bounds.

Requires NumPy. The floating search supplies candidates only. All acceptance
tests on the rounded matrices use arbitrary-size integers, including squared
norms, signs and the real Plucker constraints. No stored candidate is needed.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from fractions import Fraction as F
from itertools import combinations
from math import comb, sqrt
import numpy as np


D, K = 252, 64
p = F(K, D)
delta = F(63, 253 * 47)
Q = 63 * 2**41
TOL = 10**11


def masks(n, k):
    return np.array([sum(1 << a for a in A) for A in combinations(range(n), k)], dtype=np.int64)


S = masks(10, 5)
pop = np.array([i.bit_count() for i in range(1024)])
diff = S[:, None] ^ S
star = (-1)**(((S[:, None] >> np.arange(10)) & 1) @ np.arange(10))
assert (star * star[::-1] == -1).all() and (S + S[::-1] == 1023).all()


def J(x):
    return star[:, None] * x[::-1].conj()


def sign(a, b):
    """Sign of the shuffle from disjoint ordered lists a,b to increasing order."""
    z = np.zeros_like(a)
    for i in range(10):
        z += ((a >> i) & 1) * pop[b & ((1 << i) - 1)]
    return 1 - 2 * (z % 2)


def blocks(real):
    """Signed incidence blocks for degree <=3 or real Slater quadrics."""
    out = []
    for h in range(6 if real else 4):
        x, y = np.where(pop[diff] == 2*h)
        i = x*D + y
        a, b = S[x] & ~S[y], S[y] & ~S[x]
        common = S[x] & S[y]
        if real:
            key = (a | b)*1024 + common
            size = comb(2*h, h)
            e = sign(a, b)
            subsets = masks(2*h, h)
            l = h - pop[subsets[:, None] & subsets]
            H = np.array([(-1)**r * (60 // ((h+1)*comb(h, r)))
                          for r in range(h+1)])[l]
            assert (H @ H == 60*H).all()
            assert (h+1)*H.trace() == 60*size
            if h:
                T = masks(2*h, h-1)
                assert not (H @ ((subsets[:, None] & T) == T)).any()
            M = H / 60
        else:
            key = a*1024 + b
            size = comb(10-2*h, 5-h)
            e = sign(a | b, common)
            subsets, T = masks(10-2*h, 5-h), masks(10-2*h, 3-h)
            H = ((subsets[:, None] & T) == T).astype(int)
            U = np.linalg.qr(H)[0]
            M = U @ U.T
        order = np.argsort(key*D**2 + i).reshape(-1, size)
        assert (key[order] == key[order][:, :1]).all()
        out.append((i[order], e[order], M, H))
    return out


def search(data, real):
    """Extrapolated projection descent. Correctness never assumes convergence."""
    def retract(x):
        W = x if real else np.hstack([x, J(x)])
        lam, U = np.linalg.eigh(W.conj().T @ W)
        return W @ ((U / np.sqrt(lam)) @ U[:K].conj().T)

    rng = np.random.default_rng(302)
    X = retract(rng.standard_normal((D, K)) + 1j*rng.standard_normal((D, K)))
    Y = X
    step, momentum, steps = (1.18, .93, 760) if real else (1., .85, 295)
    for _ in range(steps):
        z = (Y @ Y.conj().T - float(p)*np.eye(D)).ravel()
        if real:
            z = z.real
        E = np.zeros_like(z)
        for i, e, M, _ in data:
            E[i] = ((z[i]*e) @ M)*e
        W = retract(Y - step*E.reshape(D, D) @ Y)
        Y, X = W + momentum*(W-X), W
    return X


def sq(*arrays):
    return sum(int(t)**2 for A in arrays for t in A.ravel())


def certify(X, data, real):
    # Convert coordinates to Python integers before any certificate arithmetic.
    A, B = [np.rint(z*Q).astype(np.int64).astype(object) for z in (X.real, X.imag)]
    assert type(A[0, 0]) is int
    g = sq(A.T@A + B.T@B - Q**2*np.eye(K, dtype=object), A.T@B - B.T@A)
    assert g*TOL**2 < Q**4
    if not real:
        s = sq(A.T@J(A) - B.T@J(B), A.T@J(B) + B.T@J(A))
        assert s*TOL**2 < Q**4
    forms = [A@A.T + B@B.T - (Q**2*16//63)*np.eye(D, dtype=object)]
    if not real:
        forms.append(B@A.T - A@B.T)
    c = sum(sq((z.ravel()[i]*e) @ H) for z in forms for i, e, _, H in data)
    assert c*TOL**2 < Q**4 * (60**2 if real else 1)


def main():
    lower = p/2/462 + p*(F(1, 2)-p)/330
    excess = (F(4, 11) + F(2, 330)) / (D*TOL**2)
    assert excess < F(2, 10**25)
    print("Complex Slater variance floor for projection", lower)
    print("Silence sd floor in percentage points %.15f" % (100*float(delta)*sqrt(lower)))
    for real in (False, True):
        data = blocks(real)
        certify(search(data, real), data, real)
    print("Complex witness certified within 2e-25 of projection variance floor")
    print("Real probe witness certified within 2e-11 of constant projection overlap")
    assert 2*delta/TOL < F(106, 10**15)
    print("Real probe absolute silence departure below 1.06e-13")
    print("Basis-only flat projection by 64 Fourier columns out of 252")


if __name__ == "__main__":
    main()
