"""R299. Passive sector readings with one fixed unitary. See Sectors.md."""

from itertools import product
from math import sqrt

import numpy as np


def close(x, y):
    assert np.max(abs(np.asarray(x)-np.asarray(y))) < 4e-12


def verify(U, Q, period):
    """Direct powers on both uniform preparations, with no intermediate tests."""
    D = len(U)
    eye = np.eye(D)
    P = eye-Q
    close(U.conj().T @ U, eye)
    close(Q, Q.conj().T)
    close(Q @ Q, Q)
    m = round(Q.trace().real)
    n = D-m
    state = P/n
    reverse = Q/m
    err = 0.
    for k in range(1, period+1):
        state = U @ state @ U.conj().T
        reverse = U @ reverse @ U.conj().T
        E = np.vdot(Q, state)
        A = np.vdot(P, reverse)
        target = m/D if k < period else 0.
        err = max(err, abs(E-target), abs(A-target*n/m))
    close(err, 0)
    print(f"D={D:3d}  ranks {n:3d}:{m:3d}  reset through {period-1:3d}  "
          f"return {period:3d}  both directions checked")


def smallest():
    # Spectral weights of a single rank-one vector.
    b = (1-sqrt(7/15))/2
    a = (1-b+sqrt((1-b)**2-8/15))/2
    v = np.sqrt([a, b, 1-a-b])
    U = np.diag(np.exp(2j*np.pi*np.arange(3)/5))
    verify(U, np.outer(v, v), 5)
    # Exact checks of the root compatibility identity in the proof.
    for x, y, t in product(range(-4, 5), repeat=3):
        left = (1+t*x)*(1+t*y)*(x*y+t)-(x+t)*(y+t)*(1+t*x*y)
        assert left == -t*(1-t)*(x-1)*(y-1)*(x*y-1)


def tensor(matrices):
    result = np.array([[1.]])
    for a in matrices:
        result = np.kron(result, a)
    return result


def bases(b, d):
    """d unbiased bases in prime dimension b in the cases used below."""
    if b == 2:
        assert d <= 3
        return [np.eye(2), np.array([[1, 1], [1, -1]])/sqrt(2),
                np.array([[1, 1], [1j, -1j]])/sqrt(2)][:d]
    x, y = np.indices((b, b))
    return [np.exp(2j*np.pi*(i*x*x+x*y)/b)/sqrt(b) for i in range(d)]


def digits(d, rank, b, L):
    """d sectors in the construction, binary projection with fraction rank/d."""
    size = (d-1)*L
    h = b**size
    T = b**(d*L)
    V = [tensor([v]*size) for v in bases(b, d)]
    U = np.zeros((d*h, d*h), complex)
    f = []
    for i in range(d):
        for j in range(i):
            close(abs(V[i].conj().T @ V[j])**2, 1/h)
        places = [j for j in range(d*L) if j % d != i]
        labels = [sum(a*b**j for a, j in zip(word, places))
                  for word in product(range(b), repeat=size)]
        phase = np.exp(2j*np.pi*np.array(labels)/T)
        section = slice(i*h, (i+1)*h)
        U[section, section] = (V[i]*phase) @ V[i].conj().T
        f.append(np.mean(phase[None, :]**np.arange(1, T)[:, None], axis=1))
        for j in range(i):
            close(f[i]*np.conj(f[j]), 0)
    rows = np.arange(d)[:, None]
    Y = np.exp(2j*np.pi*rows*np.arange(rank)/d)/sqrt(d)
    Q = np.kron(Y @ Y.conj().T, np.eye(h))
    verify(U, Q, T)


if __name__ == "__main__":
    smallest()
    digits(3, 1, 2, 1)
    digits(3, 1, 3, 1)
    digits(3, 1, 2, 2)
    digits(2, 1, 2, 3)
