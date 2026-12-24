"""R100. Static Hamiltonian, clock readouts, archive size and exact time bounds.
Synthetic only. Python 3.10+, numpy, scipy. Run with assertions on.
"""

from fractions import Fraction as Q
from itertools import pairwise, product
from math import factorial, pi, sqrt

import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply

if not __debug__:
    raise RuntimeError("Enable assertions")
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0, -1.0])
H = (X + Z) / sqrt(2)
plus = np.array([1.0, 1.0]) / sqrt(2)
zero = np.array([1.0, 0.0])
L = 12
d = 128
S, M, N, A, B, C, F = range(7)  # S, first meter, second meter, readers 1-3, analyzer


def kron(*ms):
    x = ms[0]
    for a in ms[1:]:
        x = np.kron(x, a)
    return x


def on(items):
    return kron(*(items.get(j, I) for j in range(7)))


Id = np.eye(d, dtype=complex)


def adj(u):
    return u.conj().T


def rot(u, x):
    return np.cos(x) * Id + 1j * np.sin(x) * u


def same(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-10, atol=1e-11)


def matrix_power2(H):
    return H @ H


def ctrl(a, b):
    return on({a: (I + Z) / 2}) + on({a: (I - Z) / 2, b: X})


hh = on({A: H, B: H, C: H})
compare = hh @ ctrl(A, B) @ ctrl(A, C) @ hh
Fstorage = on(
    {
        r: np.cos(pi / m) * I - 1j * np.sin(pi / m) * X
        for r, m in zip((A, B, C, F), (5, 7, 11, 13))
    }
)
basis = on({A: H, B: H, C: H, F: H})
start = kron(plus, plus, plus, zero, zero, zero, zero)
embed = np.stack([kron(x, plus, plus, zero, zero, zero, zero) for x in I], axis=1)
signs = np.array(list(product((1, -1), repeat=4)))


def gates(alpha, beta, n):
    a = n[0] * X + n[1] * Y + n[2] * Z
    W = lambda m: rot(on({S: Z, m: Y}), alpha / 2)
    V = lambda m, r: rot(on({m: a, r: Y}), -beta)
    seq = [
        W(M),
        V(M, A),
        V(M, B),
        W(N),
        V(N, C),
        rot(on({S: X, F: Y}), -pi / 4),
        compare,
    ]
    seq += [Fstorage] * (L - len(seq))
    return seq, [rot(on({M: X}), alpha), matrix_power2(W(M))], matrix_power2(V(M, A))


def graph(seq, terms, V):
    # Physical vertices 0,...,12 plus three per square.
    edges = {}
    for j, U in enumerate(seq, 1):
        edges[j - 1, j] = sqrt(j * (L + 1 - j)) * U
    for h, U in enumerate(terms):
        a, b, c = L + 1 + 3 * h, L + 2 + 3 * h, L + 3 + 3 * h
        edges[0, a], edges[a, c], edges[0, b], edges[b, c] = U, V, V, U
    n = L + 1 + 3 * len(terms)
    blocks = [[None] * n for _ in range(n)]
    scalar = np.zeros((n, n))
    for (i, j), g in edges.items():
        scalar[i, j] = scalar[j, i] = np.linalg.norm(g[:, 0])
        blocks[j][i] = sp.csr_matrix(g)
        blocks[i][j] = blocks[j][i].getH()
    return sp.bmat(blocks, format="csr"), scalar


def tail(seq, x):
    for g in seq:
        x = g @ x
    return x


def observe(x):
    return (basis @ x).reshape(-1, 16)


def probs(x):
    p = np.sum(abs(observe(x)) ** 2, axis=0)
    return p / p.sum()


def archive(seq):
    # Work maps after X-projecting the four reported bits.
    K = (basis @ tail(seq, embed)).reshape(-1, 16, 2)
    ranks = np.array(
        [np.linalg.matrix_rank(c, tol=1e-10) for c in K.transpose(1, 0, 2)]
    )
    compressed = []
    for i, t in enumerate(K.transpose(1, 0, 2)):
        _, s, v = np.linalg.svd(t, full_matrices=False)
        B = s[: ranks[i], None] * v[: ranks[i], :]
        compressed.append(B)
        same(adj(B) @ B, adj(t) @ t)
    G = np.vstack(compressed)
    same(adj(G) @ G, I)
    return int(ranks.sum())


def conditional_joints(alpha, beta, n):
    # Independent calculation of all 16 joint probabilities by conditional meters.
    op = n[0] * X + n[1] * Y + n[2] * Z

    def E(r):
        return (np.cos(beta) * I + r * np.sin(beta) * op) / sqrt(2)

    meter = [
        (np.cos(alpha / 2) * I + s * 1j * np.sin(alpha / 2) * Y) @ plus for s in (1, -1)
    ]
    out = []
    for a, ab, ac, f in signs:
        b, c = a * ab, a * ac
        y = [kron(E(b) @ E(a) @ w, E(c) @ w) for w in meter]
        out.append(np.linalg.norm(y[0] + f * y[1]) ** 2 / 4)
    same(sum(out), 1)
    return np.array(out)


def links(k):
    return np.r_[
        sqrt(k), sqrt(2 - k), 2.0, np.sqrt(np.arange(1, L + 1) * np.arange(L, 0, -1))
    ]


def radial(k):
    ell = links(k)
    return np.diag(ell, 1) + np.diag(ell, -1)


def lift(H, seq, x, k):
    # Isometry from reduced chain to the physical graph, for payload x.
    n = H.shape[0] // d
    loop = H.tolil()
    loop[0:d, d : 2 * d] = 0
    loop[d : 2 * d, 0:d] = 0
    loop = loop.tocsr()
    v = np.zeros((n, d), complex)
    v[0] = x
    for j, g in enumerate(seq):
        v[j + 1] = g @ v[j]
    root = np.zeros((n, d), complex)
    root[0] = x
    o1 = (loop @ root.ravel()) / 2
    e = (loop @ o1 - 2 * root.ravel()) / sqrt(2 - k)
    o2 = (loop @ e - sqrt(2 - k) * o1) / sqrt(k)
    P = np.zeros((H.shape[0], L + 4), complex)
    P[:, :3] = np.stack([o2, e, o1], axis=1)
    for j, y in enumerate(v[: L + 1]):
        P[j * d : (j + 1) * d, 3 + j] = y
    same(adj(P) @ P, np.eye(L + 4))
    same(H @ P, P @ radial(k))
    return P


def run(label, alpha, beta, n):
    eta = np.sin(alpha)
    t = np.sin(2 * beta)
    k = eta**2 * t**2 * (1 + n[2] ** 2)
    seq, terms, V = gates(alpha, beta, n)
    h, base = graph(seq, terms, V)
    same((h - h.getH()).nnz, 0)
    h2 = h @ h
    same((h2[:d, :d]).toarray(), (L + 4) * Id)
    same((h2[:d] @ h2[:, :d]).toarray(), (3 * L**2 + 6 * L + 24 - 4 * k) * Id)
    base4 = np.sum((base @ base) ** 2)
    tr4 = np.vdot(h2.data, h2.data).real / d
    same((base4 - tr4) / 16, k)
    P = lift(h, seq, start, k)
    expected = conditional_joints(alpha, beta, n)
    same(expected, probs(tail(seq, start)))
    first, copy, fresh, coherence = expected @ signs
    cov = fresh - first**2
    same(
        [first, copy, cov, coherence],
        [np.cos(alpha) * t * n[0], t * t, (eta * t * n[2]) ** 2, np.cos(alpha) ** 2],
    )
    same(cov + (1 - coherence) * copy, k)
    print(
        f"{label:10s} copy={copy:.6f} covariance={cov:.6f} C={coherence:.6f} k={k:.6f} dim_archive={archive(seq)}"
    )
    spectrum(alpha, beta, n, k, terms, V)
    E, U = np.linalg.eigh(radial(k))
    for j in range(len(E)):
        psi = P @ U[:, j]
        same(h @ psi, E[j] * psi)
        amps = psi.reshape(-1, d)
        p = np.sum(abs(amps) ** 2, axis=1)
        far = p[L + 3] + p[L + 6]
        e2 = L * p[L - 1] / p[L]
        same(e2, E[j] ** 2)
        same(2 - (e2 - 2) ** 2 * far / (4 * p[0]), k)
        if j == 10:
            print(
                f"  stationary E={E[j]:.6f} root={p[0]:.6f} far={far:.6f} penultimate={p[L - 1]:.6f} last={p[L]:.6f} ready={sum(p[7 : L + 1]):.6f}"
            )
            same(probs(amps[7]), expected)
    f = np.zeros(h.shape[0], complex)
    f[:d] = start
    # Project the root payload onto the slowest positive/negative pair.
    slow = P @ U[:, 7:9]
    coeff = adj(slow) @ f
    same(abs(coeff[0]), abs(coeff[1]))
    assert abs(coeff[0]) > 1e-8
    initial = slow @ (coeff / np.linalg.norm(coeff))
    deadline = pi / (2 * E[8])
    endpoint = expm_multiply((-1j * deadline) * h, initial, traceA=0.0)
    same(np.vdot(initial, endpoint), 0.0)
    print(f"  slowest pair first orthogonality time={deadline:.8f}")
    for time in [1.8, 4.75]:
        psi = expm_multiply((-1j * time) * h, f, traceA=0.0)
        a = U @ (U[3] * np.exp(-1j * E * time))
        same(P @ a, psi)
        amps = psi.reshape(-1, d)
        r = sum(np.vdot(x, x).real for x in amps[7 : L + 1])
        same(r, np.sum(abs(a[10:]) ** 2))
        for x in amps[7 : L + 1]:
            same(probs(x), expected)
        print(f"  time={time:.2f} ready={r:.8f}")
    return seq


def extra_axes(seq):
    y = []
    for axis in (Y, Z):
        alt = seq.copy()
        alt[5] = rot(on({S: axis, F: Y}), -pi / 4)
        y.append(probs(tail(alt, start)) @ (signs[:, 0] * signs[:, 2] * signs[:, 3]))
    return y


def contrast(alpha, beta, n):
    base = conditional_joints(alpha, beta, n)
    m, A1, fresh, chi = base @ signs
    B1 = fresh - m * m
    tau = np.sin(2 * beta)
    eta = np.sin(alpha)
    seq = gates(alpha, beta, n)[0]
    y, z = extra_axes(seq)
    same(y, -tau * eta * np.cos(alpha) * n[1])
    same(z, tau * eta * n[2])
    same(z**2, B1)
    same(y**2, chi * (A1 * (1 - chi) - B1) - (1 - chi) * m * m)
    for ysign, zsign in product((-1, 1), repeat=2):
        ns = [n[0], ysign * n[1], zsign * n[2]]
        other = gates(alpha, beta, ns)[0]
        same(base, probs(tail(other, start)))
        same(extra_axes(other), [ysign * y, zsign * z])
    return y, z


def tree(a, b):
    # Compare two devices without the two squares.
    A = graph(a, [], None)[0]
    B = graph(b, [], None)[0]
    s = t = Id
    shifts = [Id]
    for u, v in zip(a, b):
        s, t = u @ s, v @ t
        shifts.append(t @ adj(s))
    G = sp.block_diag(shifts, format="csr")
    err = B @ G - G @ A
    same(np.linalg.norm(err.data), 0.0)
    f = np.zeros(A.shape[0], complex)
    f[:d] = start
    for t in [0.5, 1.8, 4.75]:
        x = expm_multiply((-1j * t) * A, f, traceA=0.0)
        y = expm_multiply((-1j * t) * B, f, traceA=0.0)
        same(y, G @ x)
        same(
            np.linalg.norm(x.reshape(-1, d), axis=1),
            np.linalg.norm(y.reshape(-1, d), axis=1),
        )
    print("Open path unitary equivalence and clock blindness passed.")


def axes():
    rng = np.random.default_rng(100056)
    for _ in range(12):
        v = rng.standard_normal(3)
        n = v / np.linalg.norm(v)
        alpha = rng.uniform(0.1, 1.4)
        beta = rng.uniform(0.05, pi / 4)
        contrast(alpha, beta, n)
    n = [2 / 3, -1 / 3, 2 / 3]
    y, z = contrast(np.arcsin(0.6), 0.54, n)
    print(f"Tilted analyzer correlations Y={y:.8f} Z={z:.8f}")
    y, z = contrast(np.arcsin(0.6), pi / 4, [0, 1, 0])
    print(f"Y basis analyzer correlations Y={y:.8f} Z={z:.8f}")
    # Fault injection. Rotate one reader and verify no shared stable pointer.
    n = [0, 0, 1]
    seq = gates(np.arcsin(0.6), pi / 4, n)[0]
    seq[2] = rot(on({M: X, B: Y}), -pi / 4)
    p = probs(tail(seq, start))
    m, A1, pair, chi = p @ signs
    same(A1, 0)
    same(pair, 0.36)
    assert abs(A1 * (1 - chi) + pair - m * m - 0.72) > 0.3
    print("Opposing reader axes violate the common-record identity.")


def powers(v, N):
    """Integer forward recurrence for reduced matrix powers, k=v/25."""
    edge = [v, 50 - v, 100] + [25 * j * (L + 1 - j) for j in range(1, L + 1)]
    a = [0] * (L + 4)
    a[3] = 1
    rows = [a]
    for _ in range(N):
        b = [0] * len(a)
        for j, w in enumerate(edge):
            b[j + 1] += a[j] * (25 if j >= 3 else w)
            b[j] += a[j + 1] * (w if j >= 3 else 25)
        rows.append(b)
        a = b
    return rows


def enclosure(rows, t, N):
    """Rational bounds on ready probability after stripping powers of -i."""
    a, b = t.numerator, t.denominator
    P = [0] * (L + 4)
    a_pow = 1
    den = 1
    for m in range(1, N + 1):
        factor = 25 * b * m
        den *= factor
        a_pow *= a
        for j in range(10, L + 4):
            s = 1 if (m - j + 3) % 4 == 0 else -1
            P[j] = P[j] * factor + s * rows[m][j] * a_pow
    count = 0
    w = 1
    for j in range(1, L + 1):
        w *= j * (L + 1 - j)
        if j >= 7:
            count += w * P[j + 3] ** 2
    truncated = Q(count, den**2)
    eps = (13 * t) ** (N + 1) / factorial(N + 1)
    assert 0 < eps < 1
    return truncated - 3 * eps, truncated + 3 * eps


def bounds():
    for v, lower in [(9, 623261), (18, 762549)]:
        rows = powers(v, 256)
        grid = [Q(j, 250) for j in range(400, 501)]
        low = min(enclosure(rows, t, 160)[0] for t in grid)
        assert low > Q(809, 1000)
        bound = low - 4 * Q(1, 500)
        assert bound > Q(80, 100)
        t = Q(19, 4)
        a, b = enclosure(rows, t, 256)
        assert Q(lower, 10**6) < a <= b < Q(lower + 1, 10**6)
        assert (
            b + Q(8, 1000) < Q(632, 1000) if v == 9 else a - Q(8, 1000) > Q(754, 1000)
        )
        p = expm_multiply(-1j * float(t) * radial(v / 25), np.eye(16)[:, 3])
        same(np.linalg.norm(p[10:]) ** 2, float(a))
        print(
            f"k={v}/25 certified ready probability >0.80 throughout [1.6,2.0], "
            f"at 4.75 in ({lower / 1e6:.6f},{(lower + 1) / 1e6:.6f})."
        )


def spectrum(alpha, beta, n, k, terms, V):
    # The line is gauged flat. Each square preserves Z_S and Y_A.
    # Four sectors, each leaving M as active qubit and 16 spectators.
    d0 = n[0] * X + n[1] * Y + n[2] * Z
    ell = np.linalg.eigvalsh(radial(k))
    target = np.repeat(np.sort(np.r_[ell, 0.0, sqrt(2), -sqrt(2)]), 2)
    for s, a in product((1, -1), repeat=2):
        src = np.array([1.0, 0.0]) if s == 1 else np.array([0.0, 1.0])
        aux = np.array([1.0, 1j * a]) / sqrt(2)
        sector = kron(
            src[:, None],
            I,
            zero[:, None],
            aux[:, None],
            zero[:, None],
            zero[:, None],
            zero[:, None],
        )
        unit = lambda x, t: np.cos(t) * I + 1j * np.sin(t) * x
        p = [unit(X, alpha), unit(s * Y, alpha)]
        q = unit(a * d0, -2 * beta)
        for op, u in zip([*terms, V], [*p, q]):
            same(op @ sector, sector @ u)
        block = graph([I] * L, p, q)[0].toarray()
        same(np.linalg.eigvalsh(block), target)
    print(
        f"  spectrum radius={ell[-1]:.10f} least_nonzero_abs={ell[8]:.10f} ratio={ell[-1] / ell[8]:.6f}"
    )


def window():
    ratios = []
    for k in np.linspace(0.00001, 1.99999, 501):
        values = np.linalg.eigvalsh(radial(k))
        ratios.append(values[-1] / values[8])
        T = radial(k)[4:, 4:]
        for index in (8, 15):
            t = values[index] ** 2
            z = t * np.linalg.inv(t * np.eye(L) - T @ T)[0, 0]
            residual = t - 4 - 4 * (2 - k) / (t - 2) - L * z
            # Top pole lies close to the end of the interval.
            assert abs(residual) < 5e-8
    assert np.all(np.diff(ratios) < 0)
    print("Full spectra in four sectors and ratio order across 501 k values passed.")


def geometry():
    # Repeat spectral formula for several families of calibration squares.
    rng = np.random.default_rng(100077)
    pauli = lambda a: a[0] * X + a[1] * Y + a[2] * Z
    unit = lambda x, t: np.cos(t) * I + 1j * np.sin(t) * x
    beta = 0.47
    tau = np.sin(2 * beta)
    for count in (1, 2, 3, 5):
        for _ in range(4):
            axes = rng.standard_normal((count, 3))
            axes /= np.linalg.norm(axes, axis=1, keepdims=True)
            angles = rng.uniform(0.15, 1.3, count)
            n = rng.standard_normal(3)
            n /= np.linalg.norm(n)
            G = (axes.T * np.sin(angles) ** 2) @ axes
            k = tau**2 * (np.trace(G) - n @ G @ n)
            p = [unit(pauli(a), t) for a, t in zip(axes, angles)]
            q = unit(pauli(n), -2 * beta)
            h, base = graph([I] * L, p, q)
            eig = np.linalg.eigvalsh(h.toarray())
            ell = links(1)
            ell[:3] = [sqrt(2 * k / count), sqrt(2 * (1 - k / count)), sqrt(2 * count)]
            red = np.linalg.eigvalsh(np.diag(ell, 1) + np.diag(ell, -1))
            obs = np.r_[red, np.tile([-sqrt(2), 0.0, sqrt(2)], count - 1)]
            same(eig, np.repeat(np.sort(obs), 2))
            same((np.sum((base @ base) ** 2) - np.sum(eig**4) / 2) / 16, k)
            values = np.linalg.eigvalsh(G)
            assert k <= tau**2 * (np.trace(G) - values[0]) + 1e-12
    for j, axes in [(2, [[1, 0, 0], [0, 1, 0]]), (0, [[0, 0, 1], [0, 1, 0]])]:
        G = np.array(axes).T @ np.array(axes)
        same(abs(np.linalg.eigh(G)[1][:, 0]), np.eye(3)[j])
    print("One to five calibration squares and reversed reference passed.")


def oblique():
    rng = np.random.default_rng(100144)
    ops = np.array([X, Y, Z])
    spin = lambda p: np.einsum("i,ijk->jk", p, ops)
    for _ in range(32):
        p, a = rng.normal(size=(2, 3))
        p /= np.linalg.norm(p)
        a /= np.linalg.norm(a)
        alpha = rng.uniform(0.15, 1.25)
        G = rng.uniform(0.1, 1.0) * np.outer(a, a) + rng.uniform(0.1, 1.0) * np.outer(
            p, p
        )
        n = np.linalg.eigh(G)[1][:, 0]
        d = np.cross(p, a)
        same(abs(n @ d), np.linalg.norm(d))

        def arm(s, p=p, a=a, alpha=alpha):
            w = np.cos(alpha / 2) * I + 1j * s * np.sin(alpha / 2) * spin(a)
            return w @ ((I + spin(p)) / 2) @ adj(w)

        same(arm(1) - arm(-1), np.sin(alpha) * spin(d))
    print("Oblique blank and write axes selected the maximum-contrast direction.")


def above(k, x):
    # LDL^T inertia of xI - J via signs of exact leading determinants.
    weights2 = [k, 2 - k, Q(4)] + [Q(j * (L + 1 - j)) for j in range(1, L + 1)]
    det = [Q(1), x]
    for w in weights2:
        det.append(x * det[-1] - w * det[-2])
    assert all(det)
    return sum(a * b < 0 for a, b in pairwise(det))


def budget():
    lo, hi = Q(5164911, 10000000), Q(5164912, 10000000)
    small, big = Q(400002820, 10**9), Q(400002835, 10**9)
    assert (above(lo, small), above(lo, 30 * small)) == (7, 1)
    assert (above(hi, big), above(hi, 30 * big)) == (8, 0)
    assert (
        (2 * Q(697794, 10**6) - 1) ** 2
        < lo - Q(9, 25)
        < hi - Q(9, 25)
        < (2 * Q(697795, 10**6) - 1) ** 2
    )
    print(
        "Ratio budget 30 certified: threshold k in (0.5164911,0.5164912), "
        "worst permitted source guessing in (0.697794,0.697795)."
    )


def reader_checks():
    """Tests independent of the cursor occupancy calculation."""
    # Storage is diagonal, has no repeated phases and comparison is reversible.
    output = (basis @ Fstorage @ basis)[:16, :16]
    vals = np.diag(output)
    same(output, np.diag(vals))
    assert min(abs(x - y) for j, x in enumerate(vals) for y in vals[:j]) > 1e-8
    same(compare @ compare, Id)
    for beta in (0.1, 0.53, pi / 4):
        for bias in (-1.0, -0.36, 0.0, 0.5, 1.0):
            initial = (I + bias * Z) / 2
            a = np.cos(beta) * I - 1j * np.sin(beta) * Y
            diff = a @ initial @ adj(a) - adj(a) @ initial @ a
            same(np.linalg.norm(diff, ord="nuc") / 2, abs(bias) * np.sin(2 * beta))
    # Relative to meter Pauli coefficients, one reader leaves a line
    # of nonconstant local observables. Two perpendicular contacts leave none.
    cols = []
    for axis in (Z, X):
        interaction = kron(axis, Y)
        acts = [kron(P, I) for P in (X, Y, Z)]
        cols.append(
            np.column_stack([(u @ interaction - interaction @ u).ravel() for u in acts])
        )
    assert np.linalg.matrix_rank(cols[0]) == 2
    assert np.linalg.matrix_rank(np.vstack(cols)) == 3
    print("Storage phases, mixed-reader distinguishability and preserved axes passed.")


def main():
    alpha = np.arcsin(0.6)
    a = run("Z", alpha, pi / 4, [0, 0, 1])
    b = run("Y", alpha, pi / 4, [0, 1, 0])
    run("tilted", alpha, 0.54, [2 / 3, -1 / 3, 2 / 3])
    assert archive(a) == archive(b) == 8
    assert archive(gates(alpha, 0.54, [2 / 3, -1 / 3, 2 / 3])[0]) == 32
    tree(a, b)
    axes()
    bounds()
    window()
    geometry()
    oblique()
    budget()
    reader_checks()
    print("Archive capacity, graph moments, eigenstates and time evolution passed.")


if __name__ == "__main__":
    main()
