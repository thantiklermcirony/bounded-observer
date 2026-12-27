"""Integer Heisenberg effects on packets 1 to 8. See Effect.md.

exact_effects() returns a tuple of (real, imaginary) integer matrix pairs,
denominator ring.Q, in ring.sites(4) order. Uniform operator error < 4e-20.
"""
import numpy as np
from ring import Q, beat, sites

B = 10**6
assert B**5 == Q


def limbs(pair):
    # Low limb first. The last limb also carries the sign.
    a = np.stack(pair)
    out = np.empty((6, *a.shape), dtype=np.int64)
    for j in range(5):
        a, digit = a//B, a%B
        out[j] = digit
    assert np.max(abs(a)) < B
    out[5] = a
    return out


def pair(X):
    a = X[5].astype(object)
    for digit in X[4::-1]:
        a = a*B + digit
    return a[0], a[1]


def adj(X):
    a = X.transpose(0, 1, 3, 2).copy()
    a[:, 1] *= -1
    return a


def product(X, Y):
    """Exactly ring.mul, using bounded integer limb convolutions."""
    assert X.shape[3] == Y.shape[2] <= 70
    assert np.max(np.abs(X)) < B and np.max(np.abs(Y)) < B
    c = np.zeros((11, 2, X.shape[2], Y.shape[3]), dtype=np.int64)
    for i, (a, b) in enumerate(X):
        for j, (d, e) in enumerate(Y):
            c[i+j, 0] += a@d - b@e
            c[i+j, 1] += a@e + b@d
    for i in range(10):
        carry, c[i] = divmod(c[i], B)
        c[i+1] += carry
    assert np.max(np.abs(c[10])) < B
    return c[5:]


def hermitian(X):
    a, b = pair(X)
    # Integer symmetric and skew-symmetric parts rounded towards zero.
    delta = b-b.T
    return (a+a.T)//2, np.sign(delta)*(abs(delta)//2)


def exact_effects():
    """All eight one-count effects, no intervening measurements."""
    labels = [sites(w) for w in range(5)]
    U = {w: limbs(beat(w)) for w in range(1, 5)}
    V = {w: adj(U[w]) for w in U}
    effects = []
    for last in range(8):
        A = {0: np.zeros((6, 2, 1, 1), dtype=np.int64)}
        for w in range(max(1, 4-last), 5):
            rows = [i for i, x in enumerate(labels[w]) if x & (1 << last)]
            R = U[w][:, :, rows, :].copy(order="C")
            A[w] = product(adj(R), R)
        for j in range(last-1, -1, -1):
            mask = 1 << j
            # Descending weights preserve the needed lower-weight input block.
            for w in range(4, max(0, 3-j), -1):
                z = [i for i, x in enumerate(labels[w]) if not (x & mask)]
                f = [i for i, x in enumerate(labels[w]) if x & mask]
                g = [labels[w-1].index(labels[w][i]-mask) for i in f]
                C = np.zeros_like(A[w])
                zz, ff, gg = [(slice(None), slice(None), *np.ix_(r, r))
                              for r in (z, f, g)]
                C[zz] = A[w][zz]
                C[ff] = A[w-1][gg]
                A[w] = product(V[w], product(C, U[w]))
        effects.append(hermitian(A[4]))
    return tuple(effects)


def main():
    from ring import mul
    # Exact comparisons, including negative signed limbs.
    R = np.arange(35, dtype=object).reshape(5, 7)
    A = (R*Q//19 - Q, R**2*Q//1511 - Q//9)
    X = limbs(A)
    for L, M in ((X, adj(X)), (adj(X), X)):
        C = pair(product(L, M))
        D = mul(pair(L), pair(M))
        assert all(np.array_equal(c, d) for c, d in zip(C, D))
    print("Exact product comparisons passed.")
    for t, (a, b) in enumerate(exact_effects(), 1):
        assert np.array_equal(a, a.T) and np.array_equal(b, -b.T)
        assert a.shape == b.shape == (70, 70)
        print("packet", t, "trace numerator", a.trace())
    print("Denominator", Q)


if __name__ == "__main__":
    main()
