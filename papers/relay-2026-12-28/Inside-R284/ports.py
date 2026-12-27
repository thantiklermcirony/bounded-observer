"""R284 local passive measurement, from R283 pairs.py. Order A0 A1 B1 B0 on each site."""
from itertools import combinations
from math import comb, pi, sqrt

import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=0)


def pulled():
    """Build both raw effects with signed minors in site-major Fock order."""
    o = np.exp(2j*pi/3)
    u = np.array([[sqrt(3), 0, sqrt(3), 0],
                  [1, sqrt(2), -1, sqrt(2)],
                  [1, sqrt(2)*o, -1, sqrt(2)*o**2],
                  [1, sqrt(2)*o**2, -1, sqrt(2)*o]], complex)/sqrt(6)
    check(u.conj().T @ u, np.eye(4))
    rot = np.zeros((8, 8), complex)
    rot[:4, [0, 1, 4, 5]] = u
    rot[4:, [2, 3, 6, 7]] = u.conj()
    vs = []
    for k in range(5):
        rows = list(combinations(range(4), k))
        v = np.zeros((256, len(rows)), complex)
        for cols in combinations(range(8), 2*k):
            idx = sum(1 << ((j+4) % 8) for j in cols)
            for r, a in enumerate(rows):
                out = a + tuple(j+4 for j in a)
                v[idx, r] = np.linalg.det(rot[np.ix_(out, cols)]).conjugate()
        vs.append(v)
    v = np.column_stack(vs)
    check(v.conj().T @ v, np.eye(16))
    parity = np.array([(-1)**a.bit_count() for a in range(16)])
    sign = np.tile(parity, 16)
    m = v @ v.conj().T
    q = (m + sign[:, None]*m*sign[None, :])/2
    # A spectator of odd parity conjugates the mean effect by this sign.
    check(q, sign[:, None]*q*sign[None, :])
    return q, vs[2]


def bases():
    e = np.eye(16)
    t = np.stack([e[0], (e[5]+e[10])/sqrt(2), -e[15]], axis=1)
    s = np.stack([e[3], e[12], (e[5]-e[10])/sqrt(2), e[9], e[6]], axis=1)
    odd = [a for a in range(16) if a.bit_count() % 2]
    o = e[:, odd]
    charge = np.array([(a & 3).bit_count() - (a >> 2).bit_count() for a in odd])
    b = np.column_stack((t, s, o))
    check(b.T @ b, e)
    return t, s, o, charge


def two_sites():
    q, v = pulled()
    t, s, o, charge = bases()
    tt, ss, oo = [np.kron(a, a) for a in (t, s, o)]
    one = np.column_stack((np.kron(t, s), np.kron(s, t)))
    check(q @ np.kron(o, np.column_stack((t, s))), 0)
    check(q @ np.kron(np.column_stack((t, s)), o), 0)
    p2 = np.zeros((9, 5))
    for i in range(3):
        for j in range(3):
            p2[3*i+j, i+j] = sqrt(comb(2, i)*comb(2, j)/comb(4, i+j))
    p2 = p2 @ p2.T
    check(q @ tt, tt @ p2)
    q1 = one.T @ q @ one
    check(q @ one, one @ q1)
    check(np.linalg.eigvalsh(q1), [0]*21 + [1/3]*9)
    z0 = (np.kron(s[:, 2], t[:, 0]) + np.kron(t[:, 0], s[:, 2]))/sqrt(2)
    check(q @ z0, z0/3)
    qo = oo.T @ q @ oo
    check(q @ oo, oo @ qo)
    check(np.linalg.eigvalsh(qo)[-1], 2/3)
    check(qo[:, (charge[:, None] == charge).ravel()], 0)

    d = np.zeros((5, 5))
    d[1, 0] = d[2, 3] = d[3, 4] = 0.5
    d[4, 2] = -0.5
    e = np.zeros((5, 5))
    e[0, 1] = e[2, 4] = e[4, 3] = 0.5
    e[3, 2] = -0.5
    rays = np.column_stack((d.ravel(), e.ravel()))
    a = np.array([1, -1, 0, 0, -1, 1])/2
    b = np.array([1, 1, -2, -2, 1, 1])/sqrt(12)
    for k, sign in enumerate((1, -1)):
        check(ss.T @ v @ ((a + sign*1j*b)/sqrt(2)),
              sqrt(2/3)*np.exp(sign*1j*pi/6)*rays[:, k])
    qs = (2/3)*rays @ rays.T
    check(q @ ss, ss @ qs)
    print("Fock match verified  TT=P2   one defect max=1/3   SS and OO max=2/3")
    return p2, qs, np.column_stack((t, s)), q


