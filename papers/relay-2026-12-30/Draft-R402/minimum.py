"""R402. Minimum-width coherent switch. Synthetic finite matrices only."""
from math import pi, sqrt

import numpy as np
from scipy.linalg import block_diag, eigh


def near(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=3.e-11, rtol=0)


def move(dim, source, dest):
    m = np.zeros((dim, dim))
    m[dest, source] = 1.
    return m


def generator(b, d, bob):
    # Reader order Alice, Bob, then hidden space. Bob may have idle levels.
    a10 = np.kron(move(3, 0, 1), np.eye(bob))
    b10 = np.kron(np.eye(3), move(bob, 0, 1))
    a22 = np.kron(move(3, 2, 2), np.eye(bob))
    steps = np.kron(a10, -b.conj().T) + np.kron(b10, b)
    return steps + steps.conj().T + np.kron(a22, d)


def check(b, d, bob, scalar=True):
    m = len(b)
    eye = np.eye(m)
    near(b.conj().T @ b+b @ b.conj().T, eye/2)
    near(d @ b+b @ d, 0.)
    if scalar:
        near(b.conj().T @ b, eye/4)
        near(d @ d, 3*eye/4)
    k = generator(b, d, bob)
    e, v = eigh(k)
    near([e.min(), e.max()], [-1., 1.])

    def column(a, r):
        i = (bob*a+r)*m
        return np.eye(len(e))[:, i:i+m]

    on, off, out = column(0, 0), column(2, 0), column(1, 1)
    near(k @ (on+out), 0.)
    near(k @ k @ on, (on-out)/2)
    for energy, weight in [(-1., .25), (0., .5), (1., .25)]:
        q = v[:, abs(e-energy) < 1.e-10].conj().T @ on
        near(q.conj().T @ q, weight*eye)

    # Take all input columns so the tests include every hidden superposition.
    t = np.arange(96)*2*pi/96
    u = np.einsum("ij,tj,jk->tik", v, np.exp(-1j*t[:, None]*e),
                  v.conj().T @ np.hstack((on, off)), optimize=True)
    near(u[48, :, :m], out)
    if scalar:
        near(u[48, :, m:], -off)
    else:
        near(u[48, :, m:], off @ np.diag([np.exp(-1j*pi/sqrt(2)), -1]))
    read = np.hstack([column(a, 1) for a in range(3)])
    amp = read.conj().T @ u
    gram = amp.conj().transpose(0, 2, 1) @ amp
    p1, p0 = gram[:, :m, :m], gram[:, m:, m:]
    near(gram[:, :m, m:], 0.)
    near(p0, (np.sin(t)**2)[:, None, None]*(b.conj().T @ b))
    near(p1-p0, (np.sin(t/2)**4)[:, None, None]*eye)
    near((p1-p0).mean(0), .375*eye)
    near((p1-p0)[32], (9/16)*eye)
    near((p1-p0)[64], (9/16)*eye)
    if scalar:
        near(p1, (np.sin(t/2)**2)[:, None, None]*eye)
        near(p0, (.25*np.sin(t)**2)[:, None, None]*eye)
    else:
        near(p1[24].diagonal(), [.25, .75])
        near(p0[24].diagonal(), [0., .5])
        near(np.trace(p1, axis1=1, axis2=2)/m, np.sin(t/2)**2)
        near(np.trace(p0, axis1=1, axis2=2)/m, .25*np.sin(t)**2)


if __name__ == "__main__":
    rng = np.random.default_rng(402)
    x = np.array([[0., 1.], [1., 0.]])
    z = np.diag([1., -1.])
    total = 0
    for pairs in (1, 2, 3, 4):
        count = 2*pairs
        d = np.kron(np.eye(pairs), z)*sqrt(3)/2
        for mode in range(3):
            phases = rng.uniform(-pi, pi, pairs) if mode else np.zeros(pairs)
            b = block_diag(*[np.exp(1j*p)*x/2 for p in phases])
            q = np.eye(count)
            if mode == 2:
                shape = (count, count)
                q, _ = np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))
            for bob in (2, 3):
                check(q @ b @ q.conj().T, q @ d @ q.conj().T, bob)
                total += 1
    print(f"{total} minimum-width devices, hidden dimensions 2, 4, 6, 8.")
    print("Width*T = 2pi. Active weights 1/4, 1/2, 1/4. Both tick identities passed.")
    print("All hidden input columns, 96 times. Mean contrast 3/8, window edges 9/16.")
    check(move(2, 1, 0)/sqrt(2), z/sqrt(2), 2, scalar=False)
    print("Non-scalar spectator. Half-tick on 1/4 or 3/4, off 0 or 1/2. Same contrast.")
