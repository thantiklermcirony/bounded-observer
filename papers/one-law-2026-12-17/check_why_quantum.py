"""Checks for WHY_QUANTUM.md. Run: python check_why_quantum.py (needs numpy, scipy)."""
import itertools
import math
from fractions import Fraction
import numpy as np
from scipy.linalg import sqrtm

rng = np.random.default_rng(11)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def rand_state(d):
    g = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    r = g @ g.conj().T
    return r / np.trace(r).real


# Step 1: steering maps compose to a cone automorphism carrying beta to alpha.
err, low = 0, 1
for d in (2, 3, 4):
    al, be = rand_state(d), rand_state(d)
    sa, sb = sqrtm(al), sqrtm(be)
    ib = np.linalg.inv(sb)
    move = lambda x: sa @ ib @ x @ ib @ sa
    err = max(err, np.abs(move(be) - al).max())
    for _ in range(50):
        low = min(low, np.linalg.eigvalsh(move(rand_state(d))).min())
report("S1 order map carries beta to alpha", err < 1e-10 and low > -1e-12, f"error {err:.1e}, lowest eigenvalue {low:.1e}")

# Step 1 also excludes the square system: its automorphisms permute four rays, so
# the product of the four facet values over the fourth power of scale separates interior points.
facets = np.array([[1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1]], float)
# f = f1 f2 / (f3 f4) is fixed, up to inversion, by every automorphism (rays permuted, facets rescaled).
rays = np.array([[1, 1, 1], [1, 1, -1], [1, -1, -1], [1, -1, 1]], float)
inv = lambda p: math.prod(facets[:2] @ p) / math.prod(facets[2:] @ p)
worst, found = 0, 0
import itertools
pts = [np.array([1, 0.3, 0.1]), np.array([1, 0, 0])]
base = inv(pts[0])
for perm in itertools.permutations(range(4)):
    # Solve T r_i = c_i r_perm(i): the single relation r0 + r2 = r1 + r3 fixes c up to scale.
    R = rays[list(perm)].T
    M = R @ np.diag([1, -1, 1, -1])
    c = np.linalg.svd(M)[2][-1]
    if np.all(c > 1e-9) or np.all(c < -1e-9):
        T = (R * np.abs(c))[:, :3] @ np.linalg.inv(rays.T[:, :3])
        v = inv(T @ pts[0])
        worst = max(worst, min(abs(v - base), abs(v - 1 / base)))
        found += 1
report("S1 square system is not homogeneous", found == 8 and worst < 1e-9 and abs(base - inv(pts[1])) > 0.01,
       f"{found} ray symmetries keep the invariant {base:.4f}; the centre has {inv(pts[1]):.4f}")

# Step 4: two bits. Simple Jordan algebras of rank 4 against (d+1)^2.
dims = lambda r: {"real": r * (r + 1) // 2, "complex": r * r, "quaternionic": r * (2 * r - 1)}
sol = [(k, math.isqrt(v) - 1) for k, v in dims(4).items() if math.isqrt(v) ** 2 == v]
report("S4 two bits", sol == [("complex", 3)], f"rank-4 dimensions {dims(4)}; solution {sol}")

# Step 4: a system of capacity n joined to a complex bit.
# Dimensions are p n^2 + q n, so each equation has the exact roots n = 0 and n = -(dq)/(dp).
four_d = {"real": (2, 2), "complex": (4, 0), "quaternionic": (8, -4)}
whole = {"real": (2, 1), "complex": (4, 0), "quaternionic": (8, -2)}
roots = {}
for (k, (p, q)), (k2, (r, s)) in itertools.product(four_d.items(), whole.items()):
    if (p, q) != (r, s):
        roots[k, k2] = Fraction(0) if p == r else Fraction(s - q, p - r)
identical = [(k, k2) for k in four_d for k2 in whole if four_d[k] == whole[k2]]
report("S4 larger systems, all n", max(roots.values()) <= 1 and identical == [("complex", "complex")]
       and 4 * 27 not in dims(6).values(), f"largest stray root n = {max(roots.values())}; exceptional 108 not in {dims(6)}")

# Step 2: copies agree on every sharp reading only through the conjugate map x -> x^T.
Y = np.array([[0, -1j], [1j, 0]])
bell = np.eye(2).ravel() / np.sqrt(2)
naive = (bell @ np.kron(Y, Y) @ bell).real
worst = 0
for d in (2, 3, 4):
    phi = np.eye(d).ravel() / np.sqrt(d)
    u, _ = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    xs = [np.outer(u[:, i], u[:, i].conj()) for i in range(d)]
    G = np.array([[phi @ np.kron(x, y.T) @ phi for y in xs] for x in xs])
    worst = max(worst, np.abs(G - np.eye(d) / d).max())
report("S2 conjugate copy needed", abs(naive + 1) < 1e-12 and worst < 1e-12,
       f"unconjugated sigma_y correlation {naive:+.0f}; conjugate agreement error {worst:.1e}")

# Step 2: the pairing eta(a, gamma(b)) is symmetric and equals (1/n) sum r_i^2 on the diagonal.
sym, spec, low = 0, 0, np.inf
for d in (2, 3, 4):
    phi = np.eye(d).ravel() / np.sqrt(d)
    eta = lambda a, b: (phi @ np.kron(a, b.T) @ phi).real
    for _ in range(10):
        a, b = (g + g.conj().T for g in (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)) for _ in range(2)))
        sym = max(sym, abs(eta(a, b) - eta(b, a)))
        spec = max(spec, abs(eta(a, a) - (np.linalg.eigvalsh(a) ** 2).sum() / d))
        low = min(low, eta(a, a))
report("S2 self-dual inner product", max(sym, spec) < 1e-12 and low > 0, f"symmetry {sym:.1e}, spectral {spec:.1e}")

# Step 3: without I3 a labelled system can have a pure whole. The split and unsplit wholes agree
# on every product reading that respects the label, and differ only in what I3 rules out.
alpha = np.zeros((4, 4), complex)
alpha[:2, :2], alpha[2:, 2:] = 0.4 * rand_state(2), 0.6 * rand_state(2)
psi = np.kron(sqrtm(alpha), np.eye(4)) @ np.eye(4).ravel()
pure = np.outer(psi, psi.conj())
P1, P2 = np.kron(np.diag([1, 1, 0, 0]), np.eye(4)), np.kron(np.diag([0, 0, 1, 1]), np.eye(4))
split = P1 @ pure @ P1 + P2 @ pure @ P2


def labelled():
    m = np.zeros((4, 4), complex)
    m[:2, :2], m[2:, 2:] = rand_state(2), rand_state(2)
    return m


gap = max(abs(np.trace(np.kron(labelled(), labelled()) @ (pure - split))) for _ in range(25))
p_pure, p_split = np.trace(pure @ pure).real, np.trace(split @ split).real
report("S3 needs I3", gap < 1e-12 and abs(p_pure - 1) < 1e-10 and abs(p_split - 0.52) < 1e-10,
       f"product-reading gap {gap:.1e}, purity {p_pure:.2f} against {p_split:.2f}")

# The capacity premise is needed: without it a real composite also fits.
extra = [(r, k, math.isqrt(v) - 1) for r in range(5, 40) for k, v in dims(r).items()
         if k != "complex" and math.isqrt(v) ** 2 == v]
report("S4 capacity premise matters", bool(extra), f"first loophole (rank, kind, d) = {extra[0]}")
