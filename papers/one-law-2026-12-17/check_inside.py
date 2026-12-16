"""Checks for NATURE_FROM_INSIDE.md. Run: python check_inside.py (needs numpy, scipy)."""
import itertools
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(7)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


# Law inside the record: one static state contains the dynamics.
d, N = 3, 5
a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
U = expm(-1j * (a + a.conj().T) / 2)
phi = np.eye(d).ravel() / np.sqrt(d)                     # system-reference pair
step = np.kron(U, np.eye(d))
e = np.eye(N)
Psi = sum(np.kron(e[t], np.linalg.matrix_power(step, t) @ phi) for t in range(N)) / np.sqrt(N)
K = 0
for t in range(N - 1):
    hop = np.kron(np.outer(e[t + 1], e[t]), step)
    K = K + (np.kron(np.diag(e[t] + e[t + 1]), np.eye(d * d)) - hop - hop.conj().T) / 2
report("whole is stationary", np.linalg.norm(K @ Psi) < 1e-12, f"|K Psi| = {np.linalg.norm(K @ Psi):.1e}")
cond = Psi.reshape(N, d * d)[1]
Urec = cond.reshape(d, d) / np.linalg.norm(cond) * np.sqrt(d)
fid = abs(np.trace(Urec.conj().T @ U)) / d
report("law recovered from clock correlations", abs(fid - 1) < 1e-12, f"overlap with true law {fid:.12f}")

# Records that agree wherever they overlap, with no master table behind them.
X, Z = np.array([[0, 1], [1, 0]]), np.diag([1, -1])
bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
A = [Z, X]
B = [(Z + X) / np.sqrt(2), (Z - X) / np.sqrt(2)]
signs = [[1, 1], [1, -1]]


def table(i, j):
    return np.array([[bell @ np.kron((np.eye(2) + s * A[i]) / 2, (np.eye(2) + r * B[j]) / 2) @ bell
                      for r in (1, -1)] for s in (1, -1)])


pr = lambda i, j: np.eye(2) / 2 if signs[i][j] == 1 else (1 - np.eye(2)) / 2


def summary(tab):
    T = [[tab(i, j) for j in (0, 1)] for i in (0, 1)]
    gap = max(max(np.abs(T[i][0].sum(1) - T[i][1].sum(1)).max() for i in (0, 1)),
              max(np.abs(T[0][j].sum(0) - T[1][j].sum(0)).max() for j in (0, 1)))
    s = sum(signs[i][j] * (T[i][j] * np.array([[1, -1], [-1, 1]])).sum() for i in (0, 1) for j in (0, 1))
    return gap, s


master = max(abs(sum(signs[i][j] * v[i] * v[2 + j] for i in (0, 1) for j in (0, 1)))
             for v in itertools.product((1, -1), repeat=4))
report("best possible master table", master == 2, f"S = {master}")
g, s = summary(table)
report("quantum records", g < 1e-12 and abs(s - 2 * np.sqrt(2)) < 1e-12, f"overlap mismatch {g:.1e}, S = {s:.4f}")
g, s = summary(pr)
report("super-quantum records", g < 1e-12 and s == 4, f"overlap mismatch {g:.1e}, S = {s:.4f}")

# Without directedness, exact overlap agreement guarantees neither existence nor uniqueness.
I2 = np.eye(2)
P = np.outer(bell, bell)                                 # |Phi+><Phi+| on two qubits
m1 = np.einsum("ijik->jk", P.reshape(2, 2, 2, 2))        # single-qubit overlaps, both I/2
m2 = np.einsum("jiki->jk", P.reshape(2, 2, 2, 2))
overlap_gap = max(np.linalg.norm(m1 - I2 / 2), np.linalg.norm(m2 - I2 / 2))
P_AB = np.kron(P, I2)
P_BC = np.kron(I2, P)
P_AC = np.einsum("acdf,be->abcdef", P.reshape(2, 2, 2, 2), I2).reshape(8, 8)
W = P_AB + P_BC + P_AC                                   # pairwise Bell records would need Tr(W rho) = 3
max_eig = float(np.linalg.eigvalsh(W).max())
report("non-directed existence fails (monogamy)", overlap_gap < 1e-12 and abs(max_eig - 2) < 1e-12,
       f"overlap mismatch {overlap_gap:.1e}, largest possible sum {max_eig:.4f}, required 3")

ghz = np.zeros(8)
ghz[0] = ghz[7] = 1 / np.sqrt(2)
rho_ghz = np.outer(ghz, ghz)
rho_mix = np.diag([0.5, 0, 0, 0, 0, 0, 0, 0.5])


def pairs(rho):
    r = rho.reshape(2, 2, 2, 2, 2, 2)
    return (np.einsum("abkdek->abde", r).reshape(4, 4),  # AB
            np.einsum("akcdkf->acdf", r).reshape(4, 4),  # AC
            np.einsum("kbckef->bcef", r).reshape(4, 4))  # BC


pair_gap = max(np.linalg.norm(x - y) for x, y in zip(pairs(rho_ghz), pairs(rho_mix)))
X3 = np.kron(np.kron(X, X), X)
delta = abs(float(np.trace(X3 @ rho_ghz) - np.trace(X3 @ rho_mix)))
report("non-directed uniqueness fails (GHZ vs mixture)", pair_gap < 1e-12 and abs(delta - 1) < 1e-12,
       f"pairwise mismatch {pair_gap:.1e}, XXX difference {delta:.4f}")
