"""R299. Repeated complete dephasing with no reset of the private system.

Requires NumPy. The history Gram check examines all basis strings at
the stated horizons. The feedback checks separately evolve full states.
"""

from itertools import permutations, product
from math import ceil, factorial, sqrt

import numpy as np


def check(a, b):
    np.testing.assert_allclose(a, b, rtol=0., atol=3.e-11)


def tensor(matrices):
    a = np.ones((1, 1), complex)
    for b in matrices:
        a = np.kron(a, b)
    return a


def shift(q):
    return np.roll(np.eye(q), 1, axis=0)


def fourier(q):
    return np.exp(2j*np.pi*np.outer(np.arange(q), np.arange(q))/q)/sqrt(q)


def move(q, cells):
    d = q**cells
    op = np.zeros((d, d))
    for j in range(d):
        op[(j % q)*(d//q) + (j//q), j] = 1
    return op


def two_pass(q, n, k):
    """The rightmost k cells are used twice and start mixed."""
    cells = n-k
    assert 0 <= k <= n//2
    update = move(q, cells)
    controls = [np.kron(np.linalg.matrix_power(shift(q), a) @ fourier(q),
                        np.eye(q**(cells-1))) @ update
                for a in range(q)]
    omega = tensor([np.ones((q, 1))/sqrt(q)]*(cells-k)
                   + [np.eye(q)/sqrt(q)]*k)
    return controls, omega


def one_pass(q, n):
    """Alphabet q^2, all cells visited once, both Weyl indices per use."""
    d = q**n
    phase = np.diag(np.exp(2j*np.pi*np.arange(q)/q))
    controls = [np.kron(np.linalg.matrix_power(shift(q), a)
                        @ np.linalg.matrix_power(phase, b),
                        np.eye(q**(n-1))) @ move(q, n)
                for a, b in product(range(q), repeat=2)]
    return controls, np.eye(d)/sqrt(d)


def rows(v, omega, n):
    states = [omega]
    for _ in range(n):
        states = [a @ x for x in states for a in v]
    return np.array(states).reshape(len(states), -1)


def verify(v, omega, n, extra=1):
    q = len(v)
    d, r = omega.shape
    assert d*r == q**n
    check(omega.conj().T @ omega, np.eye(r)/r)
    for a in v:
        check(a.conj().T @ a, np.eye(d))
    for j in range(1, n+1):
        history = rows(v, omega, j)
        check(history @ history.conj().T, np.eye(q**j))
    # Fresh equal superpositions. Nonzero lab eigenvalues are the
    # nonzero eigenvalues of the smaller private density matrix.
    history = rows(v, omega, n+extra)
    private = history.conj().T @ history / len(history)
    check(private, np.eye(d*r)/(d*r))
    nonzero = np.linalg.eigvalsh(private)
    dist = .5*(sum(abs(nonzero-1/len(history))) + 1-d*r/len(history))
    check(dist, 1-q**(-extra))
    print(f"d={q}  N={n}  active={d:2d}  reference={r:2d}"
          f"  words={d*r:3d}  extra={extra}  distance={dist:.6f}")


def feedback(v, omega, gates, psi):
    """The lab holds the signal and a coherent private workspace."""
    d, e = len(v), omega.shape[0]
    m = len(psi)//d
    actual = np.kron(np.outer(psi, psi.conj()), omega @ omega.conj().T)
    ideal = np.outer(psi, psi.conj())
    call = np.zeros_like(actual)
    mask = np.zeros_like(ideal)
    for j, a in enumerate(v):
        p = np.diag(np.repeat(np.eye(d)[j], m))
        call += np.kron(p, a)
        mask += p.diagonal()[:, None]*p.diagonal()[None, :]
    check(call.conj().T @ call, np.eye(len(call)))
    for gate in gates:
        joint = call @ np.kron(gate, np.eye(e))
        actual = joint @ actual @ joint.conj().T
        ideal = (gate @ ideal @ gate.conj().T)*mask
        full = actual.reshape(d*m, e, d*m, e)
        check(np.trace(full, axis1=1, axis2=3), ideal)
    return np.trace(full, axis1=0, axis2=2)


def coherent_tests():
    plus = np.ones(2)/sqrt(2)
    v, omega = two_pass(2, 2, 1)
    final = feedback(v, omega, [np.eye(2), fourier(2)], plus)
    check(final, np.diag([1., 0.]))
    rng = np.random.default_rng(299)
    for d, n, k in [(2, 4, 2), (3, 3, 1), (2, 3, 0)]:
        v, omega = two_pass(d, n, k)
        for _ in range(8):
            shape = (d*2, d*2)
            gates = [np.linalg.qr(rng.normal(size=shape)
                                  + 1j*rng.normal(size=shape))[0]
                     for _ in range(n)]
            feedback(v, omega, gates, np.eye(d*2)[0])
    print("24 coherent feedback circuits passed at every prefix.")
    print("Two-use qubit feedback left the mixed private cell pure.")


def arithmetic():
    # The final binary split of the four prefixes cannot fit into
    # dimension three, even with a three-dimensional purification.
    assert ceil(sqrt(8)) == 3
    assert all(4 > r*(3//2) for r in (1, 2, 3))
    print("Three qubit calls need 4 active levels even though ceil(sqrt(8))=3.")


def alternating_probe(g, d=2):
    # A controlled private unitary with two different energy blocks.
    # Its diagonal signal blocks conserve the two environmental energies.
    rng = np.random.default_rng(100+g)
    length = 1
    while d**length < 2*g:
        length += 1
    labels = list(product(range(d), repeat=length))[:2*g]
    controls = []
    for _ in range(d):
        unitary = np.zeros((g+1, g+1), complex)
        shape = (g, g)
        unitary[:g, :g] = np.linalg.qr(rng.normal(size=shape)
                                       + 1j*rng.normal(size=shape))[0]
        unitary[g, g] = np.exp(1j*rng.normal())
        check(unitary.conj().T @ unitary, np.eye(g+1))
        controls.append(unitary)
    amplitudes = np.zeros_like(controls[0])
    words = set()
    for p in permutations(range(2*g)):
        inversions = sum(a > b for i, a in enumerate(p) for b in p[i+1:])
        word = tuple(a for i in p for a in labels[i])
        assert word not in words
        words.add(word)
        m = np.eye(g+1)
        for j in word:
            m = controls[j] @ m
        amplitudes += (-1)**inversions * m
    assert len(words) == factorial(2*g)
    check(amplitudes/len(words), 0.)
    print(f"Degeneracy {g}  calls={length*2*g:2d}  "
          f"forbidden probability=0  fresh probability=1/{len(words)}")


if __name__ == "__main__":
    for args in [(2, 2, 1), (2, 3, 1), (2, 4, 0), (2, 4, 1),
                 (2, 4, 2), (3, 4, 2), (2, 6, 3)]:
        verify(*two_pass(*args), args[1], extra=2 if args[0] == 2 else 1)
    verify(*one_pass(2, 3), 3)
    verify(*one_pass(3, 2), 2)
    coherent_tests()
    arithmetic()
    for g in (1, 2, 3):
        alternating_probe(g)
