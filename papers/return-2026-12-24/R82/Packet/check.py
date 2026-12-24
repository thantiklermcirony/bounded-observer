"""R82 finite packets. Requires numpy and sympy. No external inputs."""
from fractions import Fraction as Q
from itertools import product
from math import cosh, factorial, log, pi, sqrt, tanh

import numpy as np
import sympy as sy

H = Q(1, 100)  # half-width in s=rapidity/pi
BANDS = ((Q(7, 10), Q(3, 2)), (-Q(7, 10), -Q(1, 10)), (-Q(3, 2), -Q(8, 10)))
CELLS = tuple(product(range(2), repeat=3))
CELL_ERROR = 13 * H**2  # Taylor upper bound for any one spin probability


def algebra():
    """Exact equalities in the sector with one down spin."""
    x, y = sy.symbols("x y", real=True)
    z = x + y
    eye = sy.eye(3)
    a, b = eye[:, 0] - eye[:, 1], eye[:, 1] - eye[:, 2]
    c = a + b
    j = sy.I

    def numerator(v, d):
        return (d - j) * eye + j * v * v.T

    r, s, t = numerator(a, x), numerator(c, z), numerator(b, y)
    u = r * s * t
    dress = eye + (j - 1) * c * c.T / 2
    assert (u - t * s * r).applyfunc(sy.expand) == sy.zeros(3)
    assert (dress.H * dress - eye).applyfunc(sy.expand) == sy.zeros(3)
    # a, b and c are sqrt(2) times the normalized spin states.
    exact = [
        (a.T * u * a, (x + j) * (2 * y * z + 1 - j * (y + z))),
        (b.T * s * a, -(z - 2 * j)),
        (b.T * u * a, -(x + j) * (y + j) * (z - 2 * j)),
        (b.T * dress * u * dress * a, -2 * z * (1 + x * y) - j * (x*x + y*y + 2) / 2),
    ]
    for lhs, rhs in exact:
        assert sy.expand(lhs[0] - rhs) == 0
    aa, ba = exact[0][1] / 2, exact[2][1] / 2
    target = -3 * z * (1 + x*y) * (1 + x*x) / 4
    assert sy.expand(sy.expand(sy.conjugate(aa) * ba).as_real_imag()[1] - target) == 0
    print("PASS exact YB, dressing unitarity, four complex amplitudes and imaginary coordinate")


def parity_states():
    """Same two-mode density matrices including all off-diagonal entries."""
    signs = np.array([(-1)**sum(cell) for cell in CELLS])
    endpoints = [((1 + e * signs) / 4).reshape(2, 2, 2) for e in (1, -1)]
    for axis in range(3):
        blocks = [np.moveaxis(psi, axis, 0).reshape(2, 4) for psi in endpoints]
        rho, sigma = [block.T @ block for block in blocks]
        assert np.array_equal(rho, sigma)
        assert np.array_equal(np.diag(rho), np.full(4, 0.25))
    assert np.vdot(*endpoints) == 0
    print("PASS orthogonal packet endpoints, all three pair reductions identical")


def scores(a, b, c):
    x, y, z = a - b, b - c, a - c
    f = 1 - 3 * (1 + x*x) / (4 * (1 + y*y) * (1 + z*z))
    k = 1 / (1 + z*z)
    g = (1 + 3 * k) / 4
    d = (16*z*z*(1+x*y)**2 + (x*x+y*y+2)**2) / (16*(1+x*x)*(1+y*y)*(1+z*z))
    return f, g, k, d


def centers(cell):
    return tuple(BANDS[j][bit] for j, bit in enumerate(cell))


def exact_brackets():
    # All operations here are rational. The error estimate is analytic.
    assert min(BANDS[0]) - max(BANDS[1]) > 2 * H
    assert min(BANDS[1]) - max(BANDS[2]) > 2 * H
    assert all(r - l > 2 * H for l, r in BANDS)

    def mean(p, col):
        return sum(scores(*centers(cell))[col] for cell in CELLS if sum(cell) % 2 == p) / 4

    f_diff = mean(0, 0) - mean(1, 0) - 2 * CELL_ERROR
    d_diff = min(mean(p, 3) - mean(p, 1) for p in (0, 1)) - 2 * CELL_ERROR
    assert f_diff > Q(58, 10000) and d_diff > Q(29, 100)
    def residual(d):
        return 3 * (4*d*d-1) / (4 * (1+4*d*d))

    assert residual(Q(498, 1000)) + 2*CELL_ERROR < 0
    assert residual(Q(502, 1000)) - 2*CELL_ERROR > 0
    print("PASS sign change forces finite-packet blind point in 0.498 < d < 0.502")
    print(f"Analytic per-cell error <= {float(CELL_ERROR):.6f}")
    print("PASS exact brackets, F_even - F_odd > 0.0058, dressed - G > 0.29")


def cell_average(center, n):
    nodes, weights = np.polynomial.legendre.leggauss(n)
    w = weights * np.cos(pi * nodes / 2)**2
    assert abs(w.sum() - 1) < 1e-13
    mass = np.einsum("i,j,k->ijk", w, w, w)
    args = [float(c) + float(H) * nodes for c in center]
    return np.array([(mass * p).sum() for p in scores(*np.ix_(*args))])


def integrate():
    values = np.array([cell_average(centers(cell), 20) for cell in CELLS])
    coarse = np.array([cell_average(centers(cell), 14) for cell in CELLS])
    assert np.max(np.abs(values - coarse)) < 1e-12
    parity = np.array([sum(c) % 2 for c in CELLS])
    print("Gauss-Legendre 14 vs 20, max absolute change < 1e-12")
    print(f"{'packet':10} {'F':>13} {'G':>13} {'outer swap K':>13} {'dressed':>13}")
    for label, keep in (("even", parity == 0), ("odd", parity == 1), ("all", parity >= 0)):
        means = values[keep].mean(axis=0)
        print(f"{label:10} " + " ".join(f"{r:13.9f}" for r in means))
        assert abs(means[1] - (1 + 3 * means[2])/4) < 1e-13
    gated = values[np.array([cell[0] for cell in CELLS]) == 1].mean(axis=0)
    assert abs(gated[1] - (1 + 3 * gated[2])/4) < 1e-13
    print(f"False residual with fast-a gate only in triples = {gated[1]-values[:,1].mean():.9f}")
    print("Matched gates, absolute residual < 1e-13")
    for d in (0.5, 1.0):
        _, g, _, alt = cell_average((d, 0, -d), 20)
        print(f"Single cell x=y={d:.1f} at center, dressed - G = {alt-g:.9f}")


def free_tail(slots, time, phase_slope=0):
    """Sufficient, deliberately conservative. Natural units, mass = 1."""
    bands = [BANDS[j] for j in slots]
    n = len(bands)
    edges = [(pi*float(l-H), pi*float(r+H)) for l, r in bands]
    gaps = [(tanh(l) - tanh(r)) / 2 for (l, _), (_, r) in zip(edges, edges[1:])]
    q = 0
    for j, (l, r) in enumerate(edges):
        d = min(gaps[max(0, j-1):j+1])
        assert d > 0
        e = cosh(max(0, l, -r))
        b = (pi / (2*float(H)) + 2*(n-1) + phase_slope + pi/2) / (pi * e)
        q += 2 * ((b/d + 1/(e**3 * d**2)) / time)**2
    return min(1, q + 2 * sqrt((factorial(n)-1)*q))


def budget():
    for t in (1e5, 1e6, 1e7):
        e3, e2 = free_tail((0, 1, 2), t), free_tail((0, 2), t)
        print(f"Free bin error ceilings at mt={t:.0f}, triple {e3:.8f}, pair {e2:.8f}")
    # Hoeffding + union bound, two independent Bernoulli series.
    count, alpha = 2000, 0.01
    margin = (1+3/4)*sqrt(log(4/alpha)/(2*count))
    print(f"Sampling radius alone, {count} per arm, alpha={alpha:.2f}, {margin:.8f}")
    radius = margin + e3 + 3*e2/4
    print(f"Sampling + free-bin ceiling at mt={t:.0f}, {radius:.8f}, double {2*radius:.8f}")
    assert 2*radius < 0.29


if __name__ == "__main__":
    algebra()
    parity_states()
    exact_brackets()
    integrate()
    budget()
