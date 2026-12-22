"""Dense autonomous Hamiltonian replay, Python 3.10+ and NumPy.

Run from this directory with python transport.py. No random samples.
"""

from math import comb, pi, sin, sqrt
from fractions import Fraction as F

import numpy as np


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=2e-11, rtol=0)


def eye(n):
    return np.eye(n, dtype=complex)


def adj(x):
    return x.conj().T


def julia(k):
    # Dilation on live and one fresh failure route. Rows label outputs.
    u, s, vh = np.linalg.svd(k)
    if max(s) > 1 + 1e-13:
        raise ValueError("A selected branch must be a contraction")
    defect = np.sqrt(np.maximum(0, 1-s*s))
    return np.block([[k, (u * defect) @ adj(u)],
                     [(adj(vh) * defect) @ vh, -adj(k)]])


def build(a, b, N):
    n = len(a[0])
    d = len(a)
    if d != len(b) or N < d+3:
        raise ValueError("Pad the words and provide enough clock edges")
    q = n*n
    routes = 2*(d+1)
    width = routes*q*3
    # Coordinates within each layer: arm, flag, data pair, stationary pointer.
    ix = np.arange(width).reshape(2, d+1, q, 3)
    splitter = np.array([[1, 1], [1, -1]])/sqrt(2)
    gates = [np.kron(splitter, eye(width//2))]
    for r, pair in enumerate(zip(a, b, strict=True), 1):
        gate = eye(width)
        for arm, k in enumerate(pair):
            # Only one copy is changed. All previous failures bypass this gate.
            lifted = np.kron(k, eye(n)) if arm == 0 else np.kron(eye(n), k)
            ids = ix[arm, [0, r]].ravel()
            gate[np.ix_(ids, ids)] = np.kron(julia(lifted), eye(3))
        gates.append(gate)
    merge = eye(width)
    live = ix[:, 0].ravel()
    merge[np.ix_(live, live)] = np.kron(splitter, eye(3*q))
    gates.append(merge)
    write = eye(width)
    for arm, step in enumerate((1, -1)):
        ids = ix[arm, 0].ravel()
        write[np.ix_(ids, ids)] = np.kron(eye(q), np.roll(eye(3), step, axis=0))
    gates.append(write)
    gates.extend([eye(width)]*(N-d-3))

    H = N*eye((N+1)*width)
    for j, gate in enumerate(gates, 1):
        check(adj(gate) @ gate, eye(width))
        lo, hi = slice((j-1)*width, j*width), slice(j*width, (j+1)*width)
        H[hi, lo] = -sqrt(j*(N+1-j))*gate
        H[lo, hi] = adj(H[hi, lo])
    check(H, adj(H))
    # One initial column per input basis state. Uniform mixture is taken later.
    return H, ix[0, 0, :, 0]


def final_operator(a, b):
    # Independent reference using products and defects, no clock or dilations.
    n = len(a[0])
    q, d = n*n, len(a)
    out = np.zeros((2, d+1, q, 3, q), dtype=complex)
    words = []
    for arm, letters in enumerate((a, b)):
        w = eye(n)
        for r, k in enumerate(letters, 1):
            vals, basis = np.linalg.eigh(eye(n)-adj(k)@k)
            defect = (basis*np.sqrt(np.maximum(vals, 0))) @ adj(basis)
            failure = defect@w/sqrt(2)
            out[arm, r, :, 0, :] = (np.kron(failure, eye(n)) if arm == 0
                                     else np.kron(eye(n), failure))
            w = k @ w
        words.append(w)
    u, v = np.kron(words[0], eye(n)), np.kron(eye(n), words[1])
    out[0, 0, :, 1, :] = (u+v)/2
    out[1, 0, :, 2, :] = (u-v)/2
    score = (np.trace(words[0])*np.trace(words[1]).conjugate()).real/q
    return out, score


def replay(name, a, b, N, expected, detail=False):
    q, d = len(a[0])**2, len(a)
    m = d+3
    H, seed = build(a, b, N)
    eigen, V = np.linalg.eigh(H)
    check(eigen, np.repeat(2*np.arange(N+1), H.shape[0]//(N+1)))
    init = adj(V)[:, seed]
    reference, target = final_operator(a, b)
    check(target, float(expected[1]-expected[2]))
    print(f"{name} | dimension {len(H)} | {N} edges | write edge {m}")
    if N == 2*m-1:
        # Exact period mean in spectral form. Keep all coherences within
        # each degenerate energy space and remove only cross-energy terms.
        mean = np.zeros((3, 3), dtype=complex)
        width = H.shape[0]//(N+1)
        for energy in range(N+1):
            section = slice(energy*width, (energy+1)*width)
            block = (V[:, section] @ init[section]).reshape(-1, 3, q)
            mean += np.einsum("ask,atk->st", block, block.conj()) / q
        check(mean, (np.diag(np.array(expected, dtype=float))+np.diag([1, 0, 0]))/2)
        print(f"  period mean from energy blocks = {(mean[1,1]-mean[2,2]).real:.9f}")
    for t in (pi/2, pi/2-0.2, pi/2+0.2, 0.83, pi):
        # Evolve with the full dense H, with no final gate or clock projection.
        psi = V @ (np.exp(-1j*t*eigen)[:, None]*init)
        check(adj(psi)@psi, eye(q))
        psi = psi.reshape(N+1, 2, d+1, q, 3, q)
        reduced = np.einsum("prfisk,prfitk->st", psi, psi.conj()) / q
        x = sin(t)**2
        finished = sum(comb(N, j)*x**j*(1-x)**(N-j) for j in range(m, N+1))
        want = finished*np.array(expected, dtype=float)
        want[0] += 1-finished
        check(reduced, np.diag(want))
        p = np.diag(reduced).real
        check(p[1]-p[2], finished*target)
        if t == pi/2:
            # Compare full coherent maps including all failure modes. The
            # square root of a numerically zero defect can cost ~1e-8.
            check(psi[:-1], 0)
            np.testing.assert_allclose(psi[-1], reference, atol=6e-8, rtol=0)
            if detail:
                flags = (abs(psi[-1, :, 1:])**2).sum(axis=(2, 3, 4))/q
                print("  first failure masses A then B:", " ".join(
                    f"{v:.9f}" for v in flags.ravel()))
                if flags.min() <= 0:
                    raise AssertionError("The test must exercise all failure modes")
        if t == pi/2 or (detail and t in (0.83, pi/2-0.2)):
            print(f"  t={t:.9f}  F={finished:.9f}  p0={p[0]:.9f}"
                  f"  p+={p[1]:.9f}  p-={p[2]:.9f}  mean={p[1]-p[2]:.9f}")


if __name__ == "__main__":
    # Rows carry complex phases. Both letters on both rails can lose amplitude.
    a = [np.array([[3, -2], [4, 1.5]])/5, np.diag([1, 0.5j])]
    b = [np.array([[3, 2j], [4j, 1.5]])/5, np.diag([-0.5, -1j])]
    replay("Two nonunitary words", a, b, 8,
           (F(39, 64), F(107, 640), F(143, 640)), True)
    replay("Same words, unknown time", a, b, 9,
           (F(39, 64), F(107, 640), F(143, 640)))
    replay("Quarter turn vs identity", [np.diag([1, 1j])], [eye(2)], 4,
           (0, F(3, 4), F(1, 4)))
    replay("Half turn vs identity", [np.diag([1, -1])], [eye(2)], 4,
           (0, F(1, 2), F(1, 2)))
    loss = F(comb(8, 4), 5**8)
    print("N=8, m=5, within 1/5 of transfer: unfinished mass <=", loss)
    print("PASS unitary links, Hermitian H, spectrum, full transfer map, pointer state")
