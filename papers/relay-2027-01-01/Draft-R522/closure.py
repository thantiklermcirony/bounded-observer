"""Closure.md numerical checks. Run python -B closure.py with NumPy.

These calculations start from active spin generators. They do not test the
separate theorem producing continuous spin control from a finite gate set.
"""
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.]).astype(complex)
PAULI = (X, Y, Z)
A = np.diag(np.exp(1j*np.array([-1., 1.])*np.pi/3))
BASIS = [1j*np.kron(p, I) for p in PAULI]
OMEGA = np.kron(1j*Y, I)
RNG = np.random.default_rng(522)


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=2.e-9, atol=2.e-9)


def adj(x):
    return x.conj().T


def block(u, v):
    zero = np.zeros_like(u)
    return np.block([[u, zero], [zero, v]])


def span(matrices):
    vectors = np.stack([a.ravel() for a in matrices])
    data = np.hstack((vectors.real, vectors.imag))
    _, values, rows = np.linalg.svd(data, full_matrices=False)
    # Keep the threshold far from every numerical singular value.
    assert all((s < 1.e-9 or s > 1.e-7) for s in values)
    return [(v[:16]+1j*v[16:]).reshape(4, 4)
            for s, v in zip(values, rows) if s > 1.e-8]


def lie(gates):
    current = BASIS
    while True:
        pool = current + [g@a@adj(g) for g in gates for a in current]
        pool += [a@b-b@a for i, a in enumerate(current) for b in current[:i]]
        grown = span(pool)
        assert len(grown) <= 15
        if len(grown) == len(current):
            return grown
        current = grown


def invariant_skew_dimension(alg):
    # Solve X^T B + B X = 0 for complex antisymmetric B.
    parts = []
    for i in range(4):
        for j in range(i):
            b = np.zeros((4, 4), complex)
            b[i, j], b[j, i] = 1., -1.
            parts.append(np.concatenate([(x.T@b+b@x).ravel() for x in alg]))
    return 6-int(np.linalg.matrix_rank(np.stack(parts), tol=1.e-8))


def verify_spin_expansion():
    diag = (np.diag([s, t, s*t]) for s in (-1, 1) for t in (-1, 1))
    group = [d@np.roll(np.eye(3), j, axis=0) for d in diag for j in range(3)]
    axis = np.array([1., -1., 0.])/np.sqrt(2.)
    target = 2*np.outer(axis, axis)-np.eye(3)
    weights = [(1+3*np.trace(target.T@t))/12 for t in group]
    close(sum(weights), 1.)
    close(sum(w*t for w, t in zip(weights, group)), target)
    assert min(weights) < 0


def returns_row(g):
    def r(u):
        return abs(np.trace(u))**2/16

    def moments(u):
        x = np.array([r(np.kron(np.linalg.matrix_power(A, j), I)@u)
                      for j in range(3)])*16/3
        return x.sum(), np.exp(2j*np.pi*np.arange(3)/3)@x

    flip = np.kron(X, I)
    gf = flip@g@flip
    first = moments(gf@adj(g))[0]
    second = r(g@gf@adj(g)@adj(gf))
    s, c = moments(g)
    close(s, abs(np.trace(g[:2,:2]))**2 + abs(np.trace(g[2:,2:]))**2)
    close(c, np.trace(g[:2,:2])*np.trace(g[2:,2:]).conj())
    if abs(first-8) < 1.e-9:
        return 3
    if abs(second-1) < 1.e-9:
        return 6
    return 10 if abs(s*s-4*abs(c)**2) < 1.e-9 else 15


def unit(x):
    return x/np.linalg.norm(x)


def root(n, sign, index, axis):
    theta = np.pi*index/n
    h = sum(a*b for a, b in zip(unit(np.asarray(axis)), PAULI))
    r = np.cos(theta)*I+1j*np.sin(theta)*h
    return np.exp(1j*(-sign*np.pi/3-np.pi*index)/n)*r


def test(n, u, v, dim, skew):
    g = block(u, v)
    close(adj(g)@g, np.eye(4))
    close(np.linalg.matrix_power(g, n), np.kron(A, I))
    alg = lie([g])
    assert len(alg) == dim
    assert returns_row(g) == dim
    assert invariant_skew_dimension(alg) == skew
    for a in alg:
        close(a+adj(a), 0.)
        close(np.trace(a), 0.)
    return g


def commuting():
    z = np.exp(2j*np.pi/3)
    roots = [I, np.diag([1., z]), np.diag([1., z*z])]
    for i, j, dim, order in [(0, 0, 3, 1), (1, 1, 3, 3),
                             (0, 1, 6, 3), (1, 2, 6, 1)]:
        u, v = np.exp(-1j*np.pi/9)*roots[i], np.exp(1j*np.pi/9)*roots[j]
        test(3, u, v, dim, 3 if dim == 3 else 2)
        relative = u[1,1]*v[1,1]/(u[0,0]*v[0,0])
        found = next(k for k in range(1, 4) if abs(relative**k-1) < 1.e-10)
        assert found == order
        print(f"commuting n=3    Lie dimension={dim}    projective components={order}")


def noncommuting():
    a, b = np.array([.6, .8, 0.]), np.array([-.6, .8, 0.])
    for n, r, s in [(3, 1, 1), (9, 2, 2), (9, 1, 2), (27, 5, 7)]:
        u, v = root(n, 1, r, a), root(n, -1, s, b)
        assert np.linalg.norm(u@v-v@u) > .01
        dim, skew = (10, 1) if r == s else (15, 0)
        g = test(n, u, v, dim, skew)
        if r == s:
            phase = np.exp(-1j*np.pi*(r+s)/n)
            close(g.T@OMEGA@g, phase*OMEGA)
            # A spin-controlled X breaks the form. A retained spin rotation
            # preserves it. Test both extensions independently.
            assert len(lie([g, block(I, X)])) == 15
            assert len(lie([g, np.kron(1j*X, I)])) == 10
        print(f"noncommuting n={n:2d}  steps={r},{s}    Lie dimension={dim}    skew forms={skew}")
    count = 0
    for n in (3, 9, 27):
        for j in range(12):
            r = int(RNG.integers(1, n//2+1))
            s = r if j % 2 == 0 else r % (n//2)+1
            u = root(n, 1, r, RNG.normal(size=3))
            v = root(n, -1, s, RNG.normal(size=3))
            assert np.linalg.norm(u@v-v@u) > 1.e-6
            test(n, u, v, 10 if r == s else 15, int(r == s))
            count += 1
    print(f"Random independent axis checks passed   {count}")
    print("Adding controlled X to the symplectic examples gives Lie dimension 15")


if __name__ == "__main__":
    verify_spin_expansion()
    commuting()
    noncommuting()
    print("Seven-return classification and signed tetrahedral expansion passed")
