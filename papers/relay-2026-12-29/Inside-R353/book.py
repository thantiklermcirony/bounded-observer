"""R353 book graph. Python 3.11+, NumPy. No external data or random seed."""
from fractions import Fraction as F
from math import cos, pi, sqrt
import numpy as np

M = N = 4  # common leaves, twin pairs
TOL = 1e-11


def graph(w, distorted=False, pages=M):
    # Four twin pairs share all four leaves, plus an asymmetric outside.
    leaves = 2*N
    vertices = leaves + M + 3
    edges = []
    centers, spokes = [], []
    for r in range(N):
        a, b = 2*r, 2*r+1
        centers.append(len(edges))
        edges.append((a, b, w))
        block = []
        for v in (a, b):
            for j in range(pages):
                block.append(len(edges))
                edges.append((v, leaves+j, 3 if distorted and j == r else 1))
        spokes.append(block)
    edges.extend((leaves+i, leaves+j, 1)
                 for i, j in [(0, 1), (0, 4), (1, 5), (1, 6),
                              (2, 4), (2, 5), (3, 6), (4, 6)])
    B = np.zeros((len(edges), vertices))
    for k, (a, b, g) in enumerate(edges):
        B[k, a], B[k, b] = sqrt(g), -sqrt(g)
    d = len(edges) + vertices
    H = np.zeros((d, d))
    H[:len(edges), len(edges):] = B
    H[len(edges):, :len(edges)] = B.T
    return H, np.array(centers), np.array(spokes)


def check(x, y):
    assert np.max(np.abs(x-y)) < TOL


def evolution(H):
    spec, V = np.linalg.eigh(H)
    return lambda t: (V*np.exp(-1j*t*spec))@V.T


def keep(x, rows):
    y = np.zeros_like(x)
    y[rows] = x[rows]
    return y


def test(w):
    H, c, f = graph(w)
    E = np.eye(len(H))[:, c]
    wave = evolution(H)
    lam = M+2*w
    peak = F(8*M*w, lam**2)
    branch = 2*peak*(1-peak)
    tau = pi/sqrt(lam)
    # Full isometries tested on every input column, including superpositions.
    # Equality to a scalar identity also tests the residual copy map.
    for a in [0.13, 0.45, 0.98, 1, 1.125, 1.86, 2, 2.3]:
        x = wave(a*tau)@E
        amp = sqrt(w)*(cos(a*pi)-1)/lam
        for k in range(2*M):
            check(x[f[:, k]], (1 if k < M else -1)*amp*np.eye(N))
        expected = 2*M*w*(1-cos(a*pi))**2 / lam**2
        check(keep(x, f).conj().T @ keep(x, f), expected*np.eye(N))

    U = wave(tau)
    check(U@U@E, E)
    x = E
    for j in range(1, 7):
        y = U@x
        x = y-keep(y, f)
        check(x, ((M-2*w)/lam)**j*E)
    q = U@E
    right = U@keep(q, c)
    left = U@(q-keep(q, c))
    right -= keep(right, c)
    left -= keep(left, c)
    check(right, -left)
    check(right, keep(right, f))
    check(right.conj().T@right, float(branch/2)*np.eye(N))
    print(f"w={w}, {len(H)} coordinates: peak={peak}, miss after 6={(1-peak)**6}, "
          f"two-tick success={branch}")


def hidden_bias():
    H, c, f = graph(1, distorted=True)
    E = np.eye(len(H))[:, c]
    x = evolution(H)(pi/sqrt(8))@E
    # The reference knows the copy. Rows label the spoke, columns the copy.
    raw = np.stack([np.sum(np.abs(x[f[:, k]])**2, axis=0) for k in range(2*M)])
    check(raw.sum(axis=0), 3/4)
    joint = raw / raw.sum()
    check(joint.sum(axis=1), 1/(2*M))
    check(joint.sum(axis=0), 1/N)
    check(joint.reshape(2, M, N).sum(axis=1), 1/(2*N))
    tv = 0.5*np.sum(np.abs(joint-1/(2*M*N)))
    check(tv, 1/4)
    print("Distorted spokes: success=3/4, labels uniform, "
          "joint TV from independent=1/4, side bit independent.")


def two_signals():
    H, c, f = graph(1, pages=2)
    x = evolution(H)(pi/2)[:, c]
    branches = [x[f[:, k]] for k in range(4)]
    for first in branches:
        for side in (0, 1):
            effects = []
            for j in range(2):
                op = np.kron(first, branches[2*side+j])
                effects.append(op.conj().T @ op)
            check(sum(effects), np.eye(N*N)/8)
    print("Two unit-weight signals: eight effects I/8 on all 16 launch directions.")


if __name__ == "__main__":
    test(1)
    test(2)
    hidden_bias()
    two_signals()
    print("Full incidence matrix checks passed (absolute tolerance 1e-11).")
