"""R501. Construct a finite device and read it only through powers of one unitary.

Run with Python 3.10+, NumPy and SciPy. Example: python device.py
The numerical tests use exact-model synthetic devices, not experimental data.
"""

from dataclasses import dataclass
from math import floor, sqrt

import numpy as np
from scipy.linalg import block_diag
from scipy.spatial.transform import Rotation


X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1.0, -1.0])
I2 = np.eye(2)
TOL = 2e-10


def check(actual, expected, what):
    """Keep checks active even when Python runs with -O."""
    np.testing.assert_allclose(actual, expected, rtol=0, atol=TOL,
                               equal_nan=False, err_msg=what)


def tau(matrix):
    return np.trace(matrix) / matrix.shape[0]


def spin_lift(source, target):
    """Lift the unique proper rotation of two ordered column triples."""
    rotation = np.linalg.solve(source.T, target.T).T
    check(rotation.T @ rotation, np.eye(3), "rotation is orthogonal")
    check(np.linalg.det(rotation), 1, "rotation is proper")
    u, v, w, scalar = Rotation.from_matrix(rotation).as_quat()
    return scalar * I2 - 1j * (u * X + v * Y + w * Z)


def geometry(a, b):
    if not (abs(a) < 1 and 2 * a**2 - 1 < b < 1):
        raise ValueError("The first three directions must be independent.")
    alpha = a * (1 - b) / (1 - a**2)
    beta = (b - a**2) / (1 - a**2)
    r = sqrt((1 - b) * (1 + b - 2 * a**2) / (1 - a**2))
    return alpha, beta, r


def build(a, b, ell, xs):
    """Return a sign A, one tick U, and three targets used only for checking."""
    alpha, beta, r = geometry(a, b)
    k = abs(ell) + 2 * len(xs)
    if not k or any(not -1 <= x <= 1 for x in xs):
        raise ValueError("A nonempty multiplicity space and -1 <= x <= 1 are required.")

    # Independent targets for the multiplicity involutions and their intertwiner.
    initial, final, turns = [], [], []
    if ell:
        excess = np.sign(ell) * np.eye(abs(ell))
        initial.append(excess)
        final.append(excess)
        turns.append(np.eye(abs(ell)))
    for x in xs:
        initial.append(Z)
        final.append(x * Z + sqrt(1 - x**2) * X)
        c, s = sqrt((1 + x) / 2), sqrt((1 - x) / 2)
        turns.append(np.array([[c, -s], [s, c]]))
    J, Jp, W = block_diag(*initial), block_diag(*final), block_diag(*turns)
    check(W @ J @ W.conj().T, Jp, "multiplicity rotation")

    # Within each sign of J, map (A,B,C) to (B,C,D) with J still unchanged.
    bvec = np.array([1.0, 0, 0])
    cvec = np.array([a, sqrt(1 - a**2), 0])
    identity = np.eye(k)
    controlled = np.zeros((2 * k, 2 * k), dtype=complex)
    for sign in (-1, 1):
        height = np.array([0, 0, sign * r])
        avec = alpha * bvec + beta * cvec + height
        dvec = beta * bvec + alpha * cvec + height
        lift = spin_lift(np.column_stack((avec, bvec, cvec)),
                         np.column_stack((bvec, cvec, dvec)))
        controlled += np.kron(lift, (identity + sign * J) / 2)
    U = np.kron(I2, W) @ controlled
    B = np.kron(X, identity)
    C = np.kron(a * X + sqrt(1 - a**2) * Y, identity)
    A = alpha * B + beta * C + r * np.kron(Z, J)
    D = beta * B + alpha * C + r * np.kron(Z, Jp)
    check(U.conj().T @ U, np.eye(2 * k), "unitarity")
    check(A, A.conj().T, "Hermitian input")
    check(A @ A, np.eye(2 * k), "binary input")
    return A, U, (B, C, D)


@dataclass(frozen=True)
class Record:
    h: float
    g: np.ndarray
    variance: np.ndarray


def observe(A, U):
    """No labels, rotations or sector information enter the observed record."""
    later = []
    for j in (1, 2, 3):
        power = np.linalg.matrix_power(U, j)
        later.append(power @ A @ power.conj().T)
    h = tau(A @ later[0] @ later[1]).imag
    products = [A @ probe for probe in later]
    g = np.array([tau(pair).real for pair in products])
    fourth = np.array([tau(pair @ pair).real for pair in products])
    variance = (1 + fourth) / 2 - g**2
    for pair, mean, var in zip(products, g, variance):
        residual = (pair + pair.conj().T) / 2 - mean * np.eye(len(A))
        check(tau(residual @ residual), var, "variance from centered anticommutator")
    return Record(h, g, variance), later


def bounds(k, eta, rho):
    if abs(eta) == 1:
        check(rho, 1, "pure orientation fixes the third return")
        return 0.0, 0.0
    s = k * (1 - rho) / 4
    fraction = s - floor(s)
    lower = abs(eta) * (1 - rho)**2 / (1 - abs(eta))
    upper = 1 - rho**2 - 8 * fraction * (1 - fraction) / k
    return lower, upper


def recurrence(A, U, observed, steps=80):
    """Predict 80 successive operators from the first three and two returns."""
    a, b = observed.g[:2]
    alpha, beta, _ = geometry(a, b)
    predicted = [A]
    power = np.eye(len(A))
    for j in range(1, steps + 3):
        power = power @ U
        actual = power @ A @ power.conj().T
        if j < 3:
            predicted.append(actual)
            continue
        p, q, t = predicted[-3:]
        forecast = p + (alpha - beta) * (t - q)
        check(actual, forecast, f"operator recurrence at lag {j}")
        check(tau(A @ actual @ A @ actual).real + 1,
              2 * tau(A @ actual).real**2, f"scalar pair square at lag {j}")
        predicted.append(forecast)


def verify(a, b, ell, xs):
    A, U, target = build(a, b, ell, xs)
    record, later = observe(A, U)
    check(later, target, "one tick realizes all targets")
    check(record.g[:2], (a, b), "first two returns")
    check(record.variance[:2], (0, 0), "first two pair variances")

    # Normalize using the observed returns rather than construction parameters.
    a1, b1, g3 = record.g
    alpha, beta, r = geometry(a1, b1)
    eta = record.h / (r * sqrt(1 - a1**2))
    rho = (g3 - alpha * b1 - beta * a1) / r**2
    v = record.variance[2] / r**4
    k = len(A) // 2
    check(eta, ell / k, "normalized orientation")
    check(rho, (abs(ell) + 2 * sum(xs)) / k, "normalized third return")
    check(v, (abs(ell) + 2 * sum(x**2 for x in xs)) / k - rho**2,
          "normalized third variance")
    # The exact ratio prevents roundoff in the singular pure-imbalance case.
    lower, upper = bounds(k, ell / k, rho)
    if not (lower - TOL <= v <= upper + TOL):
        raise AssertionError((a, b, ell, xs, lower, v, upper))
    if all(x == 1 for x in xs):
        recurrence(A, U, record)
    return record, eta, rho, v


def test_envelope():
    """At fixed sum s, interpolate from equal y to a corner of the unit cube."""
    count = closed = 0
    for a, b in ((0, 0), (0.4, -0.3), (-0.55, 0.2), (0.71, 0.68)):
        for ell in (-3, -1, 0, 1, 2):
            if ell:
                verify(a, b, ell, [])
                count += 1
                closed += 1
            for m in (1, 2, 4):
                k = abs(ell) + 2 * m
                for s in sorted({0.0, 0.23, 1.0, m / 2, m - 0.31, float(m)}):
                    equal = np.full(m, s / m)
                    corner = np.clip(s - np.arange(m), 0, 1)
                    rho = 1 - 4 * s / k
                    lower, upper = bounds(k, ell / k, rho)
                    for t in (0.0, 0.25, 0.5, 0.75, 1.0):
                        xs = 1 - 2 * ((1 - t) * equal + t * corner)
                        _, _, measured, v = verify(a, b, ell, xs)
                        check(measured, rho, "fixed return along interpolation")
                        check(v, lower + t**2 * (upper - lower),
                              "quadratic interpolation of variance")
                        count += 1
                        closed += int(s == 0)
    return count, closed


def examples():
    print("a=b=0. All entries come from powers of a single unitary per row.")
    print(" d   ell  x          h=eta     g3=rho  variance=v")
    rows = []
    for ell, xs in ((1, [0]), (2, [-1, 1]), (0, [0]), (0, [1]), (0, [-1, 1])):
        record, eta, rho, v = verify(0, 0, ell, xs)
        rows.append((record.h, *record.g, *record.variance))
        d = 2 * (abs(ell) + 2 * len(xs))
        values = [0.0 if abs(z) < TOL else z for z in (eta, rho, v)]
        print(f"{d:2d} {ell:5d}  {str(xs):8s}" + "".join(f"{z:10.6f}" for z in values))
    check(rows[0][:-1], rows[1][:-1], "same orientation, returns and early variances")
    check((rows[0][-1], rows[1][-1]), (2 / 9, 8 / 9), "distinct third variances")
    check(rows[2][:3], rows[3][:3], "same zero orientation and early returns")
    # At a=b=0 the closed recurrence requires D=A. With a single balanced
    # block x=0 every pair variance still vanishes, yet D is orthogonal to A.
    check([rows[2][3], rows[2][-1], rows[3][3], rows[3][-1]], [0, 0, 1, 0],
          "zero orientation permits both failure and closure")
    check(rows[2][:-1], rows[4][:-1], "zero orientation and identical returns")
    check(rows[4][-1], 1, "two balanced blocks can have maximal variance")


if __name__ == "__main__":
    examples()
    count, closed = test_envelope()
    print(f"PASS  {count} grid cases including both signs, zero and pure imbalance.")
    print("PASS  Lower and finite-size upper endpoints and quadratic interpolation.")
    print(f"PASS  {closed} closed grid cases, each with 80 successive operator forecasts.")
    print(f"Absolute tolerance {TOL:g}. Synthetic matrix checks only.")
