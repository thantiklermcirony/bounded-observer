"""Finite matrix checks for Optimal.md. Python 3.11+, NumPy. No data or writes."""
from itertools import product
from math import sqrt

import numpy as np


def same(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2e-10)


def star(n):
    eye = np.eye(n + 1)
    return np.vstack([eye[0] / sqrt(2*n) + y * eye[1:] / sqrt(2) for y in (1, -1)])


def twisted():
    A = np.array([[0, 1, 1j], [1j, 0, 1], [1, 1j, 0]])
    columns = np.block([[np.ones((3, 1)), A], [np.zeros((3, 1)), np.eye(3)]])
    return np.linalg.qr(columns)[0]


def check(rows, is_star):
    n = rows.shape[1] - 1
    p, q = 1/n, 1-1/n
    t = (1 - sqrt(1 - 8*p/9))/2
    I = np.eye(n + 1)
    same(rows.conj().T @ rows, I)
    F, C = 1/(1-2*t), 3-p/(1-t)
    K, g = F/(C-q*F), 4*t/(1-2*t)**2
    same(F*q*(1+K*q), p/t-3)
    gain = F*(1-K/n)-g*K**2*q
    assert gain > 0
    losses = []
    # All complementary pairs for n <= 6. Two representative pairs at n=16.
    tails = product((0, 1), repeat=n-1) if n <= 6 else [(0,)*(n-1), (1, 0, 1)*5]
    for tail in tails:
        pair, Q, E = [], 0., 0.
        b = np.array((0,) + tail)
        for word in (b, 1-b):
            c = rows[np.arange(n)+n*word].conj().T
            d = rows[np.arange(n)+n*(1-word)].conj().T
            W = d @ d.conj().T
            lam, U = np.linalg.eigh(W)
            same(lam[[0, -1]], [0, 1])
            same(abs(c.conj().T @ U[:, 0])**2, p)
            same(abs(d.conj().T @ U[:, -1])**2, p)
            H, T = U[:, 1:-1], lam[1:-1]
            w = (H.conj().T @ c)/np.sqrt(T[:, None])
            v = (H.conj().T @ d)/np.sqrt(T[:, None])
            overlaps = np.sum(v.conj()*w, axis=0)
            same(np.sum(abs(v)**2, axis=0), q)
            same(sum(1/T-2), n*sum(q*q-abs(overlaps)**2))
            E += sum(1/T-2)
            f = T/(T-t)
            for i in range(n):
                a, r = c[:, i], d[:, i]
                D = np.outer(r, r.conj())
                L = W + (np.outer(a, a.conj())-D)/3
                pair.append(np.linalg.eigvalsh(L)[0])
                # Verify the inverse formula directly on the orthogonal complement.
                R = U[:, 1:]
                B = R.conj().T @ (W - t*I - D/3) @ R
                assert np.linalg.eigvalsh(B)[0] > 0
                z = R.conj().T @ a
                direct = np.vdot(z, np.linalg.solve(B, z)).real
                wi, vi = w[:, i], v[:, i]
                formula = np.vdot(wi, f*wi) + abs(np.vdot(vi, f*wi))**2/(C-np.vdot(vi, f*vi))
                same(direct, formula)
                Q += direct
        assert Q >= 2*n*(p/t-3)+gain*E-2e-10
        assert min(pair) <= t+2e-10
        if is_star:
            same(pair, t)
            same(E, 0.)
        else:
            assert min(pair) < t-0.01 and E > 0
        losses.extend(pair)
    name = "star" if is_star else "twisted"
    print(f"{name:7} n={n:2} cases={len(losses):3} min={min(losses):.9f} bound={t:.9f}")


if __name__ == "__main__":
    for size in (2, 3, 4, 5, 6, 16):
        check(star(size), True)
    check(twisted(), False)
