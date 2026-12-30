"""R434. Direct two-register checks in the order 1, 2, 1', 2'."""
from itertools import product
from math import comb

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
axes = (X, Y, Z)
paulis = (I,) + axes
eye4 = np.eye(4, dtype=complex)
eye16 = np.eye(16, dtype=complex)


def tensor(*factors):
    result = np.ones((1, 1), complex)
    for factor in factors:
        result = np.kron(result, factor)
    return result


def matched(k):
    return np.kron(k, eye4) + np.kron(eye4, k)


def swap(i):
    """Independent construction by permuting computational states."""
    result = np.zeros((16, 16), complex)
    for col in range(16):
        bits = list(format(col, "04b"))
        bits[i], bits[i + 2] = bits[i + 2], bits[i]
        result[int("".join(bits), 2), col] = 1
    return result


def bracket(b, a):
    return b @ a - a @ b


def op(a):
    return np.linalg.norm(a, ord=2)


def hs2(a):
    return np.vdot(a, a).real / a.shape[0]


def assert_close(a, b):
    np.testing.assert_allclose(a, b, atol=1e-10, rtol=0)


def nullity(generators):
    """Compute the common kernel of vec(A B - B A) in column order."""
    gram = np.zeros((256, 256), complex)
    for a in generators:
        matrix = np.kron(eye16, a) - np.kron(a.T, eye16)
        gram += matrix.conj().T @ matrix
    eig = np.linalg.eigvalsh(gram)
    # Keep a wide numerical gap between the classified eigenspaces.
    assert np.all((np.abs(eig) < 1e-9) | (eig > 1e-5))
    return int(np.count_nonzero(np.abs(eig) < 1e-9))


def twirl(b, site):
    cycle = (I - 1j * (X + Y + Z)) / 2
    result = np.zeros_like(b)
    for j, p in product(range(3), paulis):
        u = np.linalg.matrix_power(cycle, j) @ p
        uu = tensor(u, I, u, I) if site == 0 else tensor(I, u, I, u)
        result += uu @ b @ uu.conj().T
    return result / 12


def main():
    fields = [matched(np.kron(x, y))
              for p in axes for x, y in ((p, I), (I, p))]
    pairs = [matched(np.kron(x, y)) for x, y in product(axes, repeat=2)]
    edge = matched(np.kron(Z, Z))
    s1, s2 = swap(0), swap(1)
    w = s1 @ s2
    for a in fields:
        for s in (s1, s2):
            assert_close(bracket(s, a), 0)
    for a in fields + pairs:
        assert_close(bracket(w, a), 0)

    print("Two copies of two qubits, no helper. Complex commutant dimensions")
    families = (
        ("ZZ alone", [edge], 96),
        ("Independent fields", fields, 4),
        ("Fields and ZZ", fields + [edge], 2),
        ("All nine pair products", pairs, 2),
        ("Fields and all pair products", fields + pairs, 2),
    )
    for label, family, expected in families:
        value = nullity(family)
        assert value == expected
        print(label, value)

    bad = bracket(s1 + s2, edge)
    v = eye16[:, int("0011", 2)]
    assert_close(bad @ v, 4 * (s1 + s2) @ v)
    assert_close(np.linalg.norm(bad @ v) ** 2, 32)
    assert_close(op(bad), 8)
    print("Local sum against ZZ. Squared witness norm 32, operator norm 8")

    # Project in the full four-qubit Pauli basis, independently of (5).
    pieces = [np.zeros_like(w) for _ in range(5)]
    for labels in product(range(4), repeat=4):
        p = tensor(*(paulis[j] for j in labels))
        degree = sum(j != 0 for j in labels)
        pieces[degree] += p * (np.vdot(p, w) / 16)
    assert_close(sum(pieces), w)
    assert_close(pieces[0], eye16 / 4)
    print("Largest support k and squared normalized distance of W")
    for k in range(5):
        residual = w - sum(pieces[:k + 1])
        expected = sum(comb(2, j) * 3**j for j in range(k // 2 + 1, 3)) / 16
        assert_close(hs2(residual), expected)
        print(k, f"{expected:.4f}")

    # For a helper, compress the register factors on both sides of (4).
    c = X + 2 * Y + 2 * Z
    d = 2 * I - Z
    b = np.kron(eye16, d) + np.kron(w, c)
    local = np.kron(eye16, d) + np.kron(s1 + s2, Y) + np.kron(pieces[2], X)
    assert_close((b - local).reshape(16, 2, 16, 2)[12, :, 3, :], c)
    assert_close(op(b - np.kron(eye16, d)), 3)
    assert op(b - local) >= 3 - 1e-10
    for k in range(4):
        trial = np.kron(eye16, d) + np.kron(sum(pieces[:k + 1]), c)
        assert_close(hs2(b - trial), hs2(c) * hs2(w - sum(pieces[:k + 1])))
    print("Two-level helper. Sharp operator distance 3 for every k below 4")

    # Exercise the finite averaging and the block estimates in Section 4.
    a = np.pi * np.sqrt(3) / 2
    plus = np.array([0, 1, 1, 0]) / np.sqrt(2)
    minus = np.array([0, 1, -1, 0]) / np.sqrt(2)
    probes = {}
    for t, u in product((1, -1), repeat=2):
        p = plus if t == 1 else minus
        q = plus if u == 1 else minus
        probes[t, u] = np.kron(p, q).reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).ravel()
    for t, u in probes:
        assert_close(edge @ probes[t, u], 2 * probes[-t, -u])
    near = 2 * eye16 + 0.3 * w + 0.002 * s1 + 0.001 * tensor(X, Y, I, Z)
    for test in (near, s1 + s2, w, eye16 + 0.1 * tensor(X, I, Y, Z)):
        ef = max(op(bracket(test, f)) for f in fields)
        ee = op(bracket(test, edge))
        budget = (ee + 8 * a * ef) / 2
        b0 = twirl(twirl(test, 0), 1)
        assert op(b0 - test) <= 2 * a * ef + 1e-10
        for f in fields:
            assert_close(bracket(b0, f), 0)
        values = [np.vdot(q, b0 @ q) for q in (probes[1, 1], probes[1, -1])]
        ref = sum(values) * eye16 / 2 + (values[0] - values[1]) * w / 2
        assert op(b0 - ref) <= budget + 1e-10
        assert op(test - ref) <= 2 * a * ef + budget + 1e-10
    print("Field averaging, edge transitions and approximate block bounds passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    main()
