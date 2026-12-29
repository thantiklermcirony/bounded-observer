"""R394 source-side synthetic checks. Run with Python 3 and NumPy."""
from itertools import combinations, product
from math import comb, cos, factorial, log, sin, sqrt
import numpy as np

rng = np.random.default_rng(394)
I = np.eye(2, dtype=complex)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1]).astype(complex)
G, u, theta = 0.7, 1.0, 0.15


def word(n, sites, kinds):
    a = [I] * n
    for i, v in zip(sites, kinds):
        a[i] = v
    p = np.array([[1.]])
    for v in a:
        p = np.kron(p, v)
    return p


def evolve(a, t):
    w, v = np.linalg.eigh(a)
    return (v * np.exp(-1j * t * w)) @ v.conj().T


def sq(a, rho):
    return np.trace(rho @ a.conj().T @ a).real


def meter(h, p, rho, t, direct=False):
    m = (evolve(h + u * p, t) + evolve(h - u * p, t)) / 2
    d = evolve(h, t).conj().T @ m - cos(u * t) * np.eye(len(h))
    if direct:
        eye = np.eye(len(h))
        joint = np.kron(h, np.eye(4))
        joint += u * (np.kron((eye + p) / 2, np.kron(X, I))
                      + np.kron((eye - p) / 2, np.kron(I, X)))
        block = evolve(joint, t)[3::4, 0::4]
        assert np.linalg.norm(block + evolve(h, t) @ d / 2) < 2e-12
    return sq(d, rho) / 4


def test_meters():
    ratios = []
    for k in [2, 3]:
        n, v, J = 4, 3, 1.3
        L = J + G
        tmax = 1 / (4 * (2 * L + 2 * L * sqrt(k * (2 * k - 1)) + u))
        a0 = -G * sum(word(n, [i], [Y]) for i in range(v))
        rho = np.eye(2**n) / 2**n
        for run in range(4):
            a = a0.copy()
            s = 0
            for q in range(1, k + 1):
                for sites in combinations(range(n), q):
                    kinds = [rng.choice([X, Y, Z]) for i in sites]
                    c = rng.uniform(-0.05, 0.05)
                    a += c * word(n, sites, kinds)
                    s += sum(i < v for i in sites) * c**2
            total = 0
            for i, kind in product(range(v), [X, Y, Z]):
                p = word(n, [i], [kind])
                bias = G * word(n, [i], [Y])
                h = a + bias
                q = sq(h @ p - p @ h, rho)
                total += q
                assert meter(a0 + bias, p, rho, 0.91, True) < 1e-26
                for t in (tmax / 2, tmax):
                    prob = meter(h, p, rho, t, True)
                    if q > 1e-15:
                        ratios.append(144 * prob / (u**4 * t**6 * q))
                    else:
                        assert prob < 1e-26
            assert abs(total - 8 * s) < 1e-12
    assert min(ratios) >= 0.25 and max(ratios) <= 1.00001
    print("Tracial nonzero checks", len(ratios),
          "probability / cubic-amplitude prediction %.6f to %.6f" %
          (min(ratios), max(ratios)))
    print("Two-bit direct blocks, dark reference and Pauli sum rule passed")


def test_hidden():
    # Two visible, two hidden. Coherence within a degenerate hidden eigenspace.
    n, tmax = 4, 0.7
    sigma = np.diag([0.7, 0.1, 0.1, 0.1])
    rho = np.kron(np.eye(4) / 4, sigma)
    h = (-G * word(n, [1], [Y]) + 0.12 * word(n, [0, 2], [Z, Z])
         + 0.09 * word(n, [0, 1], [Y, X])
         + 0.15 * np.kron(np.kron(Y, I), np.kron(X, X) + np.kron(Y, Y)))
    p = word(n, [0], [X])
    b1 = 1j * (h @ p - p @ h)
    assert np.linalg.norm(h @ rho - rho @ h) < 1e-13
    w = sum(np.trace(rho @ word(n, [0, 1], [a, b]) @ b1)
            * word(n, [0, 1], [a, b]) for a, b in product([I, X, Y, Z], repeat=2))
    w /= sqrt(sq(w, rho))
    w1 = 1j * (h @ w - w @ h)
    w2 = 1j * (h @ w1 - w1 @ h)
    lhs = rhs = 0j
    nodes, weights = np.polynomial.legendre.leggauss(32)
    for x, weight in zip(nodes, weights):
        t = (x + 1) * tmax / 2
        f = t**2 * (tmax - t)**2
        df = 2 * t * (tmax - t) * (tmax - 2 * t)
        ddf = 2 * tmax**2 - 12 * tmax * t + 12 * t**2
        lhs += weight * u * f * sin(u * t) * np.trace(rho @ w.conj().T @ b1)
        a = b1 @ (df * w + f * w1) + p @ (
            (ddf + u**2 * f) * w + 2 * df * w1 + f * w2)
        free = evolve(h, t)
        test = free.conj().T @ a @ free
        d = free.conj().T @ (evolve(h + u * p, t) + evolve(h - u * p, t)) / 2
        d -= cos(u * t) * np.eye(16)
        rhs += weight * np.trace(rho @ test.conj().T @ d)
    assert abs(lhs - rhs) < 1e-12 and abs(lhs) > 1e-5
    print("Stationary hidden weak identity, two sides %.10f %.10f" %
          (lhs.real * tmax / 2, rhs.real * tmax / 2))


def e(n, negatives, k):
    return sum((-1)**j * comb(negatives, j) * comb(n - negatives, k - j)
               for j in range(k + 1))


def test_dense():
    t = 0.5
    print("Dense family with G=0.7, theta=0.15, u=1, t=0.5")
    print(" k    n    C/n      saving/n      p_mean * n^(k-1)")
    ref = log(np.cosh(G))
    for k, n in product([2, 3, 4], [16, 64, 256, 1024]):
        coeff = theta * factorial(k) / n**(k - 1)
        terms = [log(comb(n, j)) - n * log(2) + G * (n - 2*j)
                 - coeff * e(n, j, k) for j in range(n + 1)]
        price = np.logaddexp.reduce(terms) / n
        mean = 0
        for j in range(n):
            d = coeff * e(n - 1, j, k - 1)
            v = np.hypot(d, u)
            prob = ((cos(v*t) - cos(u*t) * cos(d*t))**2
                    + (d / v * sin(v*t) - cos(u*t) * sin(d*t))**2) / 4
            if n == 16:
                assert abs(meter(d * Y, X, I / 2, t, True) - prob) < 1e-13
            mean += (comb(n - 1, j) / 2**(n - 1)) * (2/3) * prob
        assert 0 < price < ref and mean > 0
        assert ref - price <= coeff * comb(n, k) * np.tanh(G)**k / n + 1e-12
        print("%2d %4d  %.7f   %.7f      %.9g" %
              (k, n, price, ref - price, mean * n**(k - 1)))


def test_paths():
    n = 8
    rows = np.array(list(product([-1, 1], repeat=n)))
    for k in [2, 3, 4]:
        coeff = theta * factorial(k) / n**(k - 1)
        values = np.array([coeff * e(n, j, k) for j in range(n + 1)])
        for _ in range(150):
            m, r = int(rng.integers(1, 8)), 2
            signs = rows.copy()
            touched = set()
            phi = np.zeros(len(rows))
            for t in rng.uniform(0, 1, m):
                chosen = rng.choice(n, r, replace=False)
                touched.update(chosen)
                phi -= t * values[(signs < 0).sum(axis=1)]
                signs[:, chosen] *= -1
                phi += t * values[(signs < 0).sum(axis=1)]
            inds = (rows[:, sorted(touched)] > 0) @ 2**np.arange(len(touched))
            z = np.exp(1j * rng.uniform(0, 2*np.pi, 2**len(touched)))[inds]
            q = 2 * m * coeff * comb(m*r, k)
            v = (2 * m * coeff)**2 * m*r * comb(n-1, k-1)
            assert abs(np.mean(z * phi)) <= q + 1e-13
            assert np.mean(phi**2) <= v + 1e-13
            assert abs(np.mean(z * np.expm1(1j * phi))) <= q + v/2 + 1e-13
    print("450 random path moment checks passed")


if __name__ == "__main__":
    test_meters()
    test_hidden()
    test_dense()
    test_paths()
