"""Numerical cross-checks for Cost.md. Requires Python and NumPy."""
from math import comb, e, exp, fsum, gcd, log, pi, sqrt
import numpy as np


def weights(k, flat=False):
    if flat:
        return np.full(k + 1, 1 / (k + 1))
    # Use integer division into floats so the denominator can exceed 2**1024.
    return np.array([comb(k, j) / (1 << k) for j in range(k + 1)])


def entropy(p):
    p = p[p > 1e-13]
    return -float(p @ np.log(p))


def von_neumann(rho):
    eig = np.linalg.eigvalsh(rho)
    assert min(eig) > -1e-12 and abs(sum(eig) - 1) < 1e-12
    return entropy(eig)


def sectors(k, q, flat):
    b = weights(k, flat)
    i = np.arange(k + 1)
    s = (i[:, None] + q * i).ravel()
    p = np.outer(b, b).ravel()
    return p, s


def block(k, q, flat):
    p, s = sectors(k, q, flat)
    rho = (s[:, None] == s) * np.sqrt(np.outer(p, p))
    assert abs(von_neumann(rho) - entropy(np.bincount(s, p))) < 1e-10
    return rho


def ensemble(d, ks, flat):
    matrices = []
    for q in range((d + 1) // 2, d):
        rho = np.ones((1, 1))
        for k in ks:
            rho = np.kron(rho, block(k, q, flat))
        matrices.append(rho)
    avg = np.mean(matrices, axis=0)
    s_avg = sum(map(von_neumann, matrices)) / len(matrices)
    chi = von_neumann(avg) - s_avg
    diagonal = entropy(np.diag(avg)) - s_avg
    copies = 2 * sum(ks)
    bound = copies / d if flat else 4 * pi**2 * copies / (3 * e * d**2)
    assert -1e-10 <= chi <= diagonal + 1e-10 <= bound + 2e-10
    return chi, diagonal, bound


def overlap(b, t):
    if t == 0:
        return 1.0
    if t >= len(b):
        return 0.0
    return float(np.sqrt(b[t:]) @ np.sqrt(b[:-t]))


def sectors_check(k, q, flat, h):
    p, s = sectors(k, q, flat)
    d = np.bincount(s, weights=p)
    roots = np.bincount(s, weights=np.sqrt(p))
    pairs = 1 + 2 * fsum(h[j * q] * h[j] for j in range(1, k // q + 1))
    assert abs(float(roots @ roots) - pairs) < 1e-10
    # Compute H(Z | s) directly using all positive probabilities.
    cond = float(p @ np.log(d[s] / p))
    assert cond <= log(pairs) + 1e-11
    if flat:
        assert cond <= log(1 + k // q) + 1e-11
    else:
        assert log(pairs) <= 2 * pi**2 * k / (3 * e * q**2) + 1e-11


def stripes(k, step, flat):
    if flat:
        use = np.arange(k + 1) < step
        lower = exp(-k / step)
    else:
        use = abs(2 * np.arange(k + 1) - k) < step
        lower = exp(-4 * k / step**2)
    g = float(weights(k, flat)[use].sum())
    assert g >= lower - 1e-14
    if k <= 12:
        # Direct matrix trace distance for the hard pair of ratios.
        a = block(k, step, flat)
        b = block(k, step + 1, flat)
        tv = 0.5 * sum(abs(np.linalg.eigvalsh(a - b)))
        assert tv <= sqrt(max(0, 1 - g**2)) + 1e-10


def moments(d, flat):
    k = 2 * d if flat else 2 * d**2
    b = weights(k, flat)
    h = [overlap(b, i) for i in range(d)]
    checked = 0
    for p in range(1, d):
        for q in range(1, d + 1 - p):
            if gcd(p, q) != 1:
                continue
            assert (h[p] * h[q])**2 > 0.25
            checked += 1
    return checked


def joint_input(d, k, m):
    # A nonfactorizing pure input over two blocks of different sizes.
    x, y, u, v = np.indices((k + 1, k + 1, m + 1, m + 1)).reshape(4, -1)
    p = 1.0 + ((3*x + 2*y + 5*u + v + 7*x*v) % 11)
    p /= np.sum(p)
    assert np.linalg.matrix_rank(p.reshape((k + 1)**2, -1)) > 1

    def labels(q):
        return (x + q*y) * ((q + 1)*m + 1) + u + q*v

    def state(q):
        s = labels(q)
        return np.sqrt(np.outer(p, p)) * (s[:, None] == s)

    for q in range((d + 1)//2, d):
        s = labels(q)
        assert np.bincount(s).max() <= (1 + k//q)*(1 + m//q)
        assert entropy(p) - entropy(np.bincount(s, p)) <= (k + m)/q + 1e-13
    step = d - 2
    cell = (x // step) * (1 + m//step) + u // step
    weights_by_cell = np.bincount(cell, p)
    chosen = cell == np.argmax(weights_by_cell)
    g = weights_by_cell.max()
    assert g >= exp(-(k + m)/step) - 1e-13
    for q in (step, step + 1):
        assert np.unique(labels(q)[chosen]).size == chosen.sum()
    tv = 0.5 * sum(abs(np.linalg.eigvalsh(state(step) - state(step + 1))))
    assert tv <= sqrt(max(0, 1 - g**2)) + 1e-10


def main():
    for flat in (False, True):
        family = "uniform occupation" if flat else "balanced product"
        for d, ks in [(4, [3, 4]), (6, [4]), (8, [6]), (10, [8])]:
            chi, diagonal, cap = ensemble(d, ks, flat)
            print(f"{family}, D={d}, blocks={ks}. "
                  f"Holevo {chi:.8f} <= diagonal deficit {diagonal:.8f} "
                  f"<= bound {cap:.8f} nats")
        n = 0
        for k in [*range(1, 65), 80, 100, 128, 160]:
            b = weights(k, flat)
            h = [overlap(b, i) for i in range(k + 1)]
            if flat:
                assert max(abs(v - (1 - t / (k + 1)))
                           for t, v in enumerate(h)) < 1e-13
            else:
                assert all(v <= exp(-t * t / (2 * k)) + 1e-14
                           for t, v in enumerate(h))
            for q in range(2, 22):
                sectors_check(k, q, flat, h)
                stripes(k, q, flat)
                n += 1
        m = sum(moments(d, flat) for d in range(4, 25))
        print(f"{family}. {n} sector and stripe checks, "
              f"240 trace distances, {m} true moments above 1/4.")
    for d in range(4, 9):
        for k, m in [(1, 2), (2, 3), (3, 4)]:
            joint_input(d, k, m)
    print("15 correlated two-block inputs passed sector, stripe and trace checks.")
    print("All comparisons passed. Finite checks illustrate the paper bounds.")


if __name__ == "__main__":
    main()
