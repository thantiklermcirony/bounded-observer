"""Checks for WHY_SPACETIME.md. Run: python check_spacetime.py (needs numpy)."""
import itertools
import numpy as np

rng = np.random.default_rng(17)
S = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def gauss(*s):
    return rng.normal(size=s) + 1j * rng.normal(size=s)


def ex(m):
    w, v = np.linalg.eig(m)
    return (v * np.exp(w)) @ np.linalg.inv(v)


def frame(size=1.0):
    """Random element of SL(2,C): a turn and a boost."""
    return ex(size * np.einsum("a,aij->ij", gauss(3) / 2, S[1:]))


def turn(theta=None):
    k = rng.normal(size=3); k /= np.linalg.norm(k); t = rng.uniform(0, 2 * np.pi) if theta is None else theta
    return np.cos(t / 2) * S[0] - 1j * np.sin(t / 2) * np.einsum("a,aij->ij", k, S[1:])


herm = lambda x: np.einsum("a,aij->ij", x, S)
vec = lambda X: np.array([np.trace(X @ s).real / 2 for s in S])
eta = np.diag([1.0, -1, -1, -1])

# 1. The smallest complex record carries the metric of 3+1 spacetime, kept by every change of observer.
err = 0
for _ in range(100):
    x = rng.normal(size=4); X = herm(x); g = frame()
    err = max(err, abs(np.linalg.det(X) - x @ eta @ x), abs(np.linalg.det(g @ X @ g.conj().T) - np.linalg.det(X)) / (1 + np.linalg.norm(g) ** 4))
report("smallest record is a light cone", err < 1e-10, "det X = t^2 - x^2 - y^2 - z^2, unchanged by turns and boosts")


# 2. Only capacity 2 does this: count quadratic forms on Herm_n kept by all reversible filters.
def quadratic_invariants(n):
    B = []
    for i, j in itertools.product(range(n), repeat=2):
        m = np.zeros((n, n), complex)
        if i == j: m[i, i] = 1
        elif i < j: m[i, j] = m[j, i] = 2 ** -.5
        else: m[i, j], m[j, i] = 1j * 2 ** -.5, -1j * 2 ** -.5
        B.append(m)
    d = n * n; rows = []
    for _ in range(4):
        a = gauss(n, n); a -= np.trace(a) / n * np.eye(n)
        L = np.array([[np.trace(e @ (a @ b + b @ a.conj().T)).real for b in B] for e in B])
        rows.append(np.kron(L.T, np.eye(d)) + np.kron(np.eye(d), L.T))
    s = np.linalg.svd(np.vstack(rows), compute_uv=False)
    return int((s < 1e-9 * s[0]).sum())


q = [quadratic_invariants(n) for n in (2, 3, 4)]
report("only capacity 2 has an interval", q == [1, 0, 0], f"invariant quadratic forms for n=2,3,4: {q}")

# 3. Three dimensions from loops: directions read from W(PQ) always have rank 3.
psi = gauss(9, 2); psi /= np.linalg.norm(psi, axis=1)[:, None]
G = 2 * abs(psi.conj() @ psi.T) ** 2 - 1
real = rng.normal(size=(9, 2)); real /= np.linalg.norm(real, axis=1)[:, None]
Gr = 2 * (real @ real.T) ** 2 - 1
h = gauss(9, 2, 2); hq = np.array([[[[a, b], [-b.conjugate(), a.conjugate()]] for a, b in r] for r in h])   # quaternion entries
hq = hq / np.sqrt(np.einsum("nkij,nkij->n", hq, hq.conj()).real / 2)[:, None, None, None]
ov = np.einsum("mkji,nkjl->mnil", hq.conj(), hq); Gh = 2 * np.einsum("mnil,mnil->mn", ov, ov.conj()).real / 2 - 1
rk = [np.linalg.matrix_rank(g, tol=1e-9) for g in (Gr, G, Gh)]
report("number of space directions", rk == [2, 3, 5], f"real, complex, quaternionic two-level records: {rk}")

# 4. Observers form hyperbolic space; their separation is relative speed (rapidity).
u, v = [(lambda g: g @ g.conj().T)(frame(0.7)) for _ in range(2)]; g = frame()
rap = lambda a, b: np.arccosh(np.trace(np.linalg.inv(a) @ b).real / 2)
mink = np.arccosh(vec(u) @ eta @ vec(v))
report("observers form hyperbolic space", abs(rap(u, v) - mink) < 1e-9 and abs(rap(g @ u @ g.conj().T, g @ v @ g.conj().T) - mink) < 1e-6, f"rapidity {mink:.4f} from either formula, for any third observer")

# 5. Rebuild a flat patch from local steps alone, each known only in its own private frame.
N = 25; pos = rng.normal(size=(N, 4)); F = [frame(0.6) for _ in range(N)]
links = [(i, j) for i in range(N) for j in range(N) if i != j and rng.random() < 0.25]
step = {(i, j): F[i] @ herm(pos[j] - pos[i]) @ F[i].conj().T for i, j in links}
relay = {(i, j): F[i] @ np.linalg.inv(F[j]) for i, j in links}
est = {0: (np.zeros((2, 2)), np.eye(2))}; todo = [0]
while todo:
    i = todo.pop()
    for (a, b) in links:
        if a == i and b not in est:
            x, t = est[i]; est[b] = (x + t @ step[a, b] @ t.conj().T, t @ relay[a, b]); todo.append(b)
worst = max(abs(np.linalg.det(est[j][0] - est[i][0]).real - (pos[j] - pos[i]) @ eta @ (pos[j] - pos[i])) for i in est for j in est)
report("flat spacetime rebuilt from relays", len(est) == N and worst < 1e-6, f"{len(links)} links, all {N * (N - 1) // 2} intervals recovered to {worst:.0e}")

# 6. Loop errors add at most one by one, so a patch of small loops is nearly flat.
ok = True
for _ in range(200):
    total, cost = np.eye(2), 0
    for _ in range(40):
        h_, w = turn(rng.uniform(0, 0.02)), turn()
        total = total @ w @ h_ @ w.conj().T; cost += np.linalg.norm(h_ - np.eye(2), 2)
    ok &= np.linalg.norm(total - np.eye(2), 2) <= cost + 1e-12
report("small loops bound large ones", ok, "40 small loops never exceeded the sum of their errors")

# 7. Agreement after a round trip fixes the turn, and scrambled webs leave nothing to share.
psis = gauss(200000, 2); psis /= np.linalg.norm(psis, axis=1)[:, None]
th = 0.7; U = turn(th); fid = (abs(np.einsum("ni,ij,nj->n", psis.conj(), U, psis)) ** 2).mean()
formula = 1 - (2 / 3) * np.sin(th / 2) ** 2
scr = np.mean([(abs(np.trace(turn_)) ** 2 + 2) / 6 for turn_ in ((lambda q, r: q * (np.diag(r) / abs(np.diag(r))))(*np.linalg.qr(gauss(2, 2))) for _ in range(40000))])  # phase fix gives an even spread
report("agreement means near-flat", abs(fid - formula) < 2e-3 and abs(scr - 0.5) < 5e-3, f"turn {th}: agreement {fid:.4f}, formula {formula:.4f}; scrambled web {scr:.3f}, a coin toss")

# 8. A Moebius loop is a mirror: it keeps intervals and reverses handedness.
M = np.array([vec(s.T) for s in S]).T
report("Moebius loop is a mirror", np.allclose(M.T @ eta @ M, eta) and abs(np.linalg.det(M) + 1) < 1e-12 and M[0, 0] == 1, f"swapping i and -i sends (t,x,y,z) to {np.diag(M).astype(int).tolist()} times itself")
