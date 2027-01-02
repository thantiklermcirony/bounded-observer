"""The spin of a fold, let to step further than to the next block. For WHERE_THE_MATTER_COMES_FROM.md. numpy only, about a minute on 12 cores. It stops by the clock.

Neuberger's way: take Q = [[w, M], [M^+, -w]] with M the spin step, w = REACH W - DEPTH and W as in spin_longer.py, and let matter's table be 1 + g sign(Q), g the sign of the block. Where M and W are
nothing it is exactly nothing, for any REACH and DEPTH above nothing. Where W is near 1 it is heavy. Long ways in it fall off fast."""
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import hold_the_room as H
import spin_holds_it as S
from other_doors import doors
from spin_longer import look

REACH, DEPTH = 3., 1.
plain_price, plain_push = S.light_price, S.light_push


def parts(U, m2):
    G, T, M = S.build(U)
    d, N, s = len(U), len(T[0]), G.shape[1]
    P, one = sum(T), np.eye(N)
    a = np.kron(np.eye(s), (REACH - DEPTH) * one - REACH / d ** 2 * P @ H.dag(P))
    b = np.kron(np.eye(s), (REACH - DEPTH) * one - REACH / d ** 2 * H.dag(P) @ P)
    w, V = np.linalg.eigh(np.block([[a, M], [H.dag(M), -b]]))
    g = np.repeat([1., -1.], s * N)
    K = (V * np.sign(w)) @ H.dag(V)
    C = (2 + m2) * np.eye(2 * s * N) + g[:, None] * K + K * g
    return G, T, P, w, V, g, C, d, N, s


def price(U, beta, n, m2):
    s = plain_price(U, beta, 0, m2)
    return s - n * np.linalg.slogdet(parts(U, m2)[6])[1] / 2 if n else s


def push(U, beta, n, m2):
    F = plain_push(U, beta, 0, m2)
    q = U.shape[1]
    G, T, P, w, V, g, C, d, N, s = parts(U, m2)
    A = H.dag(V) @ (np.linalg.inv(C) * g) @ V
    f = np.where(np.sign(w)[:, None] != np.sign(w)[None], 2 / (abs(w)[:, None] + abs(w)[None]), 0.)
    Y = (V @ (A * f) @ H.dag(V)).reshape(2, s, N, 2, s, N)
    Y = (Y + np.conj(np.transpose(Y, (3, 4, 5, 0, 1, 2)))) / 2
    AA, BB = np.einsum('axay->xy', Y[0, :, :, 0]), np.einsum('axay->xy', Y[1, :, :, 1])
    B = REACH / d ** 2 * (BB @ H.dag(P) - H.dag(P) @ AA)
    for i in range(d):
        X = (T[i] @ (np.einsum('ab,bxay->xy', G[i], Y[1, :, :, 0]) + B)).reshape(q, q, q, q)
        X = np.einsum('aibi->ab', X) - np.einsum('iaib->ab', X).T
        F[i] -= 1j * n * (X - H.dag(X))
    return F


def work(job):
    name, d, mark, far, rest = job
    doors(d)
    G = S.tables(d).copy()
    G[0] *= 1 + mark
    S.KIND.update(G=G, pairs=True)
    H.look = look
    if far:
        H.price, H.push = price, push
    if rest is None:
        rng = np.random.default_rng(6)
        U = H.turn(H.draw(rng, 3), np.array([np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0] for _ in range(d)]), .3)
        D = H.draw(rng, 3)
        return (price(H.turn(D, U, 1e-5), 2., 1., .1) - price(H.turn(D, U, -1e-5), 2., 1., .1)) / 2e-5, np.einsum('iab,iba->', push(U, 2., 1., .1), D).real
    return name, d, H.run(rest)


if __name__ == '__main__':
    t0 = time.time()
    secs = 3 if len(sys.argv) > 1 else 54
    a, b = work(('', 5, 0, True, None))
    print(f'far spin: the push agrees with the price, {a:.5f} and {b:.5f}')
    todo = [('far spin', 5, 0, True, (6, 3., 1)), ('far spin', 5, 0, True, (6, 12., 1)), ('far spin', 5, 0, True, (8, 3., 1)), ('far spin', 4, 0, True, (6, 6., 1)), ('far spin, door 1 turned', 5, -2., True, (6, 3., 1)),
            ('waves of turned sign, 2 kinds', 5, 0, False, (8, 3., 2))]
    jobs = [(n, d, m, c, (q, b, k, .05, st, secs, 700 + 7 * i + a)) for i, (n, d, m, c, (q, b, k)) in enumerate(todo) for a, st in enumerate(('spread', 'together'))]
    with ProcessPoolExecutor(12, max_tasks_per_child=1) as ex:
        got = list(ex.map(work, jobs))
    print('   matter                          doors  records   ring   start       same   near  worst   twice  worst   mixed  worst    rounds  kept   room?')
    for name, d, (job, v, ok, k) in got:
        print(f'   {name:30s} {d:4d}   {job[0]:5d}   {job[1]:5.1f}   {job[4]:8s}  {v[0]:5.2f}  {v[1]:5.3f}  {v[2]:5.3f}   {v[3]:5.3f}  {v[4]:5.3f}   {v[5]:5.3f}  {v[6]:5.3f}   {k:6d}   {ok:.2f}   {"yes" if v[0] > .9 and v[1] < .2 and v[3] < .25 else "no"}')
    print(f'   {time.time() - t0:.0f} seconds', file=sys.stderr)
