"""Bell extraction for the eight fixed streams straddling 90% in R307.

Default checks both nested cuts in each state. Add --all to check every
six- and seven-qubit subset of the eleven eligible qubits in every state.
The floating calculations only propose witnesses for the integer tests.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import argparse
import hashlib
from fractions import Fraction as F
from itertools import combinations
import numpy as np

Q = 2**90                  # exact dyadic input coordinates
S = 2**20                  # small grid for the optional exhaustive test
B = 10**14                 # witness grid for the close bounds


def draw(h, seed):
    # Same two normal draws as chance(h, 11-h, seed) in the local study.
    key = 1000*h + 10*(11-h) + seed
    rng = np.random.Generator(np.random.PCG64(key))
    x = rng.normal(size=4096) + 1j*rng.normal(size=4096)
    psi = x/np.linalg.norm(x)
    state = np.moveaxis(psi.reshape((2,)*12), h, -1)
    return key, state


def split(state, held):
    order = held + (11,) + tuple(i for i in range(11) if i not in held)
    return state.transpose(order).reshape(2**len(held), -1)


def small(a):
    return np.ascontiguousarray(np.rint(a*S), dtype=np.int64)


def gram(a, b, signs):
    # (a+ib) diag(signs) (a+ib)^dagger with integer entries.
    assert a.shape[1] <= 128 and a.shape == b.shape
    assert np.max(np.abs(a)) <= S and np.max(np.abs(b)) <= S
    assert np.max(np.abs(signs)) <= 1
    def dot(x, y):
        return np.einsum("ik,jk->ij", x, y)
    c, d = a*signs, b*signs
    return dot(c, a)+dot(d, b), dot(d, a)-dot(c, b)


def residue(a, b):
    assert a.size <= 128**2 and a.shape == b.shape
    assert np.max(np.abs(a)) <= 8*S and np.max(np.abs(b)) <= 8*S
    return int((a*a+b*b).sum())


def six(P):
    a, b = small(P.real.reshape(128, 32)), small(P.imag.reshape(128, 32))
    re, im = gram(a, b, 1)
    def transpose_new(z):
        return z.reshape(64, 2, 64, 2).transpose(0, 3, 2, 1).reshape(128, 128)
    re, im = transpose_new(re), transpose_new(im)
    d, v = np.linalg.eigh(re+1j*im)
    C = v*np.sqrt(abs(d))
    a = np.ascontiguousarray(np.rint(C.real), dtype=np.int64)
    b = np.ascontiguousarray(np.rint(C.imag), dtype=np.int64)
    u, w = gram(a, b, np.sign(d).astype(np.int64))
    assert residue(re-u, im-w)*10**10 <= S**4
    return F(residue(a, b), 2*S**2) + F(6, 10**5) + F(1, 10**4)


def seven(P):
    a, b = small(P.real), small(P.imag)
    u, _, vh = np.linalg.svd(a+1j*b, full_matrices=False)
    W = u@vh
    r, i = small(W.real), small(W.imag)
    m, n = gram(r.T.copy(), -i.T.copy(), 1)
    assert residue(m-S**2*np.eye(32, dtype=np.int64), n)*10**8 <= S**4
    t = int((a*r+b*i).sum())
    return F(t*t*10000, 32*10001*S**4)-F(1, 10**4)


def exhaustive(state):
    lo = min(seven(split(state, c)) for c in combinations(range(11), 7))
    hi = max(six(split(state, c)) for c in combinations(range(11), 6))
    assert hi < F(".84") and lo > F(".925")
    return lo, hi


def propose(P):
    m, w = P.shape
    e = w//2
    Z = np.eye(e)/e
    for _ in range(240):
        a, v = np.linalg.eigh(Z)
        assert a[0] > 0
        L = (v*np.sqrt(a))@v.conj().T
        K = (P.reshape(m, 2, e)@L).reshape(m, w)
        u, s, vh = np.linalg.svd(K, full_matrices=False)
        C = u*np.sqrt(s)
        D = (u/np.sqrt(s)).conj().T@P
        d, f = D[:, :e], D[:, e:]
        H = d.conj().T@d + f.conj().T@f
        if np.linalg.norm(H-s.sum()*np.eye(e)) < 1e-11:
            break
        Z = L@H@L.conj().T/s.sum()
    return L, u@vh, C, D


def exact(P):
    def part(x):
        a = np.ldexp(x, 90)
        assert np.array_equal(np.trunc(a), a)
        return np.vectorize(int, otypes=[object])(a)
    return part(P.real), part(P.imag)


def grid(X):
    return tuple(np.rint(a*B).astype(np.int64).astype(object)
                 for a in (X.real, X.imag))


def norm(X):
    a, b = X
    return int((a*a+b*b).sum())


def mul(X, Y):
    a, b = X
    c, d = Y
    return a@c-b@d, a@d+b@c


def column_gram(X):
    a, b = X
    return mul((a.T, -b.T), X)


def close(P):
    L, W, C, D = map(grid, propose(P))
    x, y = exact(P)
    r2 = norm((x, y))
    assert abs(r2-Q**2)*10**13 < Q**2
    m, w = P.shape
    e = w//2
    identity = np.eye(w, dtype=object)
    a, b = column_gram(W)
    assert norm((a-B**2*identity, b))*10**22 < B**4
    a, b = mul((x.reshape(-1, e), y.reshape(-1, e)), L)
    t = int((a.reshape(m, w)*W[0]+b.reshape(m, w)*W[1]).sum())
    lo = F(t*t*10**11, 2*r2*norm(L)*B**2*(10**11+1))
    a, b = mul(C, D)
    assert norm((x*B**2-a*Q, y*B**2-b*Q))*10**22 < Q**2*B**4
    a, b = column_gram(tuple(z.reshape(-1, e) for z in D))
    tr = int(a.trace())
    assert norm((e*a-tr*identity[:e, :e], e*b))*10**16 < e**2*B**4
    gamma = F(tr, e*B**2) + F(1, 10**8)
    main = F(norm(C)*Q**2, 2*B**2*r2)*gamma
    assert main < 1
    hi = main + F(1, 10**10)
    assert lo <= hi < lo+F(1, 10**7)
    return lo, hi


def bounds(lo, hi, scale=10**6):
    return f"{int(lo*scale)}..{(hi*scale).__ceil__()}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="check all 6336 boundary cuts")
    all_cuts = parser.parse_args().all
    means = {6: [], 7: []}
    digest = hashlib.sha256()
    print("Key  six held     seven held     (outward bounds in millionths)")
    for h in (6, 7):
        for seed in range(4):
            key, state = draw(h, seed)
            digest.update(state.astype("<c16").tobytes())
            row = [close(split(state, tuple(range(k)))) for k in (6, 7)]
            assert row[0][1] < F(".9") < row[1][0]
            means[h].append(row[h-6])
            print(key, *(bounds(*pair) for pair in row))
            if all_cuts:
                lo, hi = exhaustive(state)
                print("  all six at most, all seven at least (millionths)",
                      (10**6*hi).__ceil__(), int(10**6*lo))
    for h in (6, 7):
        a, b = (sum(col)/4 for col in zip(*means[h]))
        print("Original mean, held", h, bounds(a, b))
    print("Ordered normalized input SHA256", digest.hexdigest())


if __name__ == "__main__":
    main()
