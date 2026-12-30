"""R441. First crossing with a coherent examiner. Python 3.11.9, NumPy.
Standalone synthetic test. Ordinary trace, base-two rates. No files read.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from fractions import Fraction as Q
from math import log2, prod, sqrt
import numpy as np

I = np.eye(2)
H = np.array([[1., 1.], [1., -1.]]) / sqrt(2)
K = [sqrt(p/17)*np.outer(H[:, i], I[j])
     for p, i, j in ((16, 0, 0), (1, 1, 0), (5, 0, 1))]
D = np.diag([0., 12/17])
TAU = (Q(2, 3), Q(1, 6), Q(1, 6))
R = log2(1.5) + 2/3
F = log2(30/17)


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=2e-11)


def calibration():
    # Dark input |0>, hazardous input |1>. Interior optimizer for t=1.
    assert np.linalg.matrix_rank(np.array(K).reshape(3, 4)) == 3
    check(I - sum(a.T @ a for a in K), D)
    rho = np.diag([5/6, 1/6])
    sigma = np.array([[np.trace(a @ rho @ b.T) for b in K] for a in K])
    check(sigma, np.diag([80., 5., 5.])/102)
    root = np.sqrt(np.diag(sigma))
    check(root/root.sum(), list(map(float, TAU)))
    check(root.sum()**2, 2**F)
    # Weighted bound is an equality on the WHOLE input qubit.
    check(sum(a.T @ a / float(t) for a, t in zip(K, TAU)), 2**F*I)
    dark = -sum(p*log2(p) for p in (16/17, 1/17))
    check(R, -sum(float(t)*log2(float(t)) for t in TAU))
    assert dark < F < R < log2(3)
    print("Qubit, q=3, D=diag(0,12/17), t=1, tau=(2/3,1/6,1/6)")
    print(f"H*={dark:.8f}   F(1)={F:.8f}   R={R:.8f}   exponent={R-F:.8f}")


def weight(w):
    return prod((TAU[i] for i in w), start=Q(1))


def build(n):
    # Cube the test tau(w) >= 2^(-nR) to keep even boundary ties exact.
    threshold = Q(2, 3)**(3*n) / 4**n
    levels = [[()]]
    for _ in range(n):
        keep = [w+(i,) for w in levels[-1] for i in range(3)
                if weight(w+(i,))**3 >= threshold]
        assert sum(map(weight, keep)) <= 1 and len(keep)**3 * threshold <= 1
        levels.append(keep)
    words = sum(levels, [])
    cells = {w: slice(2*j, 2*j+2) for j, w in enumerate(words)}
    end = size = 2*len(words)
    chains = {}
    for w in words:
        if len(w) == n:
            continue
        # Red entry is compressed to the rank of its entire effect.
        loss = D + sum(a.T @ a for i, a in enumerate(K) if w+(i,) not in cells)
        vals, vecs = np.linalg.eigh(loss)
        pos = vals > 1e-12
        b = np.sqrt(vals[pos])[:, None] * vecs[:, pos].T
        check(b.T @ b, loss)
        slots = []
        for _ in range(n-len(w)):
            slots.append(slice(size, size+len(b)))
            size += len(b)
        chains[w] = b, slots
    u = np.zeros((size, size))
    fixed = []
    for w, (b, slots) in chains.items():
        src = cells[w]
        for i, a in enumerate(K):
            if w+(i,) in cells:
                u[cells[w+(i,)], src] = a
        u[slots[0], src] = b
        fixed.extend(range(src.start, src.stop))
        for left, right in zip(slots, slots[1:]):
            u[right, left] = np.eye(len(b))
            fixed.extend(range(left.start, left.stop))
    check(u[:, fixed].T @ u[:, fixed], np.eye(len(fixed)))
    free = sorted(set(range(size)) - set(fixed))
    q, _ = np.linalg.qr(u[:, fixed], mode="complete")
    u[:, free] = q[:, len(fixed):]
    check(u.T @ u, np.eye(size))
    # Each prescribed red slot must land entirely in the next red slot.
    entries = [[] for _ in range(n+1)]
    for w, (b, slots) in chains.items():
        entries[len(w)+1].extend(range(slots[0].start, slots[0].stop))
        for left, right in zip(slots, slots[1:]):
            check(u[right, left], np.eye(len(b)))
    print(f"N={n}  per-depth cap={2**(n*R):.5f}  counts={list(map(len, levels))}")
    print(f"     quiet={end}  red={size-end}  total={size}  prescribed={len(fixed)}")
    return u, cells, end, entries


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def feedback(n, model, gate):
    u, cells, end, entries = model
    check(gate.conj().T @ gate, np.eye(4))
    # Initial Bell pair. Port then external qubit, both available for feedback.
    x = I/sqrt(2)
    wave = np.zeros((len(u), 2), complex)
    wave[:2] = x
    rho = np.outer(x.ravel(), x.ravel())
    ops = [np.kron(a, I) for a in K]
    latent = {(): x}
    crossed = stopped = red_error = red_total = 0.
    errors = []
    for j in range(1, n+1):
        # Ideal instrument and actual single unitary with projective flag.
        red = np.einsum("ba,aibj->ij", D, rho.reshape(2, 2, 2, 2))
        rho = sum(a @ rho @ a.T for a in ops)
        out = u @ wave
        fail, quiet = out[end:], out[:end].reshape(-1, 4)
        actual_red = fail.T @ fail.conj()
        first = out[entries[j]]
        check(actual_red, first.T @ first.conj())
        actual_quiet = quiet.T @ quiet.conj()
        red_total += np.trace(actual_red).real
        check(np.trace(actual_quiet) + red_total, 1.)
        # Earlier red times remain disjoint flagged blocks with frozen reference.
        red_error += distance(red, actual_red)
        errors.append(red_error + distance(rho, actual_quiet))
        # Independent latent tree for first crossings only. No renormalization.
        nxt = {}
        for w, state in latent.items():
            for i, a in enumerate(K):
                child, y = w+(i,), a @ state
                # Independent integer decision using length j log2(3/2)+2u.
                rare = sum(k != 0 for k in child)
                if Q(3, 2)**(3*(j-n)) * 4**(3*rare) > 4**n:
                    mass = np.linalg.norm(y)**2
                    crossed += mass
                    stopped += mass / float(weight(child)) / 2**(j*F)
                else:
                    check(y, out[cells[child]])
                    nxt[child] = (gate @ y.ravel()).reshape(2, 2)
        latent = nxt
        live = sum(np.linalg.norm(y)**2 / float(weight(w)) for w, y in nxt.items())
        check(stopped + live / 2**(j*F), 1.)
        assert errors[-1] <= crossed + 1e-11
        rho = gate @ rho @ gate.conj().T
        wave.fill(0)
        wave[:end] = (quiet @ gate.T).reshape(end, 2)
    bound = 2**(-n*(R-F))
    assert 0 < max(errors) <= crossed + 1e-11 <= bound + 2e-11 < 1
    return max(errors), errors[-1], crossed, bound


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    calibration()
    # Record a port bit coherently, mix, then feed the retained bit back.
    record = np.eye(4)[[0, 1, 3, 2]]
    control = np.eye(4)[[0, 3, 2, 1]]
    rotation = np.array([[3., 4.], [-4., 3.]]) / 5
    gates = {"feedback A": control @ np.kron(H, I) @ record,
             "feedback B": control @ np.kron(np.diag([1., 1j]) @ rotation, H) @ record}
    for n in (4, 5, 6):
        model = build(n)
        print("                 max error   final error   first mass   upper bound")
        for name, gate in gates.items():
            print("    " + name, *(f"{x:12.8f}" for x in feedback(n, model, gate)))
    print("All checks passed. Errors include every first-red block and the quiet state.")
