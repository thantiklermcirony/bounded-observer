"""Two gapped, irreducible four-component waves and a finite loop witness.

Run with Python and NumPy. The exact formulas are checked at rational
parameters. Diagonalization separately checks the matrices on a finite grid.
The last column reports a unit-radius loop for each momentum direction.
"""

import csv
from fractions import Fraction as Q
from math import isqrt, pi, sqrt
from pathlib import Path

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1.0, -1.0])
SIGMA = (X, Y, Z)
I4 = np.eye(4, dtype=complex)
M2 = 3
M = sqrt(M2)
B = M * np.kron(Z, I)
DIRECTIONS = ((1, 0, 0), (1, 2, 2), (2, -3, 6))
RADII = (1, 5, 25, 125, 625)


def close(x, y):
    np.testing.assert_allclose(x, y, atol=3e-11, rtol=3e-13)


def algebra(b):
    """Rank of the simultaneous commutator constraints on a complex 4x4 matrix."""
    a, s = 1 - b, 1 - 2*b
    assert a > b >= 0 and a*a - b*b == s > 0
    alpha, beta = a*a + b*b, 2*a*b
    assert alpha*alpha - beta*beta == s*s
    D = float(a)*X + float(b)*I
    slopes = [np.kron(D, sigma) for sigma in SIGMA]
    # An explicit polynomial inverse of D^2 recovers every spin matrix.
    inv = (2*float(alpha)*I4 - slopes[0]@slopes[0])/float(s*s)
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        spin = -1j * inv @ slopes[j] @ slopes[k]
        close(spin, np.kron(I, SIGMA[i]))
        close((slopes[i]@spin - float(b)*I4)/float(a), np.kron(X, I))
    close(B/M, np.kron(Z, I))
    comm = np.vstack([np.kron(I4, H) - np.kron(H.T, I4)
                      for H in [*slopes, B]])
    rank = int(np.linalg.matrix_rank(comm, tol=1e-10))
    assert rank == 15  # The commutant has complex dimension one.
    return slopes, rank


def loop(b, A):
    """At r=1 and t=5 pi, Tr U = 4 cos(5 pi b) cos(5 pi sqrt(3+a^2))."""
    a = 1 - b
    if b == 0:
        assert M2 + a*a == 2**2 and (5*2) % 2 == 0
        exact = 4
    else:
        assert 5*b == Q(1, 2)
        exact = 0
    H = B + A
    energies, eigenvectors = np.linalg.eigh(H)
    U = (eigenvectors * np.exp(-5j*pi*energies)) @ eigenvectors.conj().T
    close(np.trace(U), exact)
    close(U.conj().T @ U, I4)
    close(np.trace(H@H), 4*float(M2 + a*a + b*b))
    return exact


def protection(b, r):
    """Both signs have this lowest energy. Compare a collinear pair with 2r."""
    a, s = 1 - b, 1 - 2*b
    omega2 = M2 + (a*r)**2
    assert omega2 - ((s+b)*r)**2 == M2 > 0  # E_low > s*r exactly
    if r == 5:
        # E_low / r is below 0.9 only in the split world.
        assert (omega2 < ((Q(9, 10)+b)*r)**2) == (b == Q(1, 10))
    omega = sqrt(float(omega2))
    lo, hi = omega - float(b)*r, omega + float(b)*r
    v0 = float(a*a*r)/omega
    vlo, vhi = v0 - float(b), v0 + float(b)
    cost = lo/r
    # Positive remainders tend to zero at high momentum.
    close(cost - float(s), M2/(r*(omega+float(a)*r)))
    close(float(s) - vlo, float(a)*M2/(omega*(omega+float(a)*r)))
    close(1-vhi, float(s)-vlo)
    assert vlo < float(s) < cost and vhi < 1
    return lo, hi, vlo, vhi, cost


def main():
    rows = []
    for b in (Q(0), Q(1, 10)):
        a, s = 1 - b, 1 - 2*b
        slopes, rank = algebra(b)
        for direction in DIRECTIONS:
            length2 = sum(x*x for x in direction)
            assert isqrt(length2)**2 == length2
            n = np.array(direction, float)/sqrt(length2)
            A = sum(x*H for x, H in zip(n, slopes))
            close(np.linalg.eigvalsh(A), [-1, -float(s), float(s), 1])
            exact = loop(b, A)
            for r in RADII:
                lo, hi, vlo, vhi, cost = protection(b, r)
                H = B + r*A
                close(np.linalg.eigvalsh(H), [-hi, -lo, lo, hi])
                close(np.trace(H@H), 4*float(M2+(a*a+b*b)*r*r))
                rows.append([str(b), " ".join(map(str, direction)), r,
                             *(f"{v:.12f}" for v in (lo, hi, vlo, vhi, cost)),
                             1, str(s), 16-rank, str(a*a+b*b), exact])
        print(f"b={b}  support=1  protected={s}  commutant dimension={16-rank}"
              f"  unit-radius loop trace={exact}")
    with Path(__file__).with_name("worlds.csv").open(
            "w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["b", "direction_before_normalization", "radius",
                         "energy_low", "energy_high", "speed_low", "speed_high",
                         "lower_pair_energy_per_momentum", "support",
                         "protected_supremum", "commutant_dimension",
                         "compact_loss_coefficient_per_mean_p_squared",
                         "trace_at_unit_radius_time_5pi"])
        writer.writerows(rows)
    assert len(rows) == 30
    print("PASS  2 worlds, 3 directions, 5 radii each, 30 spectral checks.")


if __name__ == "__main__":
    main()
