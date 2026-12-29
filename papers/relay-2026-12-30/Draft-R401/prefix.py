"""R401. Finite prefix readers. Run with Python 3, NumPy and SciPy."""

from itertools import product
from math import ceil, log2, pi

import numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy


def near(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=2e-10)


def binary(p, u):
    return (xlogy(p, p / u) + xlogy(1 - p, (1 - p) / (1 - u))) / np.log(2)


def deficit(eigenvalues):
    near(sum(eigenvalues), 1)
    return log2(len(eigenvalues)) + np.sum(xlogy(eigenvalues, eigenvalues)) / np.log(2)


def spectrum(d, p):
    weights = np.full(d, (1.0 - p) / (d - 1))
    weights[0] = p
    return weights


def paths(n):
    """Breadth-first numbering. Tape contains the pilot response and masked signs."""
    for k, *payload in product((-1, 1), repeat=n + 1):
        tape = [k] + [k * x for x in payload]
        path = [0]
        for j, y in enumerate(tape):
            sign = y if j == 0 else y * tape[0]
            assert sign == ([k] + payload)[j]
            path.append(2 * path[-1] + 1 + int(sign == 1))
        yield path


def repeated(a, c, g):
    """Flat index of g equal digits a in base c."""
    return a * ((c**g - 1) // (c - 1))


def cycle(length):
    """Hermitian logarithm of the forward cyclic shift, T=1."""
    e = np.arange(length) * (2 * pi / length)
    f = np.exp(1j * np.outer(np.arange(length), e)) / np.sqrt(length)
    h = (f * e) @ f.conj().T
    near(expm(-1j * h), np.roll(np.eye(length), 1, axis=0))
    return h


def group_hamiltonian(c, g, path):
    indices = repeated(np.array(path), c, g)
    rows, cols = np.meshgrid(indices, indices, indexing="ij")
    return csr_matrix((cycle(len(path)).ravel(), (rows.ravel(), cols.ravel())),
                      shape=(c**g, c**g))


def clocks():
    count = 0
    for n in range(3):
        length = n + 2
        c = 2**length - 1
        assert set().union(*map(set, paths(n))) == set(range(c))
        for r in range(1, 4):
            d = c**r
            for b in range(1, r + 1):
                m = ceil(r / b)
                for path in paths(n):
                    h = csr_matrix((d, d), dtype=complex)
                    for start in range(0, r, b):
                        g = min(b, r - start)
                        hg = group_hamiltonian(c, g, path)
                        h += kron(eye(c**start), kron(hg, eye(c**(r-start-g))))
                    h = h.tocsr()
                    near((h - h.getH()).data, 0)
                    row, col = h.nonzero()
                    changes = sum((row // c**j % c) != (col // c**j % c)
                                  for j in range(r))
                    assert max(changes) == b
                    # Restrict to the tensor of all nontrivial group cycles.
                    # Other blocks replace some nonnegative cycles by zero.
                    orbit = np.array([0])
                    for start in range(0, r, b):
                        g = min(b, r - start)
                        digits = repeated(np.array(path), c, g)
                        orbit = (orbit[:, None] * c**g + digits).ravel()
                    assert len(orbit) == length**m
                    reduced = h[orbit][:, orbit].toarray()
                    near(np.linalg.norm(reduced), np.linalg.norm(h[orbit].data))
                    levels = np.linalg.eigvalsh(reduced)
                    if d <= 64:
                        near(np.ptp(levels), np.ptp(np.linalg.eigvalsh(h.toarray())))
                    near(np.ptp(levels), 2 * pi * m * (1 - 1 / length))
                    marks = repeated(np.array(path), c, r)
                    initial = np.zeros(d, complex)
                    initial[0] = 1
                    powers = initial
                    for _ in range(m):
                        near(powers[marks[1:]], 0)
                        powers = h @ powers
                    assert min(abs(powers[marks[1:]])) > 1e-6
                    states = expm_multiply(-1j * h, initial, start=0, stop=length,
                                           num=length + 1)
                    target = np.zeros_like(states)
                    target[np.arange(length + 1), list(marks) + [0]] = 1
                    near(states, target)
                    for p in (1 / d, 0.6, 0.9, 1.0):
                        weights = spectrum(d, p)
                        near(deficit(weights), binary(p, 1 / d))
                        # Propagate p|0><0|+q(I-|0><0|) by the unitary just computed.
                        q = weights[1]
                        probs = q + (p - q) * abs(states)**2
                        near(np.sum(probs * target.real, axis=1), p)
                        near(probs[-1], weights)
                    count += 1
    print(count, "tape / reader / coupling cases: ticks, recurrence, powers, widths and 4 costs pass.")


def independent():
    checked = 0
    for c in (3, 7, 15, 31):
        for r in range(1, 4):
            d = c**r
            for p in (1 / d, 0.1, 0.6, 0.9, 1.0):
                if p < 1 / d:
                    continue
                s = p**(1 / r)
                weights = np.array([1.])
                for _ in range(r):
                    weights = np.kron(weights, spectrum(c, s))
                near(weights[0], p)
                near(deficit(weights), r * binary(s, 1 / c))
                if r > 1 and 1 / d < p < 1:
                    assert deficit(weights) > binary(p, 1 / d) + 1e-8
                else:
                    near(deficit(weights), binary(p, 1 / d))
                checked += 1
    print(checked, "product preparations: optimum costs and strict interior gap pass.")
    print("n=3, r=2, C=31. Joint success | shared preparation (bits) | independent (bits)")
    for p in (1 / 31**2, 0.5, 0.9, 1.0):
        print(f"{p:.6f}  {binary(p, 1/31**2):.6f}  {2*binary(p**0.5, 1/31):.6f}")
    print(f"Exact stage overhead per reader = {log2(31)-4:.6f} bits.")


def arbitrary_effects():
    """Stress the binary bound with nonprojective POVMs and mixed states."""
    rng = np.random.default_rng(401)

    def complex_matrix(rows, cols):
        return rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))

    checked = 0
    for c in (3, 7):
        for r in (1, 2, 3):
            for _ in range(32):
                effects = [np.eye(2)] * c  # a two-dimensional unread ancilla
                for _ in range(r):
                    v = np.linalg.qr(complex_matrix(2 * c, 2))[0].reshape(c, 2, 2)
                    effects = [np.kron(e, w.conj().T @ w) for e, w in zip(effects, v)]
                u = np.array([np.trace(e).real / len(e) for e in effects])
                assert np.sum(u**(1 / r)) <= 1 + 1e-11 and u.min() <= c**(-r) + 1e-11
                a = u.argmin()
                d = len(effects[a])
                z = complex_matrix(d, d)
                state = z @ z.conj().T
                state /= np.trace(state)
                p = np.trace(state @ effects[a]).real
                assert deficit(np.linalg.eigvalsh(state)) + 1e-10 >= binary(p, u[a])
                checked += 1
    print(checked, "seeded quantum examples: trace weights and binary data processing pass.")


def limits():
    # One reader, one payload sign, two possible continuations of a fixed pilot.
    paths_a, paths_b = list(paths(1))[:2]
    ha, hb = [group_hamiltonian(7, 1, path).toarray() for path in (paths_a, paths_b)]
    half_a, half_b = [expm(-0.5j * h)[:, 0] for h in (ha, hb)]
    leak_a, leak_b = [abs(v[paths_a[-1]])**2 for v in (half_a, half_b)]
    near([leak_a, leak_b], [1 / 9, 0])
    print("Same pilot, different final letter: one future label at T/2 has probabilities 1/9 and 0.")
    scaled = 0.75 * ha
    success = [abs(expm(-1j * t * scaled)[a, 0])**2 for t, a in enumerate(paths_a)]
    near(min(success), 4 / 9)
    near(np.ptp(np.linalg.eigvalsh(scaled)), pi)
    assert log2(7) > binary(4 / 9, 1 / 7)
    print("Extra preparation: pure launch with scaled generator gives p=4/9 and WT=pi < 4pi/3.")


if __name__ == "__main__":
    clocks()
    independent()
    arbitrary_effects()
    limits()
