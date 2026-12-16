"""Checks for THE_LAW.md. Run: python check_loops.py (needs numpy)."""
import itertools
import math
import numpy as np

rng = np.random.default_rng(11)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def unitary(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / abs(np.diag(r)))


def cycles(p):
    seen, out = set(), []
    for s in range(len(p)):
        c = []
        while s not in seen:
            seen.add(s); c.append(s); s = p[s]
        if c:
            out.append(c)
    return out


def bound(W, items):
    """Signed sum over all ways of joining the items into loops."""
    tot = 0
    for p in itertools.permutations(range(len(items))):
        cs = cycles(p); term = (-1) ** (len(items) - len(cs))
        for c in cs:
            term = term * W([items[i] for i in c])
        tot += term
    return tot


def tr(ms):
    out = ms[0]
    for m in ms[1:]:
        out = out @ m
    return np.trace(out)


# 1. A capacity-n record obeys the rule on n+1 loops, and not on n loops.
rows = [(n, abs(bound(tr, [unitary(n) for _ in range(n + 1)])), abs(bound(tr, [unitary(n) for _ in range(n)]))) for n in (1, 2, 3, 4)]
report("boundedness rule", all(a < 1e-10 < 1e-3 < b for _, a, b in rows), "; ".join(f"n={n}: {a:.0e} against {b:.2f}" for n, a, b in rows))

# 2. Applied to one yes/no record of weight t, the rule reads t(t-1)...(t-n) = 0.
ok = all(abs(bound(lambda c: t, [0] * (n + 1)) - math.prod(t - j for j in range(n + 1))) < 1e-8
         for n in range(1, 6) for t in (0.5, 1.0, 2.0, 3.7))
report("weights are whole numbers", ok, "signed loop sum equals t(t-1)...(t-n)")


# 3. Rules 2 and 3 are both needed, and rule 1 follows from rule 3. Words are tuples of nonzero integers; -k is the inverse of k.
def reduce(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


inv = lambda w: tuple(-x for x in reversed(w))
gram = lambda W, ws: np.array([[W(reduce(inv(u) + v)) for v in ws] for u in ws])
words = [w for L in range(4) for w in itertools.product((1, -1, 2, -2), repeat=L) if reduce(w) == w]
join = lambda W: (lambda c: W(reduce(sum(c, ()))))

free = lambda w: 2.0 * (w == ())                                        # symmetric, positive, unbounded
stretch = lambda w: 2.0 ** sum(np.sign(w)) + 2.0 ** -sum(np.sign(w)) if w else 2.0   # symmetric, bounded, not positive
a = abs(bound(join(free), [(1,), (2,), (-2, -1)])), np.linalg.eigvalsh(gram(free, words)).min()
b = abs(bound(join(stretch), [(1,), (1, 1), (-1,)])), np.linalg.eigvalsh(gram(stretch, words)).min()
A, B = unitary(2), unitary(2)
mat = lambda w: np.linalg.multi_dot([np.eye(2), np.eye(2)] + [{1: A, 2: B}[abs(x)] if x > 0 else {1: A, 2: B}[abs(x)].conj().T for x in w])
based = lambda w: 2 * mat(w)[0, 0]                                      # positive, depends on the starting point
c = abs(based((1, 2)) - based((2, 1))), np.linalg.eigvalsh(gram(based, words)).min(), [abs(bound(join(based), [(1,), (2,), (1, 2), (2, 1), (1, 1)][:k])) for k in (2, 3, 4, 5)]
report("rules 2 and 3 are both needed", a[0] > 1 and a[1] > 0 and b[0] < 1e-9 and b[1] < -1, f"unbounded {a[0]:.1f}; negative {b[1]:.1f}")
report("rule 1 follows from rule 3", c[0] > 1e-3 and c[1] > -1e-9 and min(c[2]) > 1e-3,
       f"where the start of a loop matters ({c[0]:.2f}), the signed count is not zero for crowds of 2 to 5 (at least {min(c[2]):.2f})")

# 4. Rebuild the records and relays from loop values alone, then predict loops never supplied.
W = lambda w: np.trace(mat(w))
ws = [w for w in words if len(w) <= 2]
G = gram(W, ws); e, v = np.linalg.eigh(G); keep = e > 1e-9
root = v[:, keep] / np.sqrt(e[keep])
L = {g: root.conj().T @ np.array([[W(reduce(inv(u) + (g,) + x)) for x in ws] for u in ws]) @ root for g in (1, -1, 2, -2)}
err = 0
for _ in range(50):
    w = tuple(rng.choice([1, -1, 2, -2], size=20)); M = np.eye(keep.sum())
    for g in w:
        M = M @ L[g]
    err = max(err, abs(np.trace(M) / 2 - W(w)))
report("world rebuilt from loops", keep.sum() == 4 and err < 1e-7, f"loops of at most 5 steps give size {keep.sum()} = 2^2 and predict 20-step loops to {err:.0e}")

# 5. Probabilities are loops: p(b, c | a) = W(a b c b) / W(a).
n = 4; U = [unitary(n) for _ in range(3)]
P = [[np.outer(u[:, k], u[:, k].conj()) for k in range(n)] for u in U]
a0 = P[0][0]; p = np.array([[tr([a0, b, c, b]).real / np.trace(a0).real for c in P[2]] for b in P[1]])
born = np.array([[abs(U[0][:, 0].conj() @ U[1][:, j]) ** 2 * abs(U[1][:, j].conj() @ U[2][:, k]) ** 2 for k in range(n)] for j in range(n)])
report("Born rule is a loop", np.abs(p - born).max() < 1e-12 and abs(p.sum() - 1) < 1e-12, "two later readings given one earlier record")

# 6. The law does not choose its world: a single loop may carry any angle.
vals = []
for th in (0.3, 1.1):
    D = np.diag([np.exp(1j * th), np.exp(-1j * th)]); Wt = lambda c: np.trace(np.linalg.matrix_power(D, sum(c)))
    assert abs(bound(Wt, [1, 2, -4])) < 1e-12; vals.append(Wt([1]).real)
report("several worlds obey the law", abs(vals[0] - vals[1]) > 0.5, f"same web, loop values {np.round(vals, 3).tolist()}")

# 7. Small loops: the shortfall n - Re W starts as area squared times curvature squared.
H1, H2 = [(m + m.conj().T) / 2 for m in (rng.normal(size=(2, 3, 3)) + 1j * rng.normal(size=(2, 3, 3)))]
ex = lambda h, s: (lambda e, v: (v * np.exp(1j * s * e)) @ v.conj().T)(*np.linalg.eigh(h))
F = 1j * (H1 @ H2 - H2 @ H1)
r = [(3 - tr([ex(H1, s), ex(H2, s), ex(H1, -s), ex(H2, -s)]).real) / (s ** 4 * np.trace(F @ F).real / 2) for s in (0.1, 0.03, 0.01)]
report("small-loop shortfall", abs(r[2] - 1) < 1e-2 and abs(r[2] - 1) < abs(r[0] - 1), f"ratio {np.round(r, 4).tolist()}")

# 8. Moebius loop: one trip is x -> A conj(x) A^dagger. Relabelling by V sends A to V A V^T.
n = 4; A, V = unitary(n), unitary(n); B = V @ A @ V.T
once = abs(np.trace(A)) - abs(np.trace(B)); twice = np.trace(A @ A.conj()) - np.trace(B @ B.conj())
report("Moebius loop needs two trips", abs(once) > 1e-2 and abs(twice) < 1e-12 and abs(np.trace(A @ A.conj()).imag) < 1e-12,
       f"relabelling changes the one-trip value by {abs(once):.2f}, the two-trip value by {abs(twice):.0e}")


# 9. Records left unchanged by one trip, when two trips return exactly: real or quaternionic, never complex.
def unchanged(A):
    n = len(A); E = []
    for i in range(n):
        for j in range(i, n):
            m = np.zeros((n, n), complex); m[i, j] = m[j, i] = 1; E.append(m)
            if i != j:
                m = np.zeros((n, n), complex); m[i, j] = 1j; m[j, i] = -1j; E.append(m)
    D = np.array([(lambda d: np.r_[d.real, d.imag])((A @ x.conj() @ A.conj().T - x).ravel()) for x in E])
    return len(E) - np.linalg.matrix_rank(D, tol=1e-9)


J = np.kron([[0, 1], [-1, 0]], np.eye(2)); plus, minus = V @ V.T, V @ J @ V.T
assert np.allclose(plus @ plus.conj(), np.eye(4)) and np.allclose(minus @ minus.conj(), -np.eye(4))
d = unchanged(np.eye(4) * 0 + plus), unchanged(minus)
report("Moebius loop and the three number systems", d == (10, 6), f"capacity 4: complex 16 numbers, two-trip sign + leaves {d[0]} (real), sign - leaves {d[1]} (quaternionic)")
