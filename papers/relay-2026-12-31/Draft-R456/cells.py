"""Finite checks for Cells.md. Python 3.11, standard library only."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import ceil, comb, floor, log2


def entropy(x):
    return sum(-p * log2(p) for p in (x, 1 - x) if p)


def count_checks():
    # Integer energy units with J=3. All four-cell multisets, including
    # degenerate ground or top levels and cells with unused width.
    J = 3
    menus = [(0,) + rest for d in (2, 4)
             for rest in combinations_with_replacement(range(J + 1), d - 1)]
    spectra = ranks = partition = 0
    for cells in combinations_with_replacement(menus, 4):
        energies = sorted(map(sum, product(*cells)))
        spectra += 1
        # For a repeated energy, checking its first rank is strongest.
        for u in set(energies):
            i = bisect_left(energies, u) + 1
            for b in range(energies[-1] - u + 1):
                assert bisect_right(energies, u + b) <= i * bisect_right(energies, b + J)
                ranks += 1
        for beta in (0, .25, 1, 7):
            upper = sum((1 - c[-1] / J) * log2(len(c))
                        + (c[-1] / J) * log2(len(c) - 1 + 2**(-beta * J))
                        for c in cells)
            actual = log2(sum(2**(-beta * x) for x in energies))
            assert actual <= upper + 1e-11
            partition += 1
    print("Four-cell spectra", spectra, "rank checks", ranks, "partition checks", partition)


def mixed_check():
    # A coherent launch measured by energy. Eigenvectors are Fourier vectors
    # within each of two halves of the energy basis. Each vector spreads its
    # mass uniformly across the associated half. The sorted rank assignment
    # alternates between high and low halves.
    N, J, K = 10, 1, 3
    energies = sorted(x.bit_count() for x in range(2**6))
    m = len(energies)
    t = energies[K - 1]
    weights = [F(m + 1 - i, m * (m + 1) // 2) for i in range(1, m + 1)]
    assert sum(weights) == 1
    # Condition here on an input count 5 and output count 8. A strict energy
    # violation is H - u_i < (8 - 5) + t - J. Within each joint energy sector,
    # upper bound the violating component's success using a trace and a norm
    # bound. This even permits a global output operation.
    mixed_ergotropy = F(0)
    worst_sum = F(0)
    for k in range(m.bit_length()):
        bucket = range(2**k, min(m + 1, 2**(k + 1)))
        per_energy = {}
        for i in bucket:
            offset = (i % 2) * (m // 2)
            for j in range(offset, offset + m // 2):
                h = energies[j]
                mass = weights[i - 1] / (m // 2)
                mixed_ergotropy += mass * (h - energies[i - 1])
                if h - energies[i - 1] < 3 + t - J:
                    # All equal-energy levels belong to one half unless the
                    # split cuts a degeneracy. The diagonal entries alone need
                    # not determine the energy-block eigenvalues. Bound the
                    # block by its trace and the spectral cap lambda_i <= 2^-k.
                    per_energy[h] = per_energy.get(h, F(0)) + mass
                    assert bisect_right(energies, h - 3) < i * K
        cap = F(0)
        for h, mass in per_energy.items():
            out_dim = energies.count(h - 3) * comb(N, 8)
            cap += min(mass * comb(N, 5), F(out_dim, 2**k)) / 2**N
        assert cap <= F(2 * K * comb(N, 8), 2**N)
        worst_sum += cap
    assert mixed_ergotropy >= 0
    print("Mixed launch ranks", m, "ergotropy %.8f" % mixed_ergotropy,
          "violating success upper bound %.8f" % worst_sum)


def exact_block():
    # Four input bits. Each active pair has levels 0,0,0,3/5.
    # Two initially high pairs finish with one high pair. The rank fits
    # in the resulting six labels. All words fit, so no tails are omitted.
    b, J = 4, F(3, 5)
    ideal = [F(3**y.bit_count(), 4**b) for y in range(2**b)]
    n = [floor(p * 2**b) for p in ideal]
    order = sorted(range(2**b), key=lambda i: n[i] - ideal[i] * 2**b)
    for i in order[:2**b - sum(n)]:
        n[i] += 1
    shell = [pair for pair in product(range(4), repeat=2) if pair.count(3) == 1]
    assert len(shell) == 6 and len(shell) >= max(n)
    images = set()
    ell = floor(F(b, 4) / J)
    g = ceil(ell * J)
    complement = g - ell * J
    assert ell == 1 and 0 < complement <= J
    radius = b + 1
    unit_cells = ceil(1 / J)
    assert F(1, unit_cells) <= J
    allocated = [(y, shell[z]) for y, count in enumerate(n) for z in range(count)]
    for x, (y, pair) in enumerate(allocated):
        gain = y.bit_count() - x.bit_count()
        end = radius - (gain - g)
        assert 0 <= end <= 2 * radius
        initial = x.bit_count() + 2 * J + complement + radius
        final = y.bit_count() + pair.count(3) * J + end
        assert initial == final
        images.add((y, pair, end))
    assert len(images) == 2**b
    distance = sum(abs(F(v, 2**b) - p) for v, p in zip(n, ideal)) / 2
    print("Exact block images", len(images), "shell", len(shell),
          "max rank", max(n), "rounded-law TV", distance)


def rates():
    a, D = .25, 1 - entropy(.75)
    low, high = a, 2 * a
    for _ in range(60):
        u = (low + high) / 2
        if u * entropy(1 - a / u) < D:
            low = u
        else:
            high = u
    z = a / (u - a)
    assert abs(u * log2(1 + z) - a * log2(z) - D) < 1e-13
    assert a * log2(3) >= D
    print("Minimum-width bits per use")
    print("singles %.10f   pairs %.10f   mixed %.10f" %
          (a + D, 2 * a, a + D / log2(3)))
    print("Free-width optimum %.10f   remaining occupation %.10f" % (u, 1 - a / u))
    print("Finite single-cell shells at the optimum")
    print("block   cells    residual    log2(shell)/block   extra bits to reach bD")
    for b in (128, 512, 2048, 8192, 32768):
        cells = ceil(b * u)
        residual = cells - b // 4
        capacity = log2(comb(cells, residual))
        short = max(0, ceil(b * D - capacity))
        assert capacity + short >= b * D
        print("%5d %7d %11d %20.10f %24d" % (b, cells, residual, capacity / b, short))
    print("Extra bits in this table exclude typical-set slack and auxiliary registers.")


if __name__ == "__main__":
    count_checks()
    mixed_check()
    exact_block()
    rates()
