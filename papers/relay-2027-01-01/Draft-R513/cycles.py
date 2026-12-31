"""Synthetic checks for Orientation.md. Run python -B cycles.py with NumPy."""

from fractions import Fraction as F
from itertools import product
from math import cos, pi, prod, sin, sqrt
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np


TOL = 1e-12
I = np.eye(2, dtype=complex)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1]).astype(complex)
AXES = (X, Y, Z)
PAULIS = (I, *AXES)


def check(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=0)


def inner(a, b):
    z = np.vdot(a, b)
    check(z.imag, 0)
    return float(z.real)


def meeting(left, right):
    """Inputs are the normalized neutral, three contrasts and orientation."""
    costs = [1 - inner(a, b) for a, b in zip(left, right, strict=True)]
    score = sum(costs[1:4]) - 2 * costs[0]
    if score + TOL < costs[4]:
        raise AssertionError((score, costs[4]))
    return score


def edge(m, k):
    """Use full matrices, including the untouched sites and the extra qubit."""
    size = 2 ** (m + 1)
    sign = -1 if k == m - 1 else 1
    h = cos(k * pi / m) * Z + sin(k * pi / m) * X
    slots = [k, (k + 1) % m]
    order = slots + [i for i in range(m) if i not in slots] + [m]
    rows = np.argsort(order)
    perm = np.concatenate([rows, rows + m + 1])

    def layout(r, s):
        z = np.kron(np.kron(r, np.eye(2 ** (m - 2))), s)
        return z.reshape([2] * (2 * m + 2)).transpose(perm).reshape(size, size)

    def lift(r, conjugate):
        return layout(r, (I + h) / 2) + layout(conjugate, (I - h) / 2)

    def prepare(r):
        return (4 / size) * lift(r, r.T)

    # Trace and overlap on a complete real orthonormal Hermitian basis.
    basis = [np.kron(a, b) / 2 for a, b in product(PAULIS, repeat=2)]
    embedded = np.array([prepare(r) for r in basis])
    check(np.trace(embedded, axis1=1, axis2=2), [np.trace(r) for r in basis])
    flat = embedded.reshape(16, -1)
    check(flat.conj() @ flat.T, np.eye(16) * (4 / size))

    # Non-real joint control. The transpose block must receive the conjugate.
    u = (1j ** np.outer(np.arange(4), np.arange(4))) / 2
    control = lift(u, u.conj())
    check(control.conj().T @ control, np.eye(size))
    check(control @ embedded @ control.conj().T,
          np.array([prepare(u @ r @ u.conj().T) for r in basis]))

    def label(a, b):
        return prepare(np.kron(a, b if sign == 1 else b.T))

    w = label(I / 2, I / 2)
    check(w, np.eye(size) / size)
    endpoints = []
    for site in range(2):
        contrasts = []
        for axis in AXES:
            pair = []
            for outcome in (1, -1):
                args = [I / 2, I / 2]
                args[site] = (I + outcome * axis) / 2
                pair.append(label(*args))
            contrasts.append((pair[0] - pair[1]) / 2)
        a, b, c = (size * v for v in contrasts)
        chi = -1j * a @ b @ c
        check(chi, chi.conj().T)
        check(chi @ chi, np.eye(size))
        data = [sqrt(size) * z for z in (w, *contrasts, w @ chi)]
        check([inner(z, z) for z in data], np.ones(5))
        endpoints.append(data)
    check(endpoints[0][4], sign * endpoints[1][4])
    return endpoints


def cycles():
    print("Negative cycles in full complex matrices")
    for m in range(3, 7):
        ring = [edge(m, k) for k in range(m)]
        costs = []
        for k in range(m):
            left, right = ring[k - 1][1], ring[k][0]
            check([inner(a, b) for a, b in zip(left[:4], right[:4], strict=True)],
                  [1, 1, cos(pi / m), 1])
            costs.append(meeting(left, right))
        total = sum(costs)
        check(total, m * (1 - cos(pi / m)))
        print(f"m={m}  matrix size={2 ** (m+1):3d}  cost={total:.10f}  equality")


def unequal():
    rng = np.random.default_rng(512)

    def fixture():
        v, _ = np.linalg.qr(rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6)))
        d = rng.uniform(size=3)
        d[rng.integers(3)] = 0
        d /= np.linalg.norm(d) * sqrt(2)
        signs = rng.choice([-1, 1], size=3)
        # Independent weighted copies with one zero eigenspace and two
        # arbitrary handednesses. A and h use exactly the same neutral.
        data = [v @ np.kron(np.diag(d * s), p) @ v.conj().T
                for p, s in ((I, 1), (X, 1), (Y, signs), (Z, 1), (I, signs))]
        check([inner(z, z) for z in data], np.ones(5))
        return data

    for _ in range(64):
        left, right = fixture(), fixture()
        if inner(left[0], right[0]) >= 1 - TOL:
            raise AssertionError("Equal neutral records in unequal-record check")
        meeting(left, right)
    print("Unequal neutral records: 64 pairs in dimension 6 passed (seed 512)")


def route_tests():
    print("Reference tests: predicted singlet value p, six-state transpose score f")
    swap = np.eye(4)[[0, 2, 1, 3]]
    singlet = np.array([0, 1, -1, 0]) / sqrt(2)
    units = [np.outer(a, b) for a, b in product(I, repeat=2)]

    def route(edges):
        def act(r):
            for sign, visibility in edges:
                out = swap @ np.kron(r, I / 2) @ swap.T
                r = np.trace(out.reshape(2, 2, 2, 2), axis1=0, axis2=2)
                if sign < 0:
                    r = r.T
                v = float(visibility)
                r = v * r + (1 - v) * np.trace(r) * I / 2
            return r
        return act

    def test(name, act, tr_jm, expect_cp):
        # Apply the linear extension to the second half of |Phi+><Phi+|.
        choi = sum(np.kron(u, act(u)) for u in units) / 2
        check(choi, choi.conj().T)
        check(np.trace(choi), 1)
        p = (1 - tr_jm) / 4
        check(singlet @ choi @ singlet, float(p))
        cp = bool(np.linalg.eigvalsh(choi)[0] >= -TOL)
        if cp != expect_cp:
            raise AssertionError(name)
        probes = [(I + s * a) / 2 for a in AXES for s in (1, -1)]
        f = F(1, 2) + tr_jm / 6
        check(sum(inner(r.T, act(r)) for r in probes) / 6, float(f))
        if p != 1 - F(3, 2) * f:
            raise AssertionError(name)
        print(f"{name}: p={p}  f={f}  CP={cp}")

    for name, signs, visibility in (
        ("positive loop", (1, -1, -1), F(1)),
        ("negative loop", (1, 1, -1), F(1)),
        ("negative threshold", (-1,), F(1, 3)),
        ("negative triangle", (1, 1, -1), F(3, 5)),
        ("positive triangle", (-1, 1, -1), F(3, 5)),
        ("complete erasure", (-1,), F(0)),
    ):
        v = visibility ** len(signs)
        negative = prod(signs) < 0
        test(name, route([(s, visibility) for s in signs]),
             (3 if negative else 1) * v, not negative or v <= F(1, 3))

    # Check that the boundary channel equals the physical Pauli mixture.
    boundary = route([(-1, F(1, 3))])
    for u in units:
        check(boundary(u), (u + X @ u @ X + Z @ u @ Z) / 3)

    # Non-unital control, with linear Bloch part diag(1/2, 1/2, 1/4).
    a, b = np.diag([1, 0.5]), np.array([[0, sqrt(0.75)], [0, 0]])
    test("amplitude damping", lambda r: a @ r @ a.T + b @ r @ b.T, F(1, 4), True)

    # A negative triangle with each v=3/5 has a CP loop but no CP edge gauge.
    count = sum(all(s * eps[k] * eps[(k + 1) % 3] > 0
                    for k, s in enumerate((1, 1, -1)))
                for eps in product((-1, 1), repeat=3))
    if count != 0:
        raise AssertionError(count)
    print("Negative triangle at edge visibility 3/5: 0 of 8 gauges make every edge CP")


if __name__ == "__main__":
    cycles()
    unequal()
    route_tests()
    print("Synthetic checks complete. Absolute tolerance 1e-12. No hardware data.")
