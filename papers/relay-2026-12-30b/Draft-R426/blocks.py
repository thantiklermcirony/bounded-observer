"""R426. Synthetic rank-block counts and a direct static Hamiltonian check."""

from fractions import Fraction as F
from math import comb, log, pi, sqrt
import numpy as np


def row(n):
    return [comb(n, i) for i in range(n + 1)]


def get(entries, i):
    return entries[i] if 0 <= i < len(entries) else 0


def cells(m, D):
    """Generate exact source, across and short counts by suffix sums."""
    a, b = m - D + 1, m + D - 1
    far, near, side, total = map(row, (a, b, m, 2 * m))
    for t in range(2 * m + 1):
        w0 = w1 = 0
        for j in range(m, -1, -1):
            w0 += get(far, j + 1) * get(near, t - j)
            w1 += get(far, j + 1) * get(near, t - j - 1)
            l = t - j
            if 0 <= l <= m:
                yield (j, l, side[j] * side[l], w0, w1,
                       get(total, t + 1) - w0, total[t] - w1)


def capacities(m, D):
    pair = unrestricted = 0
    for _, _, source, w0, w1, _, _ in cells(m, D):
        pair += min(source, w0)
        unrestricted += min(source, w0 + w1)
    return F(pair, 4**m), F(unrestricted, 4**m)


def labels(m, D, j, l):
    """Bit zero of the register is position -m. Flag is fixed by rank."""
    center = 1 << m
    words = [s for s in range(1 << (2*m + 1)) if s.bit_count() == j + l + 1]
    launch = []
    groups = {(e, crossing): [] for e in (0, 1) for crossing in (0, 1)}
    for i, word in enumerate(words):
        occ = int(bool(word & center))
        ordered = [k - m for k in range(2*m, -1, -1) if word & (1 << k)]
        crossing = int(ordered[j] >= D)
        groups[occ, crossing].append(i)
        if ordered[j] == 0:
            launch.append(i)
    return words, launch, groups


def enumeration():
    checks = 0
    for m in range(1, 6):
        for D in range(1, m + 1):
            for j, l, source, w0, w1, v0, v1 in cells(m, D):
                _, launch, groups = labels(m, D, j, l)
                assert len(launch) == source
                assert tuple(len(groups[i]) for i in ((0, 1), (1, 1), (0, 0), (1, 0))) == (
                    w0, w1, v0, v1)
                assert set(launch) <= set(groups[1, 0])
                checks += 1
    print("Exact sector counts checked by listing marked words:", checks)


def pair_dynamics():
    m, D = 4, 2
    g = 1 / sqrt(12)
    u = np.linspace(6 / 7, 8 / 7, 11)
    times = pi / (2 * g) * u
    signals = (-0.125, 0, 0.125, 0.875, 1, 1.125)
    observed = np.zeros((len(signals), len(times)))
    for j, l, *_ in cells(m, D):
        words, launch, groups = labels(m, D, j, l)
        H = np.zeros((len(words), len(words)))
        for origin, dest in zip(launch, groups[0, 1]):
            H[origin, dest] = H[dest, origin] = g
        n0 = np.diag([(s >> m) & 1 for s in words])
        lit = groups[0, 1] + groups[1, 1]
        for h, d in enumerate(signals):
            lam, V = np.linalg.eigh(H + d * n0)
            amps = np.einsum("ij,kj,jt->ikt", V[lit], V[launch],
                             np.exp(-1j * np.outer(lam, times)))
            observed[h] += np.sum(abs(amps)**2, axis=(0, 1)) / 4**m
    pair, _ = capacities(m, D)
    for d, actual in zip(signals, observed):
        rho = sqrt(1 + 3 * d**2)
        want = float(pair) * np.sin(pi * u * rho / 2)**2 / rho**2
        assert np.max(abs(actual - want)) < 1e-11
    print("Static pair, m=4 D=2: %d signal-time comparisons, discrepancy < 1e-11" %
          observed.size)
    for lo, hi, center, radius in ((64, 67, 1, F(17, 100)), (211, 307, 2, F(51, 100))):
        assert (center - radius)**2 <= F(6, 7)**2 * F(lo, 64)
        assert (center + radius)**2 >= F(8, 7)**2 * F(hi, 64)
    low = F(64, 67) * (1 - (F(17, 100) * F(11, 7))**2)
    high = F(64, 211) * (F(51, 100) * F(11, 7))**2
    assert low > F(88, 100) and high < F(20, 100)
    print("Rational transfer bounds, rounded for display: low %.6f, high %.6f" %
          (float(low), float(high)))


def embedded_clock():
    """Check a legal injection and a logical clock against the marked basis."""
    m, D, n = 4, 2, 5
    half = (n + 1) // 2
    for j, l, s, w0, w1, v0, v1 in cells(m, D):
        if min(w0, w1, v0) >= half and v1 - s >= half - 1:
            break
    else:
        raise AssertionError("no embedding found")
    words, launch, groups = labels(m, D, j, l)
    groups[1, 0] = [launch[0]] + sorted(set(groups[1, 0]) - set(launch))
    indices = [groups[occ, k >= half][k % half]
               for occ in (1, 0) for k in range(n + 1)]
    assert len(set(indices)) == len(indices) and indices[0] == launch[0]
    assert set(indices[1:]).isdisjoint(launch)
    c = 0.001
    eye = np.eye(n + 1)
    hops = np.array([sqrt(k * (n + 1 - k)) / n for k in range(1, n + 1)])
    L = np.diag(hops, 1) + np.diag(hops, -1)
    X = np.kron([[0, 1], [1, 0]], eye)
    Z = np.kron(np.diag([1, -1]), eye)
    drift = X - Z + c * np.kron(np.diag([1, -1]), L)
    H = np.zeros((len(words), len(words)))
    H[np.ix_(indices, indices)] = drift
    occ = np.diag([(word >> m) & 1 for word in words])
    lit = groups[0, 1] + groups[1, 1]
    times = (2.3 * n / c) * np.linspace(0.75, 1, 9)
    checks = 0
    for d in (-0.125, 0, 0.125, 0.875, 1, 1.125):
        def prob(mat, initial, out):
            lam, V = np.linalg.eigh(mat)
            states = V[out] @ (V[initial, :, None] * np.exp(-1j * np.outer(lam, times)))
            return np.sum(abs(states)**2, axis=0)

        got = prob(H + 2*d*occ, launch[0], lit)
        want = prob(drift + d*Z, 0, [k for k in range(2*n+2) if k % (n+1) >= half])
        assert max(abs(got - want)) < 1e-9
        checks += len(times)
    print("Embedded clock n=5, m=4 D=2: %d comparisons, discrepancy < 1e-9" % checks)


if __name__ == "__main__":
    enumeration()
    pair_dynamics()
    embedded_clock()
    print("Equal half density. Columns give pair fraction / all-unitary ceiling.")
    print("D nearest to 0.6, 1, 1.4 times sqrt(m log(m)/2), respectively.")
    for m in (16, 32, 64, 128, 256, 512):
        line = []
        for scale in (0.6, 1, 1.4):
            D = round(scale * sqrt(m * log(m) / 2))
            f, upper = capacities(m, D)
            assert 0 <= f <= upper <= 1
            if (m, D) == (512, 40):
                assert F(37, 100) < f < F(38, 100)
                assert F(31, 50) * (1 - f*F(88, 100)) < F(44, 100)
                assert F(19, 50) + F(31, 50)*f/5 < F(44, 100)
            line.append("%2d: %.6f / %.6f" % (D, float(f), float(upper)))
        print("%3d  " % m + "    ".join(line))
