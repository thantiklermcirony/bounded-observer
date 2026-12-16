"""Checks for ECHOES.md. Run: python check_echoes.py (needs numpy).

Links are 2x2 matrices of determinant 1, written so that every observer's own unit is the identity.
"""
import itertools
import numpy as np

rng = np.random.default_rng(47)
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
I = np.eye(2)
W = np.trace


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


def ex(m):
    w, v = np.linalg.eig(m); return v @ np.diag(np.exp(w)) @ np.linalg.inv(v)


def power(h, p):
    w, v = np.linalg.eigh(h); return (v * w ** p) @ v.conj().T


boost = lambda r: power(np.cosh(np.linalg.norm(r)) * I + np.sinh(np.linalg.norm(r)) * np.einsum("a,aij->ij", r / np.linalg.norm(r), S), .5)
turn = lambda g: power(g @ g.conj().T, -.5) @ g                 # what a carried record keeps of a link
star = lambda g: g.conj().T
def anyg(s=.5):
    a = np.einsum("a,aij->ij", s * (rng.normal(size=3) + 1j * rng.normal(size=3)), S); return ex(a)


# 1. A flat web of moving observers, and a web at mutual rest, with identical turns.
N = 5; B = [boost(rng.normal(size=3)) for _ in range(N)]
flat = {(i, j): np.linalg.inv(B[j]) @ B[i] for i in range(N) for j in range(N) if i != j}
rest = {k: turn(g) for k, g in flat.items()}
trip = lambda web, p: np.linalg.multi_dot([web[a, b] for a, b in zip(p, p[1:] + p[:1])][::-1])
paths = [p for n in (3, 4, 5) for p in itertools.permutations(range(N), n)]
tw = lambda web: {k: turn(g) for k, g in web.items()}
dt = max(abs(W(trip(tw(flat), p)) - W(trip(tw(rest), p))) for p in paths)
speed = lambda g: np.arccosh(max(1, W(star(g) @ g).real / 2))
curv = [max(np.abs(trip(w, p) - I).max() for p in paths) for w in (flat, rest)]
report("turns alone do not fix speeds or curvature", dt < 1e-9 and curv[0] < 1e-9 and curv[1] > .05 and min(map(speed, flat.values())) > .1 and max(map(speed, rest.values())) < 1e-6,
       f"{len(paths)} round trips turn alike to {dt:.0e}; one web is flat with speeds up to {max(map(speed, flat.values())):.2f}, the other at rest with curvature {curv[1]:.2f}")

# 2. The echo: at least 2, and exactly 2 only for a pure turn.
e = [(W(star(g) @ g).real, np.abs(star(g) @ g - I).max()) for g in (anyg() for _ in range(2000))]
u = [W(star(g) @ g).real for g in (turn(anyg()) for _ in range(200))]; r = np.array([.6, -.3, .2])
n = rng.normal(size=(200000, 3)); n /= np.linalg.norm(n, axis=1)[:, None]; g = boost(r)
dop = np.einsum("ij,ajk,ik->a", g, .5 * (I + np.einsum("ma,aij->mij", n, S)), g.conj()).real
report("the echo measures speed", min(x for x, _ in e) > 2 and np.allclose(u, 2) and abs(W(star(g) @ g).real - 2 * np.cosh(np.linalg.norm(r))) < 1e-12 and abs(2 * dop.mean() - W(star(g) @ g).real) < .01,
       f"speed {np.linalg.norm(r):.1f}: echo {W(star(g) @ g).real:.4f} = 2cosh; average Doppler factor over all directions {dop.mean():.4f} = half of that")


# 3. With echoes, rules 1 to 3 still hold; the ceiling becomes |W(g)|^2 <= W(1) W(g*g).
def word(A, k): return np.linalg.multi_dot([I, I] + [A[rng.integers(len(A))] for _ in range(k)])


def rule3(a, b, c): return (W(a) * W(b) * W(c) - W(a @ b) * W(c) - W(b @ c) * W(a) - W(a @ c) * W(b) + W(a @ b @ c) + W(a @ c @ b))


G = [anyg(.35), anyg(.35)]; A = G + [star(x) for x in G]; ws = [word(A, rng.integers(0, 4)) for _ in range(12)]
M = np.array([[W(star(x) @ y) for y in ws] for x in ws]); t3 = max(abs(rule3(*(word(A, 2) for _ in range(3)))) for _ in range(200))
over = [(abs(W(x)), np.sqrt(2 * W(star(x) @ x).real)) for x in (word(A, 3) for _ in range(500))]
old = np.array([[W(np.linalg.inv(x) @ y) for y in ws] for x in ws])
report("the rules hold with echoes", np.linalg.eigvalsh(M).min() > -1e-8 and t3 < 1e-9 and max(a for a, _ in over) > 2.1 and all(a <= b + 1e-9 for a, b in over) and np.linalg.eigvalsh((old + star(old)) / 2).min() < -.1,
       f"least chance {abs(np.linalg.eigvalsh(M).min()):.0e} with echoes, {np.linalg.eigvalsh((old + star(old)) / 2).min():.1f} if returning must undo the trip; values reach {max(a for a, _ in over):.1f}, always under the new ceiling")

# 4. Echo loops fix the whole web: rebuild from short loops only, then predict long ones.
basis = [I, G[0], G[1], G[0] @ G[1]]                          # used only through the loop values below
Gr = np.array([[W(star(x) @ y) for y in basis] for x in basis]); inv = np.linalg.inv(Gr)
rep = [inv @ np.array([[W(star(x) @ a @ y) for y in basis] for x in basis]) for a in A]
bad = 0
for _ in range(200):
    ix = rng.integers(0, 4, 14); true = W(np.linalg.multi_dot([A[i] for i in ix])); pred = (Gr @ np.linalg.multi_dot([rep[i] for i in ix]))[0, 0]
    bad = max(bad, abs(pred - true) / max(1, abs(true)))
report("echo loops fix the web", bad < 1e-8, f"values of loops up to 6 steps predict 200 loops of 14 steps to {bad:.0e}")

# 5. Two numbers per small loop separate turning from tide, up to fourth order in the size of the loop.
out = []
for th, be in ((.02, 0), (0, .03), (.02, .03)):
    a, b = rng.normal(size=(2, 3)); a, b = th * a / np.linalg.norm(a), be * b / np.linalg.norm(b)
    h = ex(np.einsum("a,aij->ij", (b - 1j * a) / 2, S)); tide2 = W(star(h) @ h).real - 2; turn2 = tide2 - 4 * (W(h).real - 2)
    out.append((th, be, turn2, tide2))
report("turning and tide separated", all(max(abs(a * a - c), abs(b * b - d)) < (a * a + b * b) ** 2 for a, b, c, d in out), "; ".join(f"squares of turn and tide {a * a:.1e}, {b * b:.1e}: read {c:.2e}, {d:.2e}" for a, b, c, d in out))

# 6. Correction: a triangle with a tide cannot have all three pairs at rest. Its speeds fail to add up.
H = boost(np.array([.4, 0, 0])); tri = [I, I, H]
report("a tide is speeds that do not add up", np.allclose(turn(H), I) and [round(speed(x), 6) for x in tri] == [0, 0, .4], f"speeds round the triangle {[float(round(speed(x), 2)) for x in tri]}: flat spacetime would require the third to be 0. No turn at all")

# 7. An unequal link is a reading: it succeeds only with some chance, which H3 already allows.
for eta in (.4,):
    K = np.exp(-eta / 2) * H; K = K if np.linalg.eigvalsh(star(K) @ K).max() <= 1 + 1e-12 else None
p = W(star(K) @ K).real / 2
report("boosts as chancy readings", K is not None and abs(p - (1 + np.exp(-2 * eta)) / 2) < 1e-12, f"speed {eta}: greatest success chance for a record with no information {p:.3f}; 1 only at rest")
