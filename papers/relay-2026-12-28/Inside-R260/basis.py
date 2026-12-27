"""R260. Exact dimer spectra, charge motion and radial oscillator checks."""

from fractions import Fraction
from math import cos, pi, sqrt

import numpy as np


def annihilator(j):
    """Mode order 1 up, 1 down, 2 up, 2 down. Rows are outgoing."""
    a = np.zeros((16, 16), dtype=np.int64)
    mask = 1 << j
    for word in range(16):
        if word & mask:
            a[word ^ mask, word] = (-1) ** (word & (mask - 1)).bit_count()
    return a


def characteristic(block):
    """Newton identities with Python integers. Highest degree first."""
    a = block.astype(object)
    power = np.eye(len(a), dtype=object)
    traces = []
    coeff = [1]
    for k in range(1, len(a) + 1):
        power = power @ a
        traces.append(int(np.trace(power)))
        c, rem = divmod(-sum(t * d for t, d in zip(traces, reversed(coeff))), k)
        assert not rem
        coeff.append(c)
    return coeff


def product_of_linear_factors(roots):
    coeff = [1]
    for r in roots:
        coeff = [x - r * y for x, y in zip(coeff + [0], [0] + coeff)]
    return coeff


def dimer():
    c = [annihilator(j) for j in range(4)]
    eye = np.eye(16, dtype=np.int64)
    for j, a in enumerate(c):
        for k, d in enumerate(c):
            assert not (a @ d + d @ a).any()
            assert np.array_equal(a @ d.T + d.T @ a, (j == k) * eye)
    n = [a.T @ a for a in c]
    charge = sum(n)
    hop = sum(c[j].T @ c[j + 2] for j in (0, 1))
    double = n[0] @ n[1] + n[2] @ n[3]
    h = 10 * charge - 3 * (hop + hop.T) - 16 * double  # 10 b H
    assert np.array_equal(h, h.T) and np.array_equal(h @ charge, charge @ h)
    roots = ([0], [7, 7, 13, 13], [2, 4, 20, 20, 20, 22],
             [11, 11, 17, 17], [8])
    print("Dimer, exact eigenvalues of 10 b H including multiplicity")
    for q, expected in enumerate(roots):
        ix = np.flatnonzero(charge.diagonal() == q)
        assert characteristic(h[np.ix_(ix, ix)]) == product_of_linear_factors(expected)
        print("q", q, "levels", *expected)
    gaps = [Fraction(min(v), 10) for v in roots]
    assert gaps[0] == 0 and min(gaps[1:]) > 0
    assert gaps[1] > Fraction(1, 2)
    slope = min(gaps[q] / q for q in range(1, 5))
    assert slope == Fraction(1, 10)
    print("Bare minimum b E / q", slope)
    for overhead, failures in [(0, [2, 3, 4]), (4, [2, 4]), (8, [4]), (12, [])]:
        cost = Fraction(overhead, 10)
        bad = [q for q in range(1, 5) if gaps[q] + cost < Fraction(q, 2)]
        assert bad == failures
        print("Fixed b cost", cost, "sectors below q/2", bad)
    threshold = max(Fraction(q, 2) - gaps[q] for q in range(1, 5))
    assert threshold == Fraction(6, 5)
    print("Minimum fixed b cost for all nonempty sectors", threshold)

    plus = eye[3] + eye[12]  # unnormalized
    minus = eye[3] - eye[12]
    singlet = eye[9] - eye[6]
    block = np.column_stack((plus, singlet, minus))
    assert np.array_equal(block.T @ block, 2 * eye[:3, :3])
    assert np.array_equal(h @ block, block @ [[4, -6, 0], [-6, 20, 0], [0, 0, 4]])
    z2 = n[0] + n[1] - n[2] - n[3]
    ground = 3 * plus + singlet
    assert np.array_equal(h @ ground, 2 * ground)
    assert np.array_equal(z2 @ ground, 6 * minus)
    assert np.array_equal(z2 @ minus, 2 * plus)

    initial = (ground / sqrt(20) + minus / sqrt(2)) / sqrt(2)
    energies, u = np.linalg.eigh(h / 10.0)
    for k in range(41):
        tau = pi * k / 4  # t / b
        psi = u @ ((u.T @ initial) * np.exp(-1j * energies * tau))
        z = np.vdot(psi, z2 @ psi) / 2
        assert abs(z - 3 / sqrt(10) * cos(tau / 5)) < 1e-11
        assert abs(np.vdot(psi, charge @ psi) - 2) < 1e-11
        if k % 20 == 0:
            print(f"t / b = {k // 4} pi, imbalance {z.real:.8f}")
    print("Full 16-state evolution matched at 41 times")


def radial_energy(m, coupling, size):
    """Ritz estimate in units of omega. Keep the extra row before squaring."""
    k = np.arange(size + 1, dtype=float)
    levels = 2 * k + m + 1
    ladder = np.sqrt(k[1:] * (k[1:] + m))
    x = np.diag(levels) + np.diag(ladder, 1) + np.diag(ladder, -1)
    y = x[:, :size]  # X applied to the retained columns
    return np.linalg.eigvalsh(np.diag(levels[:size]) + coupling * (y.T @ y))[0]


def oscillator():
    print("Complex mode, Ritz energies for g / omega^3 and |q| = 0 through 6")
    for g in (0.0, 0.02, 0.2):
        small, large = (np.array([radial_energy(m, g, k) for m in range(7)])
                        for k in (32, 64))
        m = np.arange(7)
        assert np.all(large <= small + 1e-10)
        assert np.max(abs(large - small)) < 1e-7
        if g == 0:
            assert np.array_equal(large, m + 1)
        else:
            assert np.all((large - large[0] - m)[1:] > 0)
        print(f"g / omega^3 = {g:.2f}", *(f"{x:.7f}" for x in large))
    print("32 and 64 states per sector agreed within 1e-7 in units of omega")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    dimer()
    oscillator()
