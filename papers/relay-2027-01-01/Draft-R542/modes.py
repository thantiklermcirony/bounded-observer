"""Fourier repair checks. Python 3.11 or later. Standard library only."""

from cmath import exp
from collections import defaultdict
from fractions import Fraction
from math import atan, cos, pi, sqrt, tan


def close(x, y):
    assert abs(x - y) < 2e-10, (x, y)


def exact_groups(wrong, good, zero=True):
    n = len(wrong)
    groups = defaultdict(list)
    for m, e in enumerate(wrong):
        for j, g in enumerate(good):
            if e > g or (zero and e == g):
                groups[(j - m) % n, e - g].append(m)
    return groups


def spectrum_controls():
    # Two disjoint optimal groups. The weights certify the Cauchy upper bound.
    g = [0, 20, 60, 140, 300]
    groups = exact_groups([1, 21, 61, 142, 302], g)
    weights = [3, 3, 3, 2, 2]
    for group in groups.values():
        assert sum(Fraction(1, weights[i]) for i in group) <= 1
    chosen = [groups[0, 1], groups[0, 2]]
    assert sorted(i for group in chosen for i in group) == list(range(5))
    assert sum(len(group)**2 for group in chosen) == sum(weights) == 13

    # Degenerate energies. Cycle five size-three groups, each row used thrice.
    groups = exact_groups([4] * 5, [0, 0, 3, 3, 3])
    assert max(map(len, groups.values())) == 3
    chosen = [groups[k, 1] for k in range(5)]
    assert all(sum(i in group for group in chosen) == 3 for i in range(5))
    assert sum(Fraction(len(group)**2, 3) for group in chosen) == 15

    # A permutation can destroy the translation. Ground degeneracy matters.
    translated = [g[(i + 2) % 5] + 9 for i in range(5)]
    assert exact_groups(translated, g)[2, 9] == list(range(5))
    assert max(map(len, exact_groups(translated[::-1], g).values())) < 5
    assert len(exact_groups(g, g)[0, 0]) == 5
    assert all(0 not in group for group in exact_groups(g, g, False).values())
    print("Integer spectra   13/25 and 3/5 certified, translation and ground controls passed")


def levels(n, theta):
    return [2 * cos((2 * pi * m + theta) / n) for m in range(n)]


def wave(n, theta, m, j):
    # Separate the residues to keep the exponential argument small.
    return exp(-1j * (2 * pi * ((j * m) % n) + theta * j) / n) / sqrt(n)


def check_columns(n, theta, spectrum):
    turn = exp(1j * theta)
    for m, e in enumerate(spectrum):
        col = [wave(n, theta, m, j) for j in range(n)]
        for j in range(n):
            left = col[j - 1] * (turn if j == 0 else 1)
            right = col[(j + 1) % n] * (turn.conjugate() if j == n - 1 else 1)
            close(left + right, e * col[j])


def classify(wrong, good, paired):
    # Reconstruct every allowed group by sorting deposits at each shift.
    n = len(wrong)
    h = n // 2
    sizes = [0] * n
    covered = [0] * n
    for k in range(n):
        deposits = sorted((e - good[(m + k) % n], m) for m, e in enumerate(wrong))
        m0 = None
        for d, m in deposits:
            assert abs(d) > 1e-11
            if d < 0:
                continue
            covered[m] += 1
            if m0 is not None and abs(d - d0) <= 1e-11:
                assert paired and (m0 + m + k) % n == h
                sizes[m0] = sizes[m] = 2
                m0 = None
            else:
                if m0 is not None:
                    assert not paired or (2 * m0 + k) % n == h
                d0, m0 = d, m
                sizes[m] = max(1, sizes[m])
        if m0 is not None:
            assert not paired or (2 * m0 + k) % n == h
    assert min(covered) > 0 and max(sizes) == (2 if paired else 1)
    if paired:
        ranking = sorted(range(n), key=wrong.__getitem__, reverse=True)
        assert all(covered[m] == 1 and sizes[m] == 2 for m in ranking[-2:])


def build(wrong, good, reflected):
    n = len(wrong)
    h = n // 2
    rank = [None] + sorted(range(n), key=wrong.__getitem__, reverse=True)
    pairs = [(1, n), (1, n - 1)] + [(i, n - i) for i in range(2, h + 1)]
    if (h - 1) % 2:
        phases = [pi / 4, -pi / 4]
    else:
        phases = [0, pi]
    phases.extend(pi if i % 2 == 0 else 0 for i in range(h - 1))

    columns = []
    occupied = set()
    rows = [0.0] * n
    harmonic = defaultdict(complex)
    for tag, ((i, j), phi) in enumerate(zip(pairs, phases)):
        m, p = rank[i], rank[j]
        sign = -1 if reflected else 1
        u, v = sign * (h - p) % n, sign * (h - m) % n
        assert u != v
        d = wrong[m] + wrong[p]
        assert d > 0
        close(good[u] + d, wrong[m])
        close(good[v] + d, wrong[p])
        coeff = 1 / sqrt(2) if i == 1 else 1
        freq = (m - u - p + v) % n
        if reflected:
            assert freq in (1, n - 1)
            coeff *= exp(1j * (phi if freq == 1 else -phi))
        else:
            assert freq == 0
        harmonic[freq] += coeff
        harmonic[-freq % n] += coeff.conjugate()
        pair = [(m, u, coeff), (p, v, 1)]
        for r, out, amp in pair:
            assert (tag, out) not in occupied
            occupied.add((tag, out))
            rows[r] += abs(amp)**2
        columns.append((d, pair))

    assert len(columns) == h + 1
    for total in rows:
        close(total, 1)
    close(harmonic[0], 0 if reflected else n - 3 + 2 * sqrt(2))
    for f, value in harmonic.items():
        if f:
            close(value, 0)
    return columns


def read(n, a, g, columns, target):
    sites = range(n) if n < 100 else [0, 1, 17, n // 2, n - 1]
    for j in sites:
        score = 0
        for _, pair in columns:
            work_amp = sum(amp * wave(n, a, m, j).conjugate() * wave(n, g, u, j)
                           for m, u, amp in pair)
            score += abs(work_amp)**2
        close(score * n, target * n)


def ring(n, a):
    wrong = levels(n, a)
    matched = (2 * n - 3 + 2 * sqrt(2)) / n**2
    delta = 0.017
    for reflected in (False, True):
        g = -(pi - a) if reflected else pi - a
        good = levels(n, g)
        if n < 100:
            check_columns(n, g, good)
            check_columns(n, a, wrong)
        classify(wrong, good, not reflected)
        columns = build(wrong, good, reflected)
        read(n, a, g, columns, 1 / n if reflected else matched)
        if not reflected:
            changed = levels(n, g + delta)
            if n < 100:
                classify(wrong, changed, False)
            assert wrong[0] > min(changed)
            for d, pair in columns:
                for m, u, _ in pair:
                    assert abs(wrong[m] - d - changed[u]) <= 2 * delta / n + 1e-12
            read(n, a, g + delta, columns, matched)
    return matched


def deficit():
    # Unit leaves and arbitrary complex center amplitudes, with a spare branch.
    for phase in (0, 0.32, 1.61, pi):
        for t in (0, 0.41, 1):
            u, v = exp(1.2j), exp(-0.1j)
            x, y = t * exp(1j * phase) / sqrt(2), t * exp(-1j * phase) / sqrt(2)
            s = abs(x)**2 + abs(y)**2
            direct = abs(x - u)**2 + abs(y - v)**2 - (3 - 2 * sqrt(2))
            squares = abs(x - u / sqrt(2))**2 + abs(y - v / sqrt(2))**2
            close(direct, sqrt(2) * squares + (sqrt(2) - 1) * (1 - s))
    print("Deficit identity   12 complex branch checks passed")


def main():
    spectrum_controls()
    deficit()
    print("Lists       matched       opposite     tags per wrong offset")
    for n in [*range(3, 24, 2), 715, 1287]:
        a = n * atan(tan(pi / (2 * n)) / 3)
        matched = ring(n, a)
        if n < 100:
            for other in (0.17, 1.2):
                close(ring(n, other), matched)
        if n in (3, 5, 7, 9, 23, 715, 1287):
            print(f"{n:5d}     {matched:.9f}   {1/n:.9f}    {n//2+1:4d}")
    print("Every shift and harmonic checked in both orientations")
    print("Direct reads at all sites through 23 and five sites on each large ring")
    print("Good phase detuning 0.017   energy mismatch and preserved scores passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
