"""R423. Synthetic two-branch propagation and full signal-clock-flag checks."""

from math import exp, log, pi, sin, sqrt
import numpy as np


C = 0.001


def check_constants():
    low = 2.3 * (9 / 8) / sqrt(65)
    high_lo = 2.3 * (3 / 4) * 7 / sqrt(113)
    high_hi = 2.3 * (9 / 8) * 9 / sqrt(145)
    deviation = max(low, pi / 2 - high_lo, high_hi - pi / 2)
    assert deviation < 0.44 and sin(0.44)**2 < 0.2
    modulus = sqrt(1 - 4 * C**2)
    assert modulus**-3 < 1.01
    assert (1 + (1 + 9 / 8 + 2 * C) / modulus) / 2 < 2
    remainder = 2.3 * (9 / 8) * 2.02 * C
    assert remainder < 0.006
    tail = log(2) / 8 - 0.006
    wrong = (3 / 8 * log(2) - log(1.2)) / 2 - 0.006
    assert tail > 0.080 and wrong > 0.0325
    print("Bound checks, rounded for display")
    print("  angle extrema, low %.6f, high %.6f to %.6f" %
          (low, high_lo, high_hi))
    print("  phase remainder bound / n %.6f" % remainder)
    print("  amplitude exponents, polynomial tail %.6f, wrong sector %.6f" %
          (tail, wrong))


def clock_modes(n):
    j = np.arange(1, n + 1)
    hops = np.sqrt(j * (n + 1 - j)) / n
    L = np.diag(hops, 1) + np.diag(hops, -1)
    lam, modes = np.linalg.eigh(L)
    assert np.max(abs(lam - np.linspace(-1, 1, n + 1))) < 1e-12
    return lam, modes


def branches(clock, d, fractions):
    """Two projected amplitudes on signal and clock, before flag conjugation."""
    lam, modes = clock
    n = len(lam) - 1
    tau = (2.3 * n / C) * fractions
    v = d + C * lam
    omega = np.sqrt(1 + v**2)
    states = []
    for sign in (1, -1):
        first_column = np.array([1 + sign * v / omega, sign / omega]) / 2
        coeff = modes[0] * first_column
        phase = np.exp(-1j * sign * np.outer(omega, tau))
        states.append(modes @ (coeff[:, :, None] * phase))
    plus, minus = states
    psi = plus + minus
    assert np.max(abs(np.sum(abs(psi)**2, axis=(0, 1)) - 1)) < 1e-11
    assert np.max(abs(np.sum(plus.conj() * minus, axis=(0, 1)))) < 1e-11
    return plus, minus


def full_hamiltonian(n, d, fractions):
    """Build all 4(n+1) rows directly, in units of J. No energy branches."""
    size = 4 * (n + 1)
    H = np.zeros((size, size))
    for j in range(n + 1):
        for s in (0, 1):
            z = 1 - 2 * s
            for f in (0, 1):
                row = 4 * j + 2 * s + f
                H[row, row] = z * d / 3
                H[row, row ^ 2] = 1 / 3
                if j < n:
                    flip = int(j + 1 == (n + 1) // 2)
                    col = 4 * (j + 1) + 2 * s + (f ^ flip)
                    H[row, col] = H[col, row] = (
                        z * C * sqrt((j + 1) * (n - j)) / (3 * n)
                    )
    assert np.allclose(H, H.T)
    vals, vec = np.linalg.eigh(H)
    assert np.max(abs(vals)) < 1
    jt = (6.9 * n / C) * fractions
    return vec @ (vec[0, :, None] * np.exp(-1j * np.outer(vals, jt)))


def compare():
    checks = 0
    fractions = np.array([0, 0.41, 0.75, 0.9, 1, 1.125])
    for n in (3, 8, 15):
        clock = clock_modes(n)
        for d in (-0.125, 0, 0.125, 0.54, 0.875, 1, 1.125):
            direct = full_hamiltonian(n, d, fractions)
            psi = sum(branches(clock, d, fractions))
            flagged = np.zeros_like(direct)
            for j in range(n + 1):
                f = int(2 * j >= n)
                for s in (0, 1):
                    flagged[4 * j + 2 * s + f] = psi[s, j]
            assert np.max(np.linalg.norm(flagged - direct, axis=0)) < 1e-8
            checks += len(fractions)
    print("Full-state comparisons passed: %d, vector error < 1e-8" % checks)


def sample():
    fractions = np.linspace(3 / 4, 9 / 8, 25)
    print("Synthetic grid, 17 values per signal band x 25 arrival times")
    print("Small computed values grouped below 1e-18 due to numerical precision")
    print("n    JT         low max error    high max error   proof upper bound")
    for n in (9, 17, 33, 65, 97, 129):
        clock = clock_modes(n)
        bound = min(1.0, 256 * exp(-0.065 * n))
        errors = []
        for target in (0, 1):
            worst = 0.0
            mask = (2 * np.arange(n + 1) >= n) != target
            for d in target + np.linspace(-1 / 8, 1 / 8, 17):
                plus, minus = branches(clock, d, fractions)
                wrong = (plus + minus)[:, mask, :]
                worst = max(worst, np.max(np.sum(abs(wrong)**2, axis=(0, 1))))
            assert worst <= bound + 1e-11
            errors.append(worst)
        shown = ["%.4e" % e if e >= 1e-18 else "below 1e-18" for e in errors]
        print("%3d  %7d    %-11s      %-11s      %.4e" %
              (n, 6900 * n, *shown, bound))


if __name__ == "__main__":
    check_constants()
    compare()
    sample()
