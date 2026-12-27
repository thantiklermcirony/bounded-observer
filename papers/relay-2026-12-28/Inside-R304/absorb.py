"""R304. Fixed-point spectral certificate. Run with Python -B.

Eigenvectors proposed by a floating solver are tested again using integers.
The imported beat enclosure is proved in R303 Reader.md and Pair.md.
"""

from itertools import combinations
from fractions import Fraction as Fq
import numpy as np


from threshold import Q, beat, sites, mul


def ident(n):
    return np.eye(n, dtype=object)*Q, np.zeros((n, n), dtype=object)


def adj(X):
    return X[0].T, -X[1].T


def add(X, Y, sign=1):
    return X[0]+sign*Y[0], X[1]+sign*Y[1]


def sq(X):
    return X[0]**2+X[1]**2


def small(X, a, b=1):
    assert sum(sq(X).flat)*b*b < (a*Q)**2


def sub(X, rows, cols):
    return tuple(c[np.ix_(rows, cols)] for c in X)


def approx(X):
    return (X[0].astype(float)+1j*X[1].astype(float))/float(Q)


def integer(M):
    return tuple(np.vectorize(lambda x: int(x*float(Q)), otypes=[object])(C)
                 for C in (M.real, M.imag))


def inverse(V, W):
    I = ident(len(V[0]))
    for _ in range(2):
        W = add(W, mul(add(I, mul(W, V), -1), W))
    return W


def lift(A):
    D, M = np.linalg.eig(approx(A))
    V = integer(M)
    W = inverse(V, integer(np.linalg.inv(M)))
    n = len(D)
    I = ident(n)
    C = mul(W, mul(A, V))
    N = tuple(np.zeros_like(r) for r in C)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            a, b = (v[i, j] for v in C)
            x, y = (v[j, j]-v[i, i] for v in C)
            N[0][i, j] = Q*(a*x+b*y)//(x*x+y*y)
            N[1][i, j] = Q*(b*x-a*y)//(x*x+y*y)
    V = mul(V, add(I, N))
    W = inverse(V, mul(add(I, N, -1), W))
    small(V, 7)
    small(W, 200)
    small(add(mul(W, V), I, -1), 1, 10**24)
    C = mul(W, mul(A, V))
    diag = [(a, b) for a, b in zip(np.diag(C[0]), np.diag(C[1]))]
    for c in C:
        np.fill_diagonal(c, 0)
    small(C, 1, 10**18)
    for a, b in diag:
        assert (a*a+b*b)*10**20 > Q*Q
    for (a, b), (x, y) in combinations(diag, 2):
        assert ((a-x)**2+(b-y)**2)*(2*10**6)**2 > Q*Q
    return V, W, diag


def separation(d, e):
    # Ratios d_i/e_j. Compare all unordered pairs by cross multiplication.
    pairs = [(x, y, a, b) for x, y in d for a, b in e]
    for (x, y, a, b), (u, v, c, f) in combinations(pairs, 2):
        r, s = x*c-y*f, x*f+y*c
        g, h = u*a-v*b, u*b+v*a
        assert ((r-g)**2+(s-h)**2)*10**6 > max(r*r+s*s, g*g+h*h)


def main():
    print("Integer checks of cycles starting immediately after port zero")
    U = {w: beat(w) for w in range(1, 5)}
    U[0] = ident(1)
    def rows(w, j, occupied=0):
        return [i for i, x in enumerate(sites(w)) if (x >> (j % 8)) & 1 == occupied]
    old = ident(1)
    old_diag = [(Q, 0)]
    cycles = 0
    for w in range(1, 5):
        A = ident(len(rows(w, 0)))
        B = sub(U[w], rows(w, 1, 1), rows(w, 0))
        for j in range(8):
            A = mul(sub(U[w], rows(w, j+1), rows(w, j)), A)
            if j:
                B = mul(sub(U[w-1], rows(w-1, j+1), rows(w-1, j)), B)
        V, W, diag = lift(A)
        Y = mul(old, mul(B, V))
        small(Y, 20)
        assert min(sq(Y).flat)*10**14 > Q*Q
        separation(diag, old_diag)
        pairs = len(diag)*len(old_diag)
        cycles += pairs
        print(f"w={w}   nonzero entries and distinct ratios {pairs}")
        old, old_diag = W, diag
    F = ident(70)
    for j in range(8):
        F = mul(U[4], F)
        for r in F:
            r[rows(4, j, 1), :] = 0
    small(mul(adj(F), F), 12, 100)
    print("No-emission norm below 0.35")
    ranks = [1, 1+35*35, 70*21, 70*7, 70]
    print("Prefix ranks", *ranks, "sum", sum(ranks), "from beat", 1+8*cycles)
    assert cycles == 2114 and sum(ranks) == 3257
    radius = Fq(35, 100)
    gram = (1-radius)/(1+radius)
    discarded = 24*Fq(112, 1000)*Fq(12, 88)
    assert Fq(12, 100)+Fq(1, 10**18) < radius**2
    assert discarded < gram == Fq(13, 27)
    assert Fq(112, 1000)*Fq(12, 100)**3 == Fq(193536, 10**9)
    print("Projected Gram lower bound", gram-discarded)
    print("Fixed reader, 768 beats, dimension at least", 70*(768//8-47))


if __name__ == "__main__":
    main()
