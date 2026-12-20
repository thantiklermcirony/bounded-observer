"""Two ultrastatic dust solutions of G + 6g = A + 3B, with physical T=A+B.

The geometric input is the product of time and the round three-sphere of
sectional curvature K. Tensor, mixture and tilt arithmetic use fractions.
The final SO(3) loop is also calculated by composing numerical transports.
"""

import csv
from fractions import Fraction as Q
from itertools import permutations, product
from math import cos, pi, sin, sqrt
from pathlib import Path

import numpy as np


G_METRIC = np.diag([Q(-1), Q(1), Q(1), Q(1)])
IDENTITY = np.diag([Q(1)]*4)
SPEEDS = (Q(1, 3), Q(2, 3))
NORMS = sorted({tuple(Q(x*s, 3) for x, s in zip(v, signs))
                for v in permutations((1, 2, 2))
                for signs in product((-1, 1), repeat=3)})
CASES = (
    (Q(5), (Q(3, 4), Q(3, 2)), (Q(3, 4), Q(3, 2))),
    (Q(49, 10), (Q(7, 5), Q(1)), (Q(1, 10), Q(2))),
)


def diagonal(rho, p):
    return np.diag([rho, p, p, p])


def einstein(K):
    ric = diagonal(Q(0), 2*K)
    scalar = np.trace(G_METRIC @ ric)
    assert scalar == 6*K
    return ric - (scalar/2)*G_METRIC


def right_action(n):
    """Real column representation of x -> x n for a unit imaginary quaternion."""
    a, b, c = n
    return np.array([[0, -a, -b, -c], [a, 0, c, -b],
                     [b, -c, 0, a], [c, b, -a, 0]], dtype=object)


def dyads():
    """Each stream is a global timelike geodesic flow with zero divergence."""
    assert len(NORMS) == 24
    cols = []
    for speed in SPEEDS:
        for n in NORMS:
            assert sum(x*x for x in n) == 1
            J = right_action(n)
            # V(x) = J x / R. Skew symmetry gives an isometry flow on
            # the sphere of radius R. J^2=-I gives normal acceleration.
            assert np.array_equal(J.T, -J)
            assert np.array_equal(J@J, -IDENTITY)
            covector = np.array([Q(-1), *(speed*x for x in n)], dtype=object)
            assert covector @ G_METRIC @ covector == speed**2 - 1 < 0
            cols.append(np.outer(covector, covector))
    return cols


def exact_rank(directions):
    """Rational elimination on the ten independent entries of each dyad."""
    pivots = {}
    for mat in directions:
        row = [mat[i, j] for i in range(4) for j in range(i, 4)]
        for k in range(len(row)):
            u = row[k]
            if not u:
                continue
            if k not in pivots:
                pivots[k] = [x/u for x in row]
                break
            row = [x-u*y for x, y in zip(row, pivots[k])]
    return len(pivots)


def mixture(shells, columns):
    # Weights refer to dyads with time component -1. For unit four-velocities
    # the rest densities are smaller by a factor 1-speed^2.
    weights = [weight/len(NORMS) for weight in shells for _ in NORMS]
    assert min(weights) > 0
    tensor = sum(w*h for w, h in zip(weights, columns, strict=True))
    energy = sum(shells)
    pressure = sum(w*b*b for w, b in zip(shells, SPEEDS))/3
    assert np.array_equal(tensor, diagonal(energy, pressure))
    assert energy > 3*pressure > 0
    return tensor, weights


def circle(K):
    """A fixed-radius loop in a totally geodesic two-sphere."""
    r = pi/(6*sqrt(5))
    c = cos(sqrt(float(K))*r)
    angle = 2*pi*(1-c)
    assert 0 < angle < pi
    # In the polar orthonormal frame the connection rotates by
    # -cos(sqrt(K)*r) per unit azimuth. The third spatial normal is fixed.
    steps = 128
    step = -2*pi*c/steps
    R = np.array([[cos(step), -sin(step), 0],
                  [sin(step), cos(step), 0], [0, 0, 1]])
    U = np.linalg.matrix_power(R, steps)
    np.testing.assert_allclose(U.T@U, np.eye(3), atol=1e-13)
    W = 1 + 2*cos(angle)
    assert abs(np.trace(U)-W) < 1e-13
    return r, angle, W


def tilt(T, v):
    x = np.array([Q(1), *v], dtype=object)
    denom = -(x @ G_METRIC @ x)
    assert denom > 0
    return x@T@x - denom*T[0, 0]


def tilts():
    axis = np.diag([Q(1, 4)]*3)
    for e in axis:
        yield e
        yield -e
    for i, j in ((0, 1), (0, 2), (1, 2)):
        yield axis[i] + axis[j]


def main():
    columns = dyads()
    rank = exact_rank(columns)
    assert rank == 10
    rows, traces, totals, readings = [], [], [], []
    for K, shell_a, shell_b in CASES:
        G = einstein(K)
        A, wa = mixture(shell_a, columns)
        B, wb = mixture(shell_b, columns)
        T = A+B
        assert np.array_equal(T, diagonal(Q(9, 2), Q(1, 2)))
        assert np.array_equal(G+6*G_METRIC, A+3*B)
        totals.append([x+y for x, y in zip(wa, wb)])
        swapped = B+3*A
        residual = G+6*G_METRIC-swapped
        assert np.array_equal(residual, 2*(B-A))
        assert bool(np.any(residual)) == (K != 5)
        other_K = 10-K
        assert np.array_equal(einstein(other_K)+6*G_METRIC, swapped)
        r, angle, trace = circle(K)
        traces.append(trace)
        case = []
        for v in tilts():
            speed2 = v@v
            dG, dT = tilt(G, v), tilt(T, v)
            assert dG == 2*K*speed2 and dT == 5*speed2
            assert dG == tilt(A, v)+3*tilt(B, v)
            case.append((dG, dT))
            rows.append([K, *shell_a, *shell_b, A[0, 0], A[1, 1],
                         B[0, 0], B[1, 1], T[0, 0], T[1, 1],
                         rank, *v, dG, dT, residual[0, 0], residual[1, 1],
                         other_K, *(f"{x:.12f}" for x in (r, angle, trace))])
        readings.append(case)
        print(f"K={K}  T=(9/2,1/2,1/2,1/2)  loop trace={trace:.12f}"
              f"  K after sector exchange={other_K}")
    assert totals[0] == totals[1] and len(totals[0]) == 48
    assert traces[0] < traces[1]
    assert len(rows) == 18
    for (g1, t1), (g2, t2) in zip(*readings, strict=True):
        assert g1 != g2 and t1 == t2
    with Path(__file__).with_name("sector.csv").open(
            "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["K", "A_slow", "A_fast", "B_slow", "B_fast",
                         "A_density", "A_pressure", "B_density", "B_pressure",
                         "T_density", "T_pressure", "dyad_rank", "vx", "vy", "vz",
                         "dG", "dT", "exchange_residual_00", "exchange_residual_11",
                         "K_after_exchange", "circle_radius", "angle", "loop_trace"])
        writer.writerows(rows)
    print("PASS  48 matching unlabelled streams, rank 10, 9 tilt contrasts,"
          " 2 loops and 2 exchange tests.")


if __name__ == "__main__":
    main()
