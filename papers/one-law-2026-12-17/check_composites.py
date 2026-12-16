"""Checks for COMPOSITES.md. Run: python check_composites.py (needs numpy)."""
import itertools
import numpy as np

rng = np.random.default_rng(2026)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def gauss(*s):
    return rng.normal(size=s) + 1j * rng.normal(size=s)


def pt(r, n, m):
    return r.reshape(n, m, n, m).transpose(0, 3, 2, 1).reshape(n * m, n * m)


def basis(d):
    out = [np.diag(np.eye(d)[i]).astype(complex) for i in range(d)]
    for i, j in itertools.combinations(range(d), 2):
        a = np.zeros((d, d), complex); a[i, j] = a[j, i] = 2 ** -0.5; out.append(a)
        b = np.zeros((d, d), complex); b[i, j] = -1j * 2 ** -0.5; b[j, i] = 1j * 2 ** -0.5; out.append(b)
    return out


def matrix(f, B):
    return np.array([[np.trace(e @ f(x)).real for x in B] for e in B])


def ray(d):
    v = gauss(d); v /= np.linalg.norm(v)
    return np.outer(v, v.conj())


# Step B: after normalization, any map onto either allowed cone is orthogonal and unital.
err = 0
for (n, m), twist in itertools.product([(2, 2), (2, 3)], (False, True)):
    d = n * m; B = basis(d); M = gauss(d, d)
    raw = lambda x: pt(M @ x @ M.conj().T, n, m) if twist else M @ x @ M.conj().T
    one = np.array([np.trace(e).real for e in B])
    E = sum(c * e for c, e in zip(matrix(raw, B).T @ one, B))
    w, v = np.linalg.eigh(E); r = (v * w ** -0.5) @ v.conj().T
    F = matrix(lambda x: raw(r @ x @ r), B)
    err = max(err, np.abs(F.T @ F - np.eye(d * d)).max(), np.abs(F @ one - one).max())
report("Step B orthogonal and unital", err < 1e-10, f"error {err:.1e}")

# Step C: the orientation invariant is -4 for an aligned slice and +4 for a transposed one.
X, Y, Z = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
inv = lambda f: np.trace(1j * (f(X) @ f(Y) - f(Y) @ f(X)) @ f(Z)).real
report("Step C orientation invariant", np.allclose([inv(lambda a: a), inv(lambda a: a.T)], [-4, 4]), "-4 and +4")

# Step D: both cones contain product states and are self-dual; the twisted one differs.
F2 = pt(np.outer(np.eye(2).ravel(), np.eye(2).ravel()) / 2, 2, 2)
low = min(np.linalg.eigvalsh(pt(np.kron(ray(2), ray(3)), 2, 3)).min() for _ in range(50))
report("Step D two distinct cones", low > -1e-12 and abs(np.linalg.eigvalsh(F2).min() + 0.5) < 1e-12,
       "product states in both; maximally entangled state in only one")

# Step E: in a full three-part cone, pairwise signs always multiply to +1.
signs = {tuple((-1) ** (e[i] + e[j]) for i, j in ((0, 1), (1, 2), (0, 2))) for e in itertools.product((0, 1), repeat=3)}
report("Step E three parts cannot all be opposed", all(a * b * c == 1 for a, b, c in signs) and len(signs) == 4, f"{sorted(signs)}")


# Without larger charts the signs form a twist: classes left after relabelling each record.
def classes(n, links, filled):
    idx = {l: k for k, l in enumerate(links)}
    sg = lambda s, i, j: s[idx[(min(i, j), max(i, j))]]
    left = {s for s in itertools.product((1, -1), repeat=len(links))
            if all(sg(s, a, b) * sg(s, b, c) * sg(s, a, c) == 1 for a, b, c in filled)}
    count = 0
    while left:
        s = next(iter(left)); count += 1
        left -= {tuple(g[i] * v * g[j] for (i, j), v in zip(links, s)) for g in itertools.product((1, -1), repeat=n)}
    return count


ring = [(0, 1), (1, 2), (2, 3), (0, 3)]
a = classes(4, ring, []), classes(4, ring + [(0, 2)], [(0, 1, 2), (0, 2, 3)]), classes(4, [(0, 1), (1, 2), (1, 3)], [])
report("twisted webs", a == (2, 1, 1), f"open ring {a[0]} kinds, filled ring {a[1]}, tree {a[2]}")

# A record carried round a twisted ring: one transposed link reverses i, so y flips and turns reverse.
H = X; t = 0.4
turn = lambda h, r: (lambda e, v: (v * np.exp(-1j * e * t)) @ v.conj().T @ r @ (v * np.exp(1j * e * t)) @ v.conj().T)(*np.linalg.eigh(h))
up = (np.eye(2) + Z) / 2
stayed, carried = np.trace(Y @ turn(H, up)).real, np.trace(Y @ turn(H, up.T).T).real
report("carried record turns the other way", abs(stayed + carried) < 1e-12 < abs(stayed), f"{stayed:+.3f} against {carried:+.3f}")

# Hyperbolic growth: a tree and hyperbolic 3-space grow alike; flat space does not.
vol = lambda r: np.pi * (np.sinh(2 * r) - 2 * r)
k = 2; ell = 2 / np.log(k); rs = np.array([20.0, 21.0, 40.0, 41.0])
tree = [(3 * 2.0 ** (r + 1) - 1) / (3 * 2.0 ** r - 1) for r in (20, 40)]
hyp = [vol(rs[1] / ell) / vol(rs[0] / ell), vol(rs[3] / ell) / vol(rs[2] / ell)]
flat = [(21 / 20) ** 3, (41 / 40) ** 3]
report("tree grows like hyperbolic space", abs(hyp[0] - tree[0]) < 1e-2 and abs(hyp[1] - tree[1]) < 1e-4,
       f"growth per step: tree {tree[1]:.4f}, hyperbolic {hyp[1]:.4f}, flat {flat[1]:.4f}; radius {ell:.3f} relays")

# Records one tick of proper time away, by rapidity: infinitely many, so a bounded observer needs a cutoff.
gaps, cut = [], []
for cap in (1e2, 1e4, 1e6):
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if vol(mid) < cap else (lo, mid)
    cut.append(lo); gaps.append(lo - 0.5 * np.log(2 * cap / np.pi))     # leading term for large numbers
report("rapidity cutoff", gaps[0] > gaps[1] > gaps[2] > 0 and gaps[2] < 1e-4,
       f"for 100, 10^4, 10^6 records: {np.round(cut, 3).tolist()}; leading term off by {gaps[0]:.3f} to {gaps[2]:.0e}")
