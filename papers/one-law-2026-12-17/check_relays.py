"""Checks for LOCAL_CHARTS.md. Run: python check_relays.py (needs numpy).

A relay w = K_m ... K_1 uses one operator from one chart at each step. Its probability is
omega(w^dagger w). The readings fixed by relays are the span of all such w^dagger w.
"""
import itertools
import numpy as np

rng = np.random.default_rng(3)
I = np.eye(2)
X, Y, Z = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def kron(*ms):
    out = np.eye(1)
    for m in ms:
        out = np.kron(out, m)
    return out


def rank(ms):
    v = np.array([m.ravel() for m in ms])
    return np.linalg.matrix_rank(np.hstack([v.real, v.imag]), tol=1e-8)


def fixed(charts, length, real=False, samples=700):
    """Real dimension of the readings fixed by random relays of the given length."""
    out = []
    for _ in range(samples):
        w = np.eye(charts[0][0].shape[0], dtype=complex)
        for _ in range(length):
            c = charts[rng.integers(len(charts))]
            co = rng.normal(size=len(c)) + (0 if real else 1j * rng.normal(size=len(c)))
            k = sum(a * b for a, b in zip(co, c))
            w = k @ w
            w = w / np.linalg.norm(w)
        out.append(w.conj().T @ w)
    return rank(out)


def on(sites, ops, n=3):
    full = [I] * n
    for s, o in zip(sites, ops):
        full[s] = o
    return kron(*full)


# Complex qubits: pair charts in a triangle. One-chart readings miss XXX; relays do not.
pair = lambda s, alg: [on(s, o) for o in itertools.product(alg, repeat=2)]
tri = [pair(s, (I, X, Y, Z)) for s in ((0, 1), (1, 2), (0, 2))]
one, two = fixed(tri, 1), fixed(tri, 3)
report("complex triangle", (one, two) == (37, 64), f"one chart at a time {one}, relays {two}, whole 64")

# Real quantum theory: separate parts miss one reading, overlapping charts miss none.
iY = (1j * Y).real.astype(complex)
R = (I, X, Z, iY)
sep = [[kron(o, I) for o in R], [kron(I, o) for o in R]]
s2 = fixed(sep, 6, real=True)
report("real, separate parts", s2 == 9, f"fixed {s2}, whole 10")
s3 = fixed([pair((0, 1), R), pair((1, 2), R)], 5, real=True)
report("real, overlapping charts", s3 == 36, f"fixed {s3}, whole 36")

# Fermions on three sites, parity-even readings only.
s = (X + 1j * Y) / 2
c = [kron(s, I, I), kron(Z, s, I), kron(Z, Z, s)]
P = kron(Z, Z, Z)
num = lambda j: c[j].conj().T @ c[j]
E = np.eye(8, dtype=complex)


def link(j, k):
    gens = [E, num(j), num(k), num(j) @ num(k), c[j].conj().T @ c[k], c[k].conj().T @ c[j], c[j] @ c[k],
            c[k].conj().T @ c[j].conj().T]
    assert rank(gens) == 8 and all(np.allclose(P @ g, g @ P) for g in gens)
    return gens


sites = fixed([[E, num(j)] for j in range(3)], 6)
links = fixed([link(0, 1), link(1, 2)], 6)
report("fermions, separate sites", sites == 8, f"fixed {sites}, whole 32")
report("fermions, overlapping links", links == 32, f"fixed {links}, whole 32")
com = (c[0].conj().T @ c[1]) @ (c[1].conj().T @ c[2]) - (c[1].conj().T @ c[2]) @ (c[0].conj().T @ c[1])
report("distant hop built from neighbours", np.allclose(com, c[0].conj().T @ c[2]), "[c1'c2, c2'c3] = c1'c3")

# A chart's label stops being a label in a larger chart.
p01, hop = kron(Z, Z, I), c[1].conj().T @ c[2]
report("local label resolved by overlap", all(np.allclose(p01 @ g, g @ p01) for g in link(0, 1))
       and np.allclose(p01 @ hop, -hop @ p01), "parity of sites 1-2 is central there, not in the next chart")

# Agreement on overlaps is not enough even along a chain.
bell = np.eye(2).ravel() / np.sqrt(2)
B = np.outer(bell, bell)
top = np.linalg.eigvalsh(np.kron(B, I) + np.kron(I, B)).max()
report("chain of Bell records has no whole", abs(top - 1.5) < 1e-12, f"largest fidelity sum {top:.4f}, required 2")
