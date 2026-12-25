"""R166 signed swaps. Run python -B bright.py with assertions enabled."""

import numpy as np

assert __debug__, "Run without -O."
TOL = 2e-12
I = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Z = np.diag([1, -1])
kron = np.kron


def adj(m):
    return m.conj().T


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=TOL)


def swap(d):
    return np.eye(d * d).reshape(d, d, d, d).transpose(1, 0, 2, 3).reshape(d*d, d*d)


def projections(d):
    f = swap(d)
    return {s: (np.eye(d*d) + s*f)/2 for s in (1, -1)}


def luders(seed, d):
    return {s: p @ seed @ p for s, p in projections(d).items()}


def reader(branches, d):
    """Check both the two-sign experiment and the one-trace formula."""
    pp = projections(d)
    omega = sum(branches.values())
    close(omega, adj(omega))
    close(np.trace(omega), 1)
    for s, branch in branches.items():
        close(branch, adj(branch))
        close(pp[s] @ branch @ pp[s], branch)
        assert np.linalg.eigvalsh(branch).min() >= -TOL

    def f(u):
        close(adj(u) @ u, np.eye(d))
        op = kron(u, np.eye(d))
        total = 0.
        signed = 0.
        for s, branch in branches.items():
            out = op @ branch @ adj(op)
            for t, p in pp.items():
                prob = np.trace(p @ out).real
                assert prob >= -TOL
                total += prob
                signed += s*t*prob
        close(total, 1)
        close(signed, np.trace(omega @ kron(adj(u), u)))
        return signed

    return f, omega


def midpoint(f, b):
    b2 = b @ b
    close(f(b2 @ b2), 1)
    one, two = f(b), f(b2)
    assert two < 1 - TOL
    close(2*one, 1+two)
    return one, two


def preserve(b, v):
    return b @ v @ adj(b) @ adj(v)


def reverse(b, v):
    return b @ v @ b @ adj(v)


def certificate(f, bs, vs):
    n = len(bs)
    assert len(vs) == n
    for j, (b, v) in enumerate(zip(bs, vs)):
        midpoint(f, b)
        close(f(reverse(b, v)), 1)
        for i in range(j):
            close(f(preserve(bs[i], b)), 1)
            close(f(preserve(bs[i], v)), 1)


def faithful():
    d = 4
    # Full rank, swap invariant, correlated. A signed mean can be negative.
    seed = (np.eye(d*d)-swap(d)/2)/(d*d-d/2)
    f, omega = reader(luders(seed, d), d)
    assert np.linalg.eigvalsh(omega).min() > 0
    bs = [(np.eye(d) + 1j*a)/np.sqrt(2) for a in (kron(Z, I), kron(I, Z))]
    vs = [kron(X, X), kron(np.diag([1, 1j]), X)]
    certificate(f, bs, vs)
    close(midpoint(f, bs[0]), (3/7, -1/7))
    assert f(preserve(bs[1], vs[0])) < 1 - TOL
    assert np.linalg.norm(vs[0] @ vs[1] - vs[1] @ vs[0]) > 1
    print("D=4, n=2. Faithful correlated case passes. f(B1)=3/7, f(B1^2)=-1/7.")
    # Unequal populations, with independent input copies.
    rho = np.diag([5, 1, 3, 1])/10
    g, _ = reader(luders(kron(rho, rho), d), d)
    certificate(g, bs, vs)
    close(midpoint(g, bs[0]), (0.52, 0.04))
    close(midpoint(g, bs[1]), (0.68, 0.36))
    print("D=4, n=2. Nonuniform independent copies pass both calibrations.")


def hidden():
    d = 3
    b = np.diag([1, 1j, -1])
    v = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    basis = np.eye(d*d)
    plus = (basis[1]+basis[3])/np.sqrt(2)
    minus = (basis[1]-basis[3])/np.sqrt(2)
    proj = lambda a: np.outer(a, a.conj())
    reset = {1: (proj(plus) + proj(basis[8]))/3, -1: proj(minus)/3}
    standard = luders(np.eye(d*d)/(d*d), d)
    for s in (1, -1):
        close(np.trace(reset[s]), np.trace(standard[s]))
    f, omega = reader(reset, d)
    assert np.linalg.matrix_rank(omega, tol=TOL) == 3
    close(np.trace(omega.reshape(d, d, d, d), axis1=1, axis2=3), np.eye(d)/d)
    close(np.trace(omega.reshape(d, d, d, d), axis1=0, axis2=2), np.eye(d)/d)
    certificate(f, [b], [v])
    close(midpoint(f, b), (1/3, -1/3))
    close(reverse(b, v), np.diag([1j, 1j, 1]))
    print("D=3, n=1. Nonfaithful reset passes falsely despite uniform marginals.")

    b2 = np.diag([1, 1j])
    f2, _ = reader(luders(np.diag([1, 2, 2, 1])/6, 2), 2)
    certificate(f2, [b2], [X])
    close(midpoint(f2, b2), midpoint(f, b))
    print("D=2, n=1. Faithful example matches all four D=3 reset readings.")

    for eps in (1., 0.1, 0.01, 0.001):
        mixed = {s: (1-eps)*reset[s] + eps*standard[s] for s in (1, -1)}
        g, omega = reader(mixed, d)
        close(np.linalg.eigvalsh(omega).min(), eps/9)
        close(g(b @ b @ b @ b), 1)
        close(1+g(b @ b)-2*g(b), 8*eps/9)
        close(1-g(reverse(b, v)), 4*eps/9)
    print("D=3. Four faithful mixtures match both predicted residuals.")


if __name__ == "__main__":
    faithful()
    hidden()
    print("PASS. Synthetic calculations only.")
