"""Check the recovery formulas on small states and bound reported scores."""

from fractions import Fraction as F
from math import isqrt, sqrt

import numpy as np


# Reported pair scores in thousandths from one ten-qubit example.
# The index counts previously released qubits. No dynamical model is run.
OLD = (250, 253, 256, 292, 424, 805, 950, 989, 996, 1000)
LEFT = (1000, 997, 994, 957, 788, 415, 298, 261, 254, 250)
SCALE = 10000


def candidates(psi):
    """Compute both formulas even when one matrix would normally be skipped."""
    _, x, y = psi.shape
    m = psi.transpose(0, 2, 1).reshape(2*y, x)
    ay = m @ m.conj().T
    other = np.kron(np.eye(2) / 2, np.trace(ay.reshape(2, y, 2, y), axis1=0, axis2=2))

    def root(a):
        val, vec = np.linalg.eigh(a)
        return (vec * np.sqrt(np.maximum(val, 0))) @ vec.conj().T

    q1 = np.linalg.svd(root(ay) @ root(other), compute_uv=False).sum()**2
    m = psi.reshape(2*x, y)
    ax = m @ m.conj().T
    unfolded = ax.reshape(2, x, 2, x).transpose(1, 0, 2, 3).reshape(x, -1)
    q2 = np.linalg.svd(unfolded, compute_uv=False).sum()**2 / 2
    r = np.trace((ax @ ax).reshape(2, x, 2, x), axis1=0, axis2=2)
    np.testing.assert_allclose(unfolded @ unfolded.conj().T, r, atol=1e-13)
    # Square roots at zero eigenvalues cost accuracy on singular states.
    assert abs(q1 - q2) < 2e-7
    return q2


def test_scores():
    rng = np.random.default_rng(264)
    for x in (1, 2, 4, 8):
        for y in (1, 2, 4, 8):
            psi = rng.normal(size=(2, x, y)) + 1j*rng.normal(size=(2, x, y))
            q = candidates(psi / np.linalg.norm(psi))
            assert 0.25 - 1e-12 <= q <= 1 + 1e-12
    print("PASS  both score formulas on 16 normalized pure states")
    bell = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                     [0, 1, 1, 0], [0, 1, -1, 0]], dtype=float) / sqrt(2)
    for p in np.linspace(0.25, 1, 31):
        weights = np.array([p] + [(1-p)/3]*3)
        psi = (bell.T * np.sqrt(weights)).reshape(2, 2, 4)
        q = candidates(psi)
        overlap = np.linalg.norm(bell[0] @ psi.reshape(4, 4))**2
        assert abs(overlap - p) < 1e-12
        assert abs(q - (p*p + (1-p)**2/3)) < 1e-12
    print("PASS  31 isotropic states reach the scalar upper bound")


def endpoints(score):
    return max(F(1, 4), F(2*score-1, 2000)), min(F(1), F(2*score+1, 2000))


def upper(a, b):
    """Ceiling of SCALE * (a + sqrt(b)) using only integer arithmetic."""
    k = int(SCALE*a) + isqrt(int(SCALE**2*b))
    while F(k, SCALE) < a or (F(k, SCALE)-a)**2 < b:
        k += 1
    assert F(k-1, SCALE) < a or (F(k-1, SCALE)-a)**2 < b
    return k


def bounds(score, other):
    lo, hi = endpoints(score)
    r, _ = endpoints(other)
    scalar = upper(F(1, 4), 3*(4*hi-1)/16)
    disjoint = upper((3-2*r)/4, 3*r*(1-r)/4)
    ceiling = min(scalar, disjoint)
    assert SCALE*lo <= ceiling <= SCALE
    return int(SCALE*lo), ceiling, disjoint


def decimal(k):
    return f"{k//SCALE}.{k%SCALE:04d}"


def main():
    test_scores()
    print("Conditional on exact scores rounded to nearest 0.001")
    print(" prior   old q    left q    old optimum       left optimum      disjoint caps")
    for j, (a, b) in enumerate(zip(OLD, LEFT)):
        x, y = bounds(a, b), bounds(b, a)
        print(f"  {j:2d}     {decimal(a*10)}   {decimal(b*10)}    "
              f"{decimal(x[0])}..{decimal(x[1])}    "
              f"{decimal(y[0])}..{decimal(y[1])}    "
              f"{decimal(x[2])}  {decimal(y[2])}")
        if j < 5:
            assert x[1] < y[0]
        else:
            assert y[1] < x[0]
    print("PASS  conditional separation on all ten rows using outward rounding")


if __name__ == "__main__":
    main()
