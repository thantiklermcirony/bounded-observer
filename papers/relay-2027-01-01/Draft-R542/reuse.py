"""Finite controls for repeated repair. Energies in units of lambda."""
from collections import Counter, defaultdict
from itertools import product
from math import ceil, comb, cos, log, pi, sin, sqrt

import numpy as np


bad = (-2, -1, 3)
good = (-3, 1, 2)


def stationary():
    # Input and output modes in ascending energy order are indexed by 1,2,0.
    ix = dict(zip(bad, (1, 2, 0)))
    iy = dict(zip(good, (1, 2, 0)))
    shifts = Counter(e - g for e in bad for g in good)
    assert sorted(d for d, count in shifts.items() if count == 2) == [-3, 1, 2]
    for h in (0, 3):
        deposits = ((1,), (2,), (1, 2)) if h == 0 else ((1, -3), (2, -3), (1, 2))
        energies = [h] + [h + d for b in (1, 2) for d in sorted(set(sum(deposits, ())))]
        assert min(energies) >= 0
        labels = [None] + [(b, d) for b in (1, 2) for d in sorted(set(sum(deposits, ())))]
        launch = [(b, e) for b in range(3) for e in (bad if b else good)]
        out = np.zeros((3, len(labels), len(launch)))
        for k, (b, e) in enumerate(launch):
            if b == 0:
                out[good.index(e), 0, k] = 1
                continue
            ds = deposits[bad.index(e)]
            for d in ds:
                g = e - d
                r = labels.index((b, d))
                assert energies[r] + g == h + e
                out[good.index(g), r, k] = 1 / sqrt(len(ds))
        flat = out.reshape(-1, 9)
        assert np.max(abs(flat.T @ flat - np.eye(9))) < 1e-13
        for j, b in product(range(3), (1, 2)):
            # Common site phases cancel from the probability.
            amp = np.zeros(len(labels), dtype=complex)
            for e, g in product(bad, good):
                phase = np.exp(2j * pi * j * (ix[e] - iy[g]) / 3)
                amp += phase * out[good.index(g), :, launch.index((b, e))] / 3
            target = (3 + 2 * sqrt(2)) / 9 if h == 0 else 2 / 3
            assert abs(np.vdot(amp, amp) - target) < 1e-13
        print('Store launch energy', h, 'dimension', len(labels), 'retention', f'{target:.12f}')


def energy(cell):
    a, b, c = cell
    return a + 2 * b + 3 * c


def route(e, cell):
    a, b, c = cell
    if e in (-2, 3):
        return e - 1, (a + 1, b, c)
    assert e == -1
    if a == 0:
        return -3, (0, b + 1, c)
    if a >= 2:
        return 1, (a - 2, b, c)
    if b == 0:
        return -3, (0, 0, c + 1)
    return 2, (0, b - 1, c)


def capacities():
    gp, bp = [1, 0, 0, 0, 1, 1], [0, 1, 1, 0, 0, 0, 1]
    product_poly = np.convolve(np.convolve([1, -1], [1, 0, -1]), [1, 0, 0, -1])
    assert np.array_equal(product_poly, np.array(gp + [0]) - bp)
    rho = 1.324717957244746
    assert abs(rho**3 - rho - 1) < 1e-13
    assert abs(np.polynomial.polynomial.polyval(-rho, gp)) < 1e-13
    assert abs(np.polynomial.polynomial.polyval(-rho, bp)) > 1
    counts = [1]
    routed = 0
    for m in range(25):
        assert sum(counts) == 5**m
        # A distinct tag per offset at each positive deposit.
        assert counts == [sum(comb(m, q) * comb(q, h-q) * 2**q
                              for q in range((h+1)//2, min(m, h)+1))
                          for h in range(2*m+1)]
        counts = np.convolve(np.array(counts, dtype=object), [1, 2, 2]).tolist()
        image = set()
        for a in range(m+1):
            for b in range(m-a+1):
                for c in range(m-a-b+1):
                    cell = a, b, c
                    for e in bad:
                        g, new = route(e, cell)
                        assert g in good and min(new) >= 0 and sum(new) <= m+1
                        assert e + energy(cell) == g + energy(new)
                        assert (g, new) not in image
                        image.add((g, new))
        assert len(image) == 3 * comb(m+3, 3)
        routed += len(image)
    print(routed, 'distinct energy-preserving routes counted across ages 0 through 24')
    for n in (4, 16, 64, 256):
        lower = max(1, (1 + 2*n/3) / (1 + log(n+1) / log(rho)))
        print('Length', n, 'terminal dimension divided by 3^n',
              f'lower {lower:.5f}', 'upper', comb(n+3, 3))


def numerator(sites, mask=0):
    # Exact unnormalized probability as a sum of squared Eisenstein norms.
    n = len(sites)
    vector = defaultdict(lambda: [0, 0, 0])
    for words in product(bad, repeat=n):
        cell = (0, 0, 0)
        past = []
        exponent = 0
        sign = 1
        for m, (e, j) in enumerate(zip(words, sites)):
            g, cell = route(e, cell)
            if e == -1 and (mask >> (3*m + good.index(g))) & 1:
                sign *= -1
            exponent += (bad.index(e) + 1) * j
            past.append(g)
        exponent -= (good.index(past.pop()) + 1) * sites[-1]
        vector[tuple(past), cell][exponent % 3] += sign
    return sum(x*x + y*y + z*z - x*y - y*z - z*x for x, y, z in vector.values())


def interference():
    nums = {}
    for sites in product(range(3), repeat=3):
        nums[sites] = numerator(sites)
        assert sum(numerator(sites, mask) for mask in range(512)) == 45*512
    assert min(nums.values()) == nums[0, 1, 1] == 43
    assert max(nums.values()) == nums[2, 0, 2] == 49
    assert sum(nums.values()) == 45*27
    print('Third retention over 27 launches ranges from 43/81 to 49/81')
    print('Averaging 512 sign strings gives 45/81 at every launch')
    n, eps = 100, .01
    r = ceil((n*log(7) + log(n) + 1)/(2*eps**2))
    assert n*log(7) + log(n) - 2*r*eps**2 < 0
    print('Sufficient sign labels for 100 rounds within 0.01 of 5/9 from below', r)


def clock():
    # The reachable dynamics reduce to this matrix on the word length.
    for n in (1, 2, 3, 6, 10, 20, 40):
        kappa = 1/(4*n)
        off = [kappa * sqrt((m+1)*(n-m)) for m in range(n)]
        H = np.diag(off, 1) + np.diag(off, -1)
        vals, vecs = np.linalg.eigh(H)
        assert abs(np.max(abs(vals)) - .25) < 1e-12
        for t in (0, .72, 1.1*n, pi*n, 2*pi*n, 4*pi*n):
            amp = vecs @ (np.exp(-1j*t*vals) * vecs[0])
            expected = [sqrt(comb(n, m)) * cos(kappa*t)**(n-m)
                        * (-1j*sin(kappa*t))**m for m in range(n+1)]
            assert max(abs(amp-expected)) < 1e-12
    print('Seven finite age matrices passed amplitude, norm, completion and return tests')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    stationary()
    capacities()
    interference()
    clock()
