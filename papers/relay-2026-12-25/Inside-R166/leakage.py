"""R166. Synthetic matrix checks of the visible echo and multiplicity tests.

Run with Python 3.10+ and NumPy, with assertions enabled. No device data.
"""
from fractions import Fraction as Fr
from itertools import product
from math import factorial, pi, sqrt
import numpy as np

I, X, Y, Z = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]],
                       [[1, 0], [0, -1]]], dtype=complex)
atol = 2e-10


def check(a, b):
    np.testing.assert_allclose(a, b, atol=atol, rtol=atol)


def tau(x):
    return np.trace(x) / len(x)


def norm_sq(x):
    return np.vdot(x, x).real / len(x)


def kron(factors):
    w = np.eye(1)
    for a in factors:
        w = np.kron(w, a)
    return w


def hermitian(size, rng):
    a = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    return (a + a.conj().T) / (2 * sqrt(size))


def evolve(k, s):
    w, v = np.linalg.eigh(k)
    return (v * np.exp(1j * s * w)) @ v.conj().T


# Row-major flattening of matrices. Conjugation and commutation on matrix space.
def adjoint_action(u):
    return np.kron(u, u.conj())


def derivation(h):
    eye = np.eye(len(h))
    return np.kron(h, eye) - np.kron(eye, h.T)


def build_projection(n, m):
    d = 2**n
    h = d * m
    unit = np.eye(h*h)
    e = unit.copy()
    for j in range(n):
        term = np.zeros_like(e, dtype=complex)
        for a in (X, Y, Z):
            op = kron([a if k == j else I for k in range(n)] + [np.eye(m)])
            l = derivation(op)
            term += l @ l
        e = e @ (unit - term / 8)

    hidden_units = np.eye(m*m).reshape(m*m, m, m)
    basis = np.array([np.kron(np.eye(d), a).ravel() / sqrt(d) for a in hidden_units])
    check(e, basis.T @ basis.conj())
    check(tau(e), 1 / d**2)
    paulis = np.array([kron(list(row) + [np.eye(m)])
                       for row in product((I, X, Y, Z), repeat=n)])
    check(e, sum(adjoint_action(p) for p in paulis) / d**2)
    return e, paulis


def interaction(k, d, m):
    a = k.reshape(d, m, d, m)
    v = np.trace(a, axis1=1, axis2=3) / m
    b = np.trace(a, axis1=0, axis2=2) / d
    return (k - np.kron(v, np.eye(m)) - np.kron(np.eye(d), b)
            + tau(k) * np.eye(d*m))


def purity(u, d, m):
    reshuffled = u.reshape(d, m, d, m).transpose(0, 2, 1, 3).reshape(d*d, m*m)
    singular = np.linalg.svd(reshuffled / sqrt(d*m), compute_uv=False)
    check(sum(singular**2), 1)
    return sum(singular**4)


def echo(u, a, b):
    # Every ordered choice of initial A and final B. Physical motion is u^dagger.
    moving_b = u @ b @ u.conj().T
    amp = np.einsum("iab,jba->ij", a, moving_b) / len(u)
    baseline = u.conj().T
    driven = b[-1] @ baseline @ a[1]
    check(np.vdot(baseline, driven) / len(u), amp[1, -1])
    return len(a) * np.mean(abs(amp)**2)


def tests_matrices(rng):
    count = 0
    for n, m in product((1, 2), (1, 2, 3, 4)):
        d = 2**n
        e, paulis = build_projection(n, m)
        # Independently rotated bases give further exact finite twirls.
        a = np.kron(evolve(hermitian(d, rng), 1), np.eye(m)) @ paulis
        b = paulis @ np.kron(evolve(hermitian(d, rng), 1), np.eye(m))
        k = hermitian(d*m, rng)
        l = derivation(k)
        coupling = norm_sq(interaction(k, d, m))
        check(d**2 * norm_sq(l @ e - e @ l) / 4, coupling)
        half = np.ptp(np.linalg.eigvalsh(k)) / 2
        for s in (0.315 / half, 1.3 / half):
            u = evolve(k, s)
            v = adjoint_action(u)
            c = d**2 * tau(e @ v @ e @ v.conj().T)
            check(c, purity(u, d, m))
            check(c, echo(u, paulis, paulis))
            check(c, echo(u, a, b))
            lo = 2*s**2 * coupling * np.sinc(2*half*s/pi)**2
            hi = 2*s**2 * coupling
            assert lo - atol <= 1-c.real <= hi + atol
            assert c.real + atol >= 1/min(d, m)**2
            count += 1
    print("8 factor sizes. Projection, normalized trace and curvature agree.")
    print(count, "evolutions. Operator purity, two finite echo averages and time bounds agree.")


def active_swap(psi):
    # psi[i,j] indexes the whole active register i and its reference j.
    return np.einsum("ij,kl,kj,il->", psi.conj(), psi.conj(), psi, psi)


def tests_limits(rng):
    _, paulis = build_projection(1, 2)
    k = np.kron(Z, Z)
    for s, expected in ((0, 1), (pi/4, 0.5), (pi/2, 1)):
        u = evolve(k, s)
        check(echo(u, paulis, paulis), expected)
        check(purity(u, 2, 2), expected)
    check(4 * np.mean([abs(tau(p @ p))**2 for p in paulis]), 4)
    swap = np.eye(4)[[0, 2, 1, 3]]
    check(purity(swap, 2, 2), 0.25)
    check(echo(swap, paulis, paulis), 0.25)
    print("ZZ purity at 0, pi/4, pi/2 is 1, 1/2, 1. SWAP purity is 1/4.")
    print("Reusing the same Pauli at zero gives the invalid scaled value 4.")

    base = hermitian(2, rng)
    seq = [(X, 0.37), (Z, 0.18), (Y, 0.26)]
    probs = []
    for m in (1, 2, 3, 4):
        size = 2*m
        h = np.kron(base, np.eye(m)) + np.kron(I, hermitian(m, rng))
        path = np.eye(size)
        for a, t in seq:
            path = evolve(h + np.kron(a, np.eye(m)), -t) @ path
        probs.append(abs(tau(evolve(h, sum(t for _, t in seq)) @ path))**2)
        check(active_swap(path / sqrt(size)), 1 / size)
        check(norm_sq(interaction(h, 2, m)), 0)
    check(probs, probs[0])
    x = (1 + sqrt(3)) / 4
    wrong = np.diag(np.sqrt([x] + [(1-x)/3]*3))
    check(active_swap(wrong), 0.5)
    print("4 silent multiplicities give one history probability and four active purities.")
    print("A nonuniform full-rank four-level seed can mimic purity 1/2.")


def tests_budgets():
    # Exact sufficient tail budgets. exp(4) exceeds its first six terms.
    assert sum(Fr(4**j, factorial(j)) for j in range(6)) > 40
    d, trials, eps, delta = 2, 16384, Fr(1, 8), Fr(1, 256)
    margin = eps / d**2 - 2*delta
    assert margin > 0 and trials * margin**2 / 2 >= 4
    assert 512 * Fr(1, 4*d)**2 / 2 >= 4
    print("Exact sufficient budgets at d=2: 16384 echo shots and 512 active swaps.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this replay.")
    rng = np.random.default_rng(166)
    tests_matrices(rng)
    tests_limits(rng)
    tests_budgets()
    print("PASS. Constructed matrices only.")
