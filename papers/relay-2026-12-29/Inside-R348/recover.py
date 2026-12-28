"""R348. Reconstruct the detectable algebra, its trace and its shift from one Gram.

Run python recover.py (only NumPy). Synthetic exact-model checks in floating point.
Control 0 is the identity. Positive cases use unitary controls or an alphabet
containing adjoints. The last test shows why the star condition matters.
The learner sees only alphabet size, word length and the unnormalized Gram.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
import numpy as np

rng = np.random.default_rng(348)
TOL = 1e-7
RANK_TOL = 1e-10


def adj(X):
    return X.conj().T


def power(U, t):
    return np.linalg.matrix_power(U if t >= 0 else adj(U), abs(t))


def check(x, y):
    # Absolute Frobenius/vector norm, including for arrays of multiple columns.
    err = np.linalg.norm(np.asarray(x) - y)
    if not err < TOL:
        raise ArithmeticError(f"residual {err} exceeds {TOL}")


def cols(items):
    return np.column_stack([x.ravel() for x in items])


def words(p, n):
    return product(range(p), repeat=n)


def rank(G):
    vals = np.linalg.eigvalsh(G)
    return int(sum(vals > RANK_TOL * max(1., vals[-1])))


class Learner:
    """All coordinates belong to the Hilbert-Schmidt space of the algebra."""

    def __init__(self, G, p, n):
        if n < 1 or G.shape != (p**n, p**n):
            raise ValueError("invalid record shape")
        check(G, adj(G))
        # Last-letter idle padding gives every shorter Gram.
        self.ranks = [rank(G[::p**k, ::p**k]) for k in range(n, -1, -1)]
        r = self.ranks[-1]
        if r != self.ranks[-2] or any(a >= b for a, b in zip(
                self.ranks[:-2], self.ranks[1:-1])):
            raise ValueError("supply the first plateau")
        m = n - 1
        self.m, self.r = m, r
        N = p**m
        g = G[::p, ::p]
        vals, vecs = np.linalg.eigh(g)
        # V has coordinates of all m-letter words, including the identity e.
        V = self.V = np.sqrt(vals[-r:, None]) * adj(vecs[:, -r:])
        check(adj(V) @ V, g)
        self.e = V[:, 0]
        plus = self.plus = np.linalg.pinv(V)
        # Prefix a maps X to alpha(X) C_a. End-padded rows are its coordinates.
        M = [adj(plus) @ G[::p, a*N:(a+1)*N] @ plus for a in range(p)]
        lifted = np.column_stack([op @ V for op in M])
        check(adj(lifted) @ lifted, G)
        self.A = M[0]
        check(adj(self.A) @ self.A, np.eye(r))
        self.R = [op @ adj(self.A) for op in M]
        check(self.R[0], np.eye(r))
        self.controls = [op @ self.e for op in self.R]
        # R_X(Y)=Y X, hence R_{XY}=R_Y R_X. Extend by linearity from
        # the spanning words to arbitrary coordinates in C^r.
        shifts = [power(self.A, k) for k in range(m)]
        translated = [[S @ op @ adj(S) for op in self.R] for S in shifts]

        def right_word(word):
            out = np.eye(r)
            for k, a in enumerate(word):
                out = out @ translated[k][a]
            return out

        table = cols(right_word(w) for w in words(p, m))
        self.linear = table @ plus
        check(self.linear @ V, table)
        check(cols(self.right(v) @ self.e for v in V.T), V)

    def right(self, x):
        return (self.linear @ x).reshape(self.r, self.r)

    def multiply(self, x, y):
        return self.right(y) @ x

    def star(self, x):
        return adj(self.right(x)) @ self.e

    def trace(self, x):
        return np.vdot(self.e, x)

    def shift(self, x, t):
        return power(self.A, t) @ x

    def word(self, w):
        # Process the last letter first, repeatedly prefixing earlier letters.
        x = self.e
        for a in reversed(w):
            x = self.R[a] @ (self.A @ x)
        return x

    def correlation(self, factors):
        x = self.e
        for a, t, dagger in factors:
            y = self.shift(self.controls[a], t)
            x = self.multiply(x, self.star(y) if dagger else y)
        return self.trace(x)


def lab(U, C, w):
    # Earliest control is written first. No rotating frame used to produce G.
    x = np.eye(len(U))
    for a in w:
        x = U @ C[a] @ x
    return x


def gram(U, C, n):
    data = cols(lab(U, C, w) for w in words(len(C), n))
    return adj(data) @ data


def lab_corr(U, C, factors):
    x = np.eye(len(U))
    for a, t, dagger in factors:
        T = power(U, t)
        y = adj(T) @ C[a] @ T
        x = x @ (adj(y) if dagger else y)
    return np.trace(x)


def test(name, U, C, n, expected_ranks):
    d, p = len(U), len(C)
    eye = np.eye(d)
    check(adj(U) @ U, eye)
    check(C[0], eye)
    model = Learner(gram(U, C, n), p, n)
    if model.ranks != expected_ranks:
        raise ValueError((name, model.ranks))
    # For validation only, compare the inferred algebra with the laboratory
    # through a coordinate map. None of these matrices enters Learner.
    m, r = model.m, model.r
    J = cols(power(U, -m) @ lab(U, C, w) for w in words(p, m)) @ model.plus
    check(adj(J) @ J, np.eye(r))

    def physical(x):
        return (J @ x).reshape(d, d)

    check(physical(model.e), eye)
    for a in range(p):
        check(physical(model.controls[a]), C[a])
    basis = np.eye(r)
    for x in basis:
        X = physical(x)
        check(physical(model.star(x)), adj(X))
        check(model.trace(x), np.trace(X))
        for t in [-19, -1, 0, 1, 17]:
            T = power(U, t)
            check(physical(model.shift(x, t)), adj(T) @ X @ T)
        for y in basis:
            check(physical(model.multiply(x, y)), X @ physical(y))

    # Strictly longer than training. No padding across different durations.
    for length in [n + 1, n + 7, n + 31]:
        W = [rng.integers(p, size=length) for _ in range(24)]
        full = cols(lab(U, C, w) for w in W)
        inferred = cols(model.word(w) for w in W)
        check(adj(inferred) @ inferred, adj(full) @ full)
        rotating = cols(power(U, -length) @ v.reshape(d, d) for v in full.T)
        check(J @ inferred, rotating)

    # Explicit OTOCs and unsorted products with negative times and adjoints.
    for t in [-23, -4, 1, 2, 13]:
        b = p - 1
        factors = [(1, t, True), (b, 0, True), (1, t, False), (b, 0, False)]
        check(model.correlation(factors), lab_corr(U, C, factors))
    for _ in range(48):
        factors = [(rng.integers(1, p), int(rng.integers(-25, 26)),
                    bool(rng.integers(2))) for _ in range(7)]
        check(model.correlation(factors), lab_corr(U, C, factors))
    print(f"{name:24} d={d} p={p} m={m} G={p**n}x{p**n} ranks={model.ranks}")
    return model


def random_unitary(d):
    x = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return np.linalg.qr(x)[0]


def main():
    print("Synthetic checks. Unnormalized trace. All residual norms below", TOL)
    I = np.eye(2)
    X = np.array([[0, 1], [1, 0]])
    Z = np.diag([1, -1])
    H = (X + Z) / np.sqrt(2)
    E = np.array([[0, 1], [0, 0]])
    test("scalar control", H, [I, 1j*I], 1, [1, 1])
    test("commuting sectors", Z, [I, Z], 2, [1, 2, 2])
    pauli = test("noncommuting shifts", H, [I, Z], 3, [1, 2, 4, 4])
    vals = [pauli.correlation([(1,t,1), (1,0,1), (1,t,0), (1,0,0)])/2
            for t in (1, 2)]
    check(vals, np.array([-1., 1.]))
    print("  Normalized Z(t) Z Z(t) Z traces at t=1,2: -1, +1")
    test("adjoint pair", I, [I, E, adj(E)], 3, [1, 3, 4, 4])
    test("two generic controls", random_unitary(3),
         [np.eye(3), random_unitary(3), random_unitary(3)], 3, [1, 3, 9, 9])
    test("generic d=4", random_unitary(4), [np.eye(4), random_unitary(4)], 5,
         [1, 2, 4, 8, 16, 16])
    omega = np.exp(2j*np.pi/3)
    F = omega**np.outer(np.arange(3), np.arange(3)) / np.sqrt(3)
    D = np.diag(omega**np.arange(3))
    test("Fourier qutrit", F, [np.eye(3), D], 5, [1, 2, 4, 6, 9, 9])
    test("hidden multiplicity", np.kron(H, random_unitary(3)),
         [np.eye(6), np.kron(Z, np.eye(3))], 3, [1, 2, 4, 4])
    T = np.eye(3)
    T[:2, :2] = H
    test("qubit plus scalar", T, [np.eye(3), np.diag([1, -1, 1j])], 4,
         [1, 2, 4, 5, 5])
    print("Per case: all basis products, adjoints, traces and 5 signed shifts;")
    print("72 held-out histories in three Grams; 5 OTOCs and 48 unsorted traces.")

    # The unobserved spectator changes physical spectra and cross-duration
    # overlaps. At any fixed length its unitary cancels in K_v^* K_w.
    A = np.diag([1, 1j])
    U, V = np.kron(A, I), np.kron(A, Z)
    C = [np.eye(4), np.kron(X, I), np.kron(Z, I)]
    for k in range(1, 6):
        check(gram(U, C, k), gram(V, C, k))
    ret = [np.vdot(lab(B, C, [0]), lab(B, C, [0, 0])) for B in (U, V)]
    check(ret, np.array([2 + 2j, 0]))
    print("Unobservable spectator: equal Grams at lengths 1..5;")
    print("  unequal idle overlaps tr(K_0^* K_00) = 2+2i and 0.")

    # Without star closure, even the same numerical controls can give the
    # same Grams at every length while missing a mixed star moment. Each
    # nonidle letter maps odd indices to even and any two multiply to zero.
    # A single nonidle at an even or odd time gives two orthogonal units.
    J = np.eye(4)
    N = np.zeros((4, 4))
    N[0, 1] = 1
    U, V = J[[2, 1, 0, 3]], J[[2, 3, 0, 1]]
    C = [J, N]
    for k in range(1, 7):
        G = gram(U, C, k)
        check(G, gram(V, C, k))
        if rank(G) != min(1 + k, 3):
            raise ArithmeticError("unexpected non-star example rank")
    factors = [(1,0,1), (1,0,0), (1,1,1), (1,1,0)]
    moments = [lab_corr(B, C, factors) for B in (U, V)]
    check(moments, np.array([1., 0.]))
    print("Without star closure: same controls, equal Grams at lengths 1..6;")
    print("  tr(N^* N alpha(N)^* alpha(N)) = 1 and 0. Star recovery fails.")
    print("PASS")


if __name__ == "__main__":
    main()
