"""R364. Worst-input audit of two rotation-to-reference inequalities.

Python 3.11+ and NumPy. No empirical inputs. Products begin with the first
read. Each subsequent read uses the same unitary. Outputs are rounded.
"""
from math import cos, sin, expm1, log, sqrt
from itertools import product
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np


I = np.eye(8, dtype=complex)
SHIFT = np.roll(I, 1, axis=0)
MASKS = np.array(list(product((0, 1), repeat=4)))
WORDS = ("00112233", "01123221")
TOL = 2.e-10


def close(a, b):
    assert np.max(np.abs(a-b)) < TOL


def metrics(U, w):
    """Optimize over every possible fresh input, using Hermitian spectra."""
    powers = [np.linalg.matrix_power(U, k) for k in range(-3, 8)]
    proj = [(w == a)[:, None]*I for a in range(4)]
    traces = []
    good = np.zeros_like(I)
    for start in range(8):
        block = proj[w[start]]
        for k in range(1, 8):
            block = proj[w[(start+k) % 8]] @ U @ block
        effect = block.conj().T @ block
        traces.append(np.trace(effect).real)
        good += effect
    eig = np.linalg.eigvalsh(good)
    assert min(eig) >= -TOL and max(eig) <= 1+TOL
    # For each subset, subtract its target probability times identity.
    lab = MASKS[:, w]

    def average(ops):
        return (sum(x.conj().T @ (lab[:, :, None]*x) for x in ops) / 8
                - lab.mean(axis=1)[:, None, None]*I)

    E = average(powers[3:])
    centred = average(powers[:8])
    close(E, powers[6].conj().T @ centred @ powers[6])
    tv = np.abs(np.linalg.eigvalsh(E)).max()
    return 1-eig.min(), tv, np.array(traces), powers


def audit(U, w, K, phase):
    L, J = 8*K, 8*K-13
    assert K >= 2 and len({(w[i], w[(i+1) % 8]) for i in range(8)}) == 8
    close(U.conj().T @ U, I)
    failure, tv, traces, powers = metrics(U, w)

    # Include a successful training lap before selecting the conditional path.
    v = I[:, phase]
    for i in range(1, 9):
        v = (w == w[(phase+i) % 8])*(U @ v)
        assert np.linalg.norm(v) > 1.e-8
        v /= np.linalg.norm(v)
    vertices, losses = [v], []
    for i in range(1, L+1):
        v = (w == w[(phase+i) % 8])*(U @ v)
        p = np.vdot(v, v).real
        assert 0 < p <= 1+TOL
        losses.append(-log(min(p, 1.0)))
        v = v / sqrt(p)
        vertices.append(v)
    loss = sum(losses)
    path = np.column_stack(vertices)
    starts = np.arange(L+1)
    labels = w[(phase+starts) % 8]

    # Eight consecutive reads use seven transitions. Count each transition
    # across all J groups of eight starts and verify the trace comparison.
    s = np.exp(-np.convolve(losses, np.ones(7), "valid"))
    assert np.all(s <= traces[(phase+np.arange(len(s))) % 8]+TOL)
    hits = np.convolve(np.convolve(np.ones(J), np.ones(8)), np.ones(7))
    assert len(hits) == L and max(hits) <= 56
    mean = np.convolve(s, np.ones(8), "valid").mean()
    assert mean <= sum(traces)+TOL
    assert mean+TOL >= 8*np.exp(-7*loss/J)
    bound1 = -8*expm1(-7*loss/J)
    assert failure <= 8-sum(traces)+TOL <= bound1+2*TOL

    # Use the independently polar-orthogonalized columns in each sector.
    r = np.convolve(losses, np.ones(8), "valid")
    assert sum(r) <= 8*loss+TOL
    totals = []
    for t in range(3, L-10):
        V = path[:, t:t+8]
        W = np.zeros_like(V)
        for a in range(4):
            where = np.ix_(np.flatnonzero(w == a),
                           np.flatnonzero(labels[t:t+8] == a))
            u, _, vh = np.linalg.svd(V[where])
            W[where] = u @ vh
        close(W.conj().T @ W, I)
        assert np.linalg.norm(V-W, "fro") <= sqrt(r[t])+TOL
        total = 0.
        for k in (-3, -2, -1, 1, 2, 3, 4):
            A = powers[k+3] @ W
            target = path[:, t+k:t+k+8]
            diff = np.linalg.norm(A-target, "fro")
            cost = sqrt(r[t])+sum(sqrt(r[j]) for j in range(min(t, t+k), max(t, t+k)))
            assert diff <= cost+TOL
            actual = A.conj().T @ (MASKS[:, w, None]*A)
            ideal = MASKS[:, labels[t+k:t+k+8], None]*I
            delta = actual-ideal
            fro = np.linalg.norm(delta, axis=(1, 2))
            op = np.abs(np.linalg.eigvalsh(delta)).max(axis=1)
            assert np.all(sqrt(2)*op <= fro+TOL) and max(fro) <= diff+TOL
            total += cost
        totals.append(total/(8*sqrt(2)))
    bound2 = (23/8)*sqrt(4*loss/J)
    assert len(totals) == J
    assert tv <= min(totals)+TOL and np.mean(totals) <= bound2+TOL
    return np.exp(-loss), max(0., failure), bound1, tv, bound2


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    rng = np.random.default_rng(364)
    print("word K angle conditional_success monitored_failure upper1 unmonitored_TV upper2")
    count = 0
    for word in WORDS:
        w = np.array(list(map(int, word)))
        # Mix two addresses whose next labels differ in both families.
        assert w[1] != w[5]
        for K, angle in ((2, .015), (12, .015), (12, .05), (12, .12)):
            g = I.copy()
            g[np.ix_([0, 4], [0, 4])] = [[cos(angle), -sin(angle)],
                                         [sin(angle), cos(angle)]]
            row = audit(SHIFT @ g, w, K, 0)
            close(row[0], cos(angle)**(4*K))
            close(row[1], 1-cos(angle)**4)
            close(row[3], abs(sin(angle))/4)
            print(word, K, angle, *(f"{x:.8f}" for x in row))
            count += 1
        # Dense, noncommuting deformations. Repeat all starting phases,
        # including the shortest allowed lap count. No fitting or optimization.
        for K in (2, 3, 12):
            for phase in range(8):
                z = rng.normal(size=(8, 8))+1j*rng.normal(size=(8, 8))
                e, T = np.linalg.eigh(z+z.conj().T)
                angles = (.02+.015*phase)*e/max(abs(e))
                U = SHIFT @ ((T*np.exp(1j*angles)) @ T.conj().T)
                p, failure, b1, tv, b2 = audit(U, w, K, phase)
                assert p > 0 and failure > 1.e-9 and tv > 1.e-9
                count += 1
    print(count, "synthetic paths. All 16 label subsets and every fresh input via spectra.")
    print("All trace, sector-polar, leakage, centred-window and final inequalities passed.")


if __name__ == "__main__":
    main()
