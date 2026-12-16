"""A published puzzle, predicted blind.

Puzzle.  A two-level record has at most four independent readings, so a 5 x 5 table of results must have
         determinant W = 0 (Lean: `overlap_table_zero`). On the IQM Garnet machine several qubits gave
         W far from zero, some above and some below. No cause was found (arXiv:2404.06792).
Idea.    If the qubit has only its two levels and a hidden record has fixed odds, a non-zero W needs one that
         both halves of the run read (Lean: `secret_of_readings`, `secret_of_preparations`). Simplest candidate: each pulse leaves a little of itself in the next.
Test.    Fit that one idea to the table with the failure number W hidden from the fit. Then ask it for W.

Run:  python qubit_tail.py        (needs numpy and scipy)
"""
import json, os
import numpy as np
from scipy.optimize import least_squares

H = np.pi / 2
BETA = np.array([np.pi / 4, -np.pi / 4, 3 * np.pi / 4, -3 * np.pi / 4, 0])
B, F = np.meshgrid(BETA, -BETA[:4])
det = lambda p: np.linalg.det(np.vstack([p, np.ones(5)]))


def turn(v, w):
    """Turn the arrow v about an axis lying flat; w carries the axis and the angle."""
    a = np.abs(w); nx, ny, c, s = w.real / a, w.imag / a, np.cos(a), np.sin(a); x, y, z = v
    d = (nx * x + ny * y) * (1 - c)
    return x * c + ny * z * s + nx * d, y * c - nx * z * s + ny * d, z * c + (nx * y - ny * x) * s


def run(strength=0., slip=0., tail=0j):
    """Four equal pulses. Each is followed by the same slip and leaves the share `tail` in the next one."""
    pulses = [H * (1 + strength) * np.exp(1j * p) for p in (0 * B, -B, -F, 0 * B)]
    v = (0 * B, 0 * B, 0 * B + 1.)
    for n, p in enumerate(pulses):
        v = turn(v, p + (tail * pulses[n - 1] if n else 0))
        if n < 3:
            c, s = np.cos(slip), np.sin(slip); v = (v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2])
    return (1 + turn(v, tail * pulses[3] + 1e-12)[2]) / 2


def slope(p, e=1e-6):
    """How W changes with each entry."""
    g = np.zeros((4, 5))
    for i in np.ndindex(4, 5):
        q = p.copy(); q[i] += e; a = det(q); q[i] -= 2 * e; g[i] = (a - det(q)) / (2 * e)
    return g


def predict(p, runs, memory=True):
    """Fit without W, then return the W the fitted machine would give, and the tail."""
    s = np.sqrt(p * (1 - p) / runs); u = (slope(p) * s).ravel(); u /= np.linalg.norm(u)
    hide = lambda x: x - np.outer(u, u @ x) if x.ndim == 2 else x - u * (u @ x)

    def miss(x):
        m = run(x[0], x[1], complex(x[2], x[3]) if memory else 0j)
        A = hide(np.stack([1 / s.ravel(), (m / s).ravel()], 1)); y = hide((p / s).ravel())
        miss.c = np.linalg.lstsq(A, y, rcond=None)[0]                      # read-out floor and contrast
        return np.concatenate([A @ miss.c - y, x / .3])
    x = least_squares(miss, np.zeros(4), x_scale=.01).x; miss(x); t = complex(x[2], x[3])
    return det(miss.c[0] + miss.c[1] * run(x[0], x[1], t if memory else 0j)), abs(t)


if __name__ == "__main__":
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "garnet_tables.json"), encoding="utf-8"))
    P, M, E = [], [], []
    print("qubit   W measured        W predicted blind   tail left in the next pulse\n        (in units of 0.00001)")
    for q in d["qubits"]:
        w, t = predict(np.array(q["table"]), d["runs_per_entry"]); P.append(w * 1e5); M.append(q["W"] * 1e5); E.append(q["W_error"] * 1e5)
        print("%4d   %5.0f +- %2.0f       %5.0f               %.1f%%" % (q["qubit"], M[-1], E[-1], P[-1], 100 * t))
    P, M = np.array(P), np.array(M); r = np.corrcoef(P, M)[0, 1]; rng = np.random.default_rng(0)
    luck = np.mean([np.corrcoef(rng.permutation(P), M)[0, 1] >= r for _ in range(100000)])
    print("\nlink between the two columns %.2f; as good by shuffling the qubits: %.5f of the time" % (r, luck))
    print("share of the failure left unexplained: %.0f%%" % (100 * ((M - P) ** 2).sum() / (M ** 2).sum()))

    print("\nControls, made-up machines with the same number of runs:")
    runs = d["runs_per_entry"]; noisy = lambda p: rng.binomial(int(runs), p) / runs
    a = [predict(noisy(.03 + .94 * run(rng.normal(0, .02), rng.normal(0, .02))), runs)[0] * 1e5 for _ in range(30)]
    print("   no memory: predicted W stays within %.0f of zero" % np.abs(a).max())
    a, b = [], []
    for _ in range(30):
        p = noisy(.03 + .94 * run(rng.normal(0, .02), rng.normal(0, .02), .025 * np.exp(2j * np.pi * rng.random()))); a.append(predict(p, runs)[0]); b.append(det(p))
    print("   a 2.5%% tail put in by hand: link between prediction and result %.2f" % np.corrcoef(a, b)[0, 1])

    print("\nWhat the test sees against what the maker quotes:")
    print("   a tail of 2.65%% adds a gate error of about 0.00026 and gives W = %.5f" % det(run(tail=.0265)))
    print("   squaring the gate error, as the paper did, would give 0.00000007")
    print("   the same tail after a rest of 16 ns, if it fades in 8 ns: W = %.5f; after 32 ns: %.6f" % (det(run(tail=.0265 * np.exp(-2))), det(run(tail=.0265 * np.exp(-4)))))