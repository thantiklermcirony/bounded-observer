"""R472. Compare the fourth moment of the full twisted operator to loop costs.

Python 3.11 and NumPy 2.3.3. Each trace divides by its own matrix dimension.
Twists are enumerated exactly as a finite menu, with complex floating arithmetic.
"""

from itertools import combinations, product
from math import fsum

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0, -1.0])
GAMMA = [np.kron(Z, p) for p in (X, Y, Z)] + [np.kron(X, I)]
PLUS = [(np.eye(4) + g) / 2 for g in GAMMA]
MINUS = [(np.eye(4) - g) / 2 for g in GAMMA]


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=2e-10)


def norm2(a):
    return float(np.vdot(a, a).real / len(a))


def pair_cost(u, v):
    return norm2(u @ v - v @ u) / 2


def predicted(a, links):
    return (a*a + 4)**2 + 8*a*a + 6 + fsum(
        pair_cost(u, v) for u, v in combinations(links, 2)
    )


def fourth(a, links, order):
    """Compute mean tr[(D* D)^2] directly, with order=1 for no twists."""
    n = len(links[0])
    assert len(links) == 4
    for u in links:
        check(u.conj().T @ u, np.eye(n))
    roots = np.exp(2j * np.pi * np.arange(order) / order)
    shifts = [
        [np.kron(p, z*u) + np.kron(m, (z*u).conj().T) for z in roots]
        for p, m, u in zip(PLUS, MINUS, links)
    ]
    base = a * np.eye(4*n)
    values = []
    for choice in product(*shifts):
        d = base - sum(choice)
        values.append(norm2(d.conj().T @ d))
    return fsum(values) / len(values)


def random_unitary(rng, n):
    a = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n))
    q, r = np.linalg.qr(a)
    diag = np.diag(r)
    return q * (diag / np.abs(diag))


def ring_links(side):
    """Four independent shifts on a periodic box with side**4 sites."""
    labels = np.arange(side**4).reshape((side,)*4)
    eye = np.eye(labels.size)
    return [eye[np.roll(labels, 1, axis=j).ravel()] for j in range(4)]


def main():
    for j, k in product(range(4), repeat=2):
        g, h = GAMMA[j], GAMMA[k]
        check(g, g.conj().T)
        check(g @ h + h @ g, 2 * (j == k) * np.eye(4))

    rng = np.random.default_rng(472)
    v = random_unitary(rng, 5)
    commuting = [
        (v * np.exp(2j*np.pi*rng.random(5))) @ v.conj().T for _ in range(4)
    ]
    cases = {
        "commuting": commuting,
        "random": [random_unitary(rng, 5) for _ in range(4)],
        "Pauli X,I,I,Z": [X, I, I, Z],
    }
    print("a  links             ternary      predicted      delta T4   binary delta")
    for a in (3, 4):
        for name, links in cases.items():
            blank = links[:3] + [np.eye(len(links[3]))]
            actual = fourth(a, links, 3)
            reference = fourth(a, blank, 3)
            expected = predicted(a, links)
            delta = actual - reference
            cost4 = fsum(pair_cost(u, links[3]) for u in links[:3])
            check(actual, expected)
            check(reference, predicted(a, blank))
            check(delta, cost4)
            binary = fourth(a, links, 2) - fourth(a, blank, 2)
            if name == "commuting":
                check(delta, 0)
                delta = 0.0
            if name.startswith("Pauli"):
                check(delta, 2)
                check(binary, -4)
            print(f"{a}  {name:13s}  {actual:12.6f}   {expected:12.6f}"
                  f"   {delta:11.6f}   {binary:12.6f}")

    print("a  untwisted box side 2   side 3   ternary target")
    small, large = ring_links(2), ring_links(3)
    for a in (3, 4):
        two = fourth(a, small, 1)
        three = fourth(a, large, 1)
        expected = predicted(a, small)
        check(two, fourth(a, [I]*4, 2))
        check(two - expected, 8*a*a + 18)
        check(three, expected)
        check(fourth(a, small, 3), expected)
        print(f"{a}  {two:20.0f}   {three:6.0f}   {expected:14.0f}")


if __name__ == "__main__":
    main()
