"""Attempts to break spin_holds_it.py, for WHERE_THE_MATTER_COMES_FROM.md: longer runs, and a spin whose short waves are made heavy by hand. numpy only, about a minute on 12 cores. It stops by the clock.

clean: to the cost M^+ M is added (r W)^2, with W = 1 - H^+ H / D^2 and H the plain step. W is nothing for waves alike everywhere and near 1 for short waves. That is put in by hand.
twice: how alike two places look that lie two steps of one kind apart. In an open room it is near 0 as well."""
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, permutations

import numpy as np

import hold_the_room as H
import spin_holds_it as S
from other_doors import doors

R_CLEAN = 2.


def parts(U):
    G, T, M = S.build(U)
    d, N, s = len(U), len(T[0]), G.shape[1]
    P = sum(T)
    W = np.eye(N) - H.dag(P) @ P / d ** 2
    return G, T, M, P, W, d, N, s


def price(U, beta, n, m2):
    G, T, M, P, W, d, N, s = parts(U)
    C = H.dag(M) @ M + np.kron(np.eye(s), R_CLEAN ** 2 * W @ W) + m2 * np.eye(s * N)
    return S.light_price(U, beta, 0, m2) - n * np.linalg.slogdet(C)[1]


def push(U, beta, n, m2):
    F = S.light_push(U, beta, 0, m2)
    q = U.shape[1]
    G, T, M, P, W, d, N, s = parts(U)
    R = np.linalg.inv(H.dag(M) @ M + np.kron(np.eye(s), R_CLEAN ** 2 * W @ W) + m2 * np.eye(s * N))
    A = (R @ H.dag(M)).reshape(s, N, s, N)
    B = np.einsum('axay->xy', R.reshape(s, N, s, N))
    B = -(R_CLEAN / d) ** 2 * (B @ W + W @ B) @ H.dag(P)
    for i in range(d):
        X = (T[i] @ (np.einsum('ab,bxay->xy', G[i], A) + B)).reshape(q, q, q, q)
        X = np.einsum('aibi->ab', X) - np.einsum('iaib->ab', X).T
        F[i] -= 1j * n * (X - H.dag(X))
    return F


def look(U):
    q, V, d = U.shape[1], H.dag(U), len(U)
    L = [U[i] @ V[j] for i, j in combinations(range(d), 2)]
    one = [abs(np.trace(a)) ** 2 / q ** 2 for a in L]
    two = [abs(np.trace(a @ a)) ** 2 / q ** 2 for a in L]
    mix = [abs(np.trace(U[i] @ V[j] @ U[k] @ V[l])) ** 2 / q ** 2 for i, j, k, l in permutations(range(d), 4) if i < k and j < l]
    return H.rings(U).mean() / q, np.mean(one), np.max(one), np.mean(two), np.max(two), np.mean(mix), np.max(mix)


def work(job):
    name, d, mark, clean, rest = job
    doors(d)
    G = S.tables(d).copy()
    G[0] *= 1 + mark
    S.KIND.update(G=G, pairs=True)
    H.price, H.push, H.look = (price, push, look) if clean else (S.price, S.push, look)
    if rest is None:
        rng = np.random.default_rng(5)
        U = H.turn(H.draw(rng, 3), np.array([np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0] for _ in range(d)]), .3)
        D = H.draw(rng, 3)
        return (price(H.turn(D, U, 1e-5), 2., 1.5, .1) - price(H.turn(D, U, -1e-5), 2., 1.5, .1)) / 2e-5, np.einsum('iab,iba->', push(U, 2., 1.5, .1), D).real
    return name, d, H.run(rest)


if __name__ == '__main__':
    t0 = time.time()
    secs = 3 if len(sys.argv) > 1 else 54
    a, b = work(('', 5, 0, True, None))
    print(f'clean spin: the push agrees with the price, {a:.5f} and {b:.5f}')
    todo = [('spin', 5, 0, False, (8, 12., 1)), ('spin', 5, 0, False, (12, 3., 1)), ('spin, door 1 turned in sign', 5, -2., False, (8, 3., 1)), ('spin', 6, 0, False, (6, 1.8, 1)),
            ('clean spin', 5, 0, True, (8, 3., 1)), ('clean spin', 5, 0, True, (8, 12., 1))]
    jobs = [(n, d, m, c, (q, b, k, .05, st, secs, 500 + 7 * i + a)) for i, (n, d, m, c, (q, b, k)) in enumerate(todo) for a, st in enumerate(('spread', 'together'))]
    with ProcessPoolExecutor(12) as ex:
        got = list(ex.map(work, jobs))
    print('   matter                        doors  records   ring   start       same   near  worst   twice  worst   mixed  worst    rounds   room?')
    for name, d, (job, v, ok, k) in got:
        print(f'   {name:28s} {d:4d}   {job[0]:5d}   {job[1]:5.1f}   {job[4]:8s}  {v[0]:5.2f}  {v[1]:5.3f}  {v[2]:5.3f}   {v[3]:5.3f}  {v[4]:5.3f}   {v[5]:5.3f}  {v[6]:5.3f}   {k:6d}     {"yes" if v[0] > .9 and v[1] < .2 else "no"}')
    print(f'   {time.time() - t0:.0f} seconds', file=sys.stderr)
