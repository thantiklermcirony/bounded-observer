"""R399. Synthetic tracial messages, clock ratios and two-way spin transport."""
from itertools import product
from math import log
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply


def word_checks(n=7):
    """Enumerate Pauli words surviving the zero-curvature tests."""
    words = list(product("IXYZ", repeat=n))
    edges = {("I",) * j + ("Y", "X") + ("I",) * (n - j - 2)
             for j in range(n - 1)}
    survivors = set()
    for p in words[1:]:
        x = [a in "YZ" for a in p]  # anticommutes with X
        y = [a in "XZ" for a in p]
        if not y[0] and not x[-1] and x[:-1] == y[1:]:
            survivors.add(p)
        # Every omitted nonidentity word contributes to the slope residual.
        if p not in edges:
            assert sum(x) + sum(y) >= 1
    short = {p for p in survivors if sum(a != "I" for a in p) <= 2}
    assert len(survivors) == 2 ** (n - 1) - 1 and short == edges
    print(f"Pauli words n={n}: {len(words)-1} nonscalar, "
          f"{len(survivors)} pass zero tests, {len(short)} also at most two-body")


def generator(b):
    return diags([-b, b], [-1, 1], format="csr")


def determinant(a):
    return a[0, 0] * a[1, 1] - a[1, 0] * a[0, 1]


def dense_checks():
    """Full Hilbert space. Includes negative bonds and a nonlocal rival."""
    n = 6
    x = np.array([[0, 1], [1, 0]], complex)
    z = np.diag([1., -1.])
    y = 1j * x @ z

    def site(a, j):
        return np.kron(np.kron(np.eye(2**j), a), np.eye(2**(n-1-j)))

    X, Y, Z = [[site(a, j) for j in range(n)] for a in (x, y, z)]
    B = [Y[j] @ X[j+1] for j in range(n-1)]
    b = np.array([1., -0.9, 1.25, -1.15, 0.8])
    H = sum(a * p / 2 for a, p in zip(b, B))
    signs = X + Y
    forbidden = [Y[0], X[-1]] + [X[j] @ Y[j+1] for j in range(n-1)]
    rival = Y[0] @ Z[1] @ Z[2] @ Z[3] @ Z[4] @ X[5] / 2

    def inner(a, c):
        return np.vdot(a, c).real / 2**n

    def infer(h):
        def speed(a):
            return -1j * (h @ a - a @ h)

        def curvature(a):
            v = speed(a)
            return inner(v, v)

        left = np.array([-inner(Z[j] @ X[j+1], speed(X[j])) for j in range(n-1)])
        right = np.array([inner(Y[j] @ Z[j+1], speed(Y[j+1])) for j in range(n-1)])
        assert np.allclose(left, right, atol=1e-12, rtol=0)
        residual = sum(map(curvature, signs)) - 2 * (left @ left)
        rem = h - sum(a * p / 2 for a, p in zip(left, B))
        assert 4 * inner(rem, rem) <= residual + 1e-12
        return left, residual, sum(map(curvature, forbidden)), list(map(curvature, signs))

    slopes, err, zero, _ = infer(H)
    assert np.allclose(slopes, b) and abs(err) + zero < 1e-12
    u, e, f, k = infer(rival)
    assert np.allclose(u, 0) and e == 10 and f == 0
    assert k == infer(sum(B) / 2)[3]
    noisy = H + 0.035 * (Z[1] @ X[4]) + 0.07 * rival + 0.02 * X[5]
    noisy_slopes, noise, *_ = infer(noisy)
    assert np.allclose(noisy_slopes, b)
    d = 2**n
    A = generator(b).toarray()
    count = 0
    for time in [0.15, 0.5, 1., 2.1, 3.4]:
        U = expm(-1j * time * H)
        V = expm(time * A)
        W = expm(-1j * time * rival)
        N = expm(-1j * time * noisy)
        for j, k in ((0, n-2), (n-2, 0)):
            sign = U @ B[j] @ U.conj().T
            bias = inner(B[k], sign)
            assert abs(bias - determinant(V[k:k+2, j:j+2])) < 1e-11
            a = W @ B[j] @ W.conj().T
            diff = N @ B[j] @ N.conj().T - sign
            assert np.sqrt(inner(diff, diff)) <= time*np.sqrt(noise) + 1e-12

            def best(op):
                # Reduced difference divided by two for equal prior states.
                m, axis = (d//4, 0) if k else (4, 1)
                mat = op.reshape(m, d//m, m, d//m)
                red = np.trace(mat, axis1=axis, axis2=axis+2) / d
                return np.abs(np.linalg.eigvalsh(red)).sum()

            assert best(a) < 1e-12
            assert abs(bias) <= best(sign) + 1e-12
            assert best(sign) <= np.exp(log_bound(np.abs(b[1:-1]), time)) + 1e-12
            count += 1
    print(f"Dense n={n}: {count} directional checks, slopes and residual pass, "
          "matched-curvature rival has zero received bias")


def log_bound(b, time):
    """Minimum log bias bound over the bonds in the gap, with time > 0."""
    if 2*time >= (1/b).sum():
        return 0.
    g = brentq(lambda x: 2*time - (1/np.hypot(b, x)).sum(),
               0., len(b)/time)
    return 2*g*time - np.arcsinh(g/b).sum()


def packet(s, v, p, w, right):
    t = (s - s[p]) / w
    u = np.column_stack([np.maximum(0., 1 - (t-z)**2)**5 for z in (-1, 1)])
    u /= np.sqrt(w * v[:, None])
    if right:
        u[1::2] *= -1
    u /= np.linalg.norm(u, axis=0)
    assert np.allclose(u.T @ u, np.eye(2))
    assert not u[0].any() and not u[-1].any()
    return u


def peak(A, evolved, target):
    """Offset of a local maximum near the predicted inspection, for comparison."""
    def derivative(t):
        M = expm_multiply(t*A, evolved)
        a, b = target.T @ M, target.T @ (A @ M)
        return (a[0, 0]*b[1, 1] + b[0, 0]*a[1, 1]
                - a[0, 1]*b[1, 0] - b[0, 1]*a[1, 0])

    assert derivative(-2) > 0 and derivative(2) < 0
    dt = brentq(derivative, -2., 2.)
    assert derivative(dt - 1e-4) > 0 and derivative(dt + 1e-4) < 0
    return dt


def transit(n, slope, pairs):
    j = np.arange(n)
    b = 1 + slope * (j[:-1] + .5) / n
    rates = 1 + .22 * np.sin(2*np.pi*j/n) + .13*j/n
    # Synthetic local slopes. Conversion to the first clock uses no flight data.
    L, R = b / rates[:-1], b / rates[1:]
    relative = np.r_[1., np.cumprod(L / R)]
    inferred = L * relative[:-1]
    assert np.max(np.abs(relative - rates)) < 1e-10
    assert np.max(np.abs(inferred - b)) < 1e-10
    times = np.r_[0., np.cumsum(.5 / inferred)]
    # Analytic profile for encoding. The inspection time uses only local slopes.
    s = n * np.log1p(slope*j/n)/(2*slope) if slope else j/2
    v = 2 * (1 + slope*j/n)
    w = .55 * np.sqrt(n)
    A = generator(b)
    pos = dict(A=n//5, B=n//2, C=4*n//5)
    assert abs((times[pos["C"]] - times[pos["A"]])
               - (times[pos["B"]] - times[pos["A"]])
               - (times[pos["C"]] - times[pos["B"]])) < 1e-10
    for name in pairs:
        p, q = map(pos.get, name)
        T = times[q] - times[p]
        assert abs(T - (s[q] - s[p])) < 1/n
        plus, minus = packet(s, v, p, w, True), packet(s, v, q, w, False)
        inputs = np.column_stack([plus, minus])
        targets = [packet(s, v, q, w, True), packet(s, v, p, w, False)]
        last = np.nonzero(np.any(plus, axis=1))[0][-1]
        first = np.nonzero(np.any(minus, axis=1))[0][0]
        assert last < first
        gap = b[last:first]
        early = log_bound(gap, .75 * (.5 / gap).sum()) / log(10)
        evolved = expm_multiply(T*A, inputs)
        assert np.allclose(evolved.T @ evolved, np.eye(4), atol=1e-9, rtol=0)
        # Staggering reverses the skew generator. Even the two overlap
        # matrices, before taking determinants, must be transposes.
        assert np.max(np.abs(targets[0].T @ evolved[:, :2]
                             - evolved[:, 2:].T @ targets[1])) < 1e-9
        hits, offsets = [], []
        for i, target in enumerate(targets):
            out = evolved[:, 2*i:2*i+2]
            hit = (1 + determinant(target.T @ out)) / 2
            assert .9 < hit <= 1 + 1e-10
            hits.append(hit)
            offsets.append(peak(A, out, target))
        print(f"{n:4d} {slope:.2f} {name} {T:10.5f} {hits[0]:.7f} {hits[1]:.7f} "
              f"{sum(hits)-1:.7f} {offsets[0]:+.4f} {offsets[1]:+.4f} {early:7.2f}")


if __name__ == "__main__":
    np.random.seed(399)
    word_checks()
    dense_checks()
    print("   n ramp pair  T(cal)    P(->)     P(<-)   both>=   dt(->)  dt(<-) log10UB")
    transit(640, 0., ["AC"])
    transit(640, .64, ["AC"])
    transit(1600, .64, ["AB", "BC", "AC"])
    transit(3840, .64, ["AC"])
