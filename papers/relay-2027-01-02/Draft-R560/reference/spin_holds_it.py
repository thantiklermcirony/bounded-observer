"""Does the one light spin of a fold hold the room open? For WHERE_THE_MATTER_COMES_FROM.md. numpy only, about a minute on 12 cores. It stops by the clock, so the last digits move a little.

Light as in hold_the_room.py. Matter steps from block to block. Door i turns its spin by table G[i] and its records by U[i], and, if it goes from record to record, back by U[i] as well. It counts with the
sign turned and goes both ways, so it brings a factor |det M|^2 with M the sum over doors. same, near and mixed as in hold_the_room.py and other_doors.py.
Its last column looks one step far only. spin_longer.py looks two steps far, and there these rooms turn out to be half open."""
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import hold_the_room as H
from other_doors import doors, look

X, Y, Z, I = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex), np.eye(2, dtype=complex)


def corners(D):
    """D unit vectors in D - 1 directions, all alike: they add to nothing"""
    a = np.eye(D) - 1 / D
    w, v = np.linalg.eigh(a)
    return (v[:, 1:] * math.sqrt(D / (D - 1)))


def tables(D):
    """the steps of spin: corner i laid out in tables that square to one"""
    g = {3: [X, Y], 4: [X, Y, Z], 5: [I, 1j * X, 1j * Y, 1j * Z], 6: [np.kron(X, I), np.kron(Y, I), np.kron(Z, X), np.kron(Z, Y), np.kron(Z, Z)]}[D]
    return np.einsum('im,mab->iab', corners(D), np.array(g))


KIND = {'G': None, 'pairs': True}
light_price, light_push = H.price, H.push


def build(U):
    G = KIND['G']
    T = [np.kron(u, u.conj()) for u in U] if KIND['pairs'] else list(U)
    return G, T, sum(np.kron(g, t) for g, t in zip(G, T))


def price(U, beta, n, m2):
    s = light_price(U, beta, 0, m2)
    if n:
        M = build(U)[2]
        s -= n * np.linalg.slogdet(H.dag(M) @ M + m2 * np.eye(len(M)))[1]
    return s


def push(U, beta, n, m2):
    F = light_push(U, beta, 0, m2)
    if n:
        q = U.shape[1]
        G, T, M = build(U)
        s, N = G.shape[1], T[0].shape[0]
        R = np.linalg.solve(H.dag(M) @ M + m2 * np.eye(len(M)), H.dag(M)).reshape(s, N, s, N)
        for i in range(len(U)):
            W = T[i] @ np.einsum('ab,bxay->xy', G[i], R)
            if KIND['pairs']:
                W = W.reshape(q, q, q, q)
                W = np.einsum('aibi->ab', W) - np.einsum('iaib->ab', W).T
            F[i] -= 1j * n * (W - H.dag(W))
    return F


def work(job):
    name, d, sort, mark, pairs, rest = job
    doors(d)
    G = tables(d) if sort == 'spin' else np.ones((d, 1, 1), complex)
    G = G.copy()
    G[0] *= 1 + mark
    KIND.update(G=G, pairs=pairs)
    H.price, H.push, H.look = price, push, look
    if rest is None:
        rng = np.random.default_rng(3)
        U = H.turn(H.draw(rng, 4), np.array([np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))[0] for _ in range(d)]), .3)
        D = H.draw(rng, 4)
        return (price(H.turn(D, U, 1e-5), 2., 1.5, .1) - price(H.turn(D, U, -1e-5), 2., 1.5, .1)) / 2e-5, np.einsum('iab,iba->', push(U, 2., 1.5, .1), D).real
    return name, d, H.run(rest)


if __name__ == '__main__':
    t0 = time.time()
    quick = len(sys.argv) > 1
    todo = [('spin', 5, 'spin', 0, True, (8, .8, 1)), ('spin', 5, 'spin', 0, True, (8, 3., 1)), ('spin', 5, 'spin', 0, True, (8, 12., 1)), ('plain step', 5, 'plain', 0, True, (8, 3., 1)),
            ('spin, door 1 stronger by .3', 5, 'spin', .3, True, (8, 3., 1)), ('spin, door 1 stronger by 1', 5, 'spin', 1., True, (8, 3., 1)), ('spin, door 1 turned in sign', 5, 'spin', -2., True, (8, 3., 1)),
            ('spin, one record, 1 kind', 5, 'spin', 0, False, (8, 3., 1)), ('spin, one record, 8 kinds', 5, 'spin', 0, False, (8, 3., 8)),
            ('spin', 4, 'spin', 0, True, (8, 6., 1)), ('spin', 6, 'spin', 0, True, (6, 1.8, 1)), ('no matter', 5, 'spin', 0, True, (8, 3., 0))]
    for d, sort, pairs in ((5, 'spin', True), (5, 'plain', True), (5, 'spin', False), (4, 'spin', True), (6, 'spin', True)):
        a, b = work(('', d, sort, .2, pairs, None))
        print(f'{d} doors, {sort}, {"from record to record" if pairs else "one record"}: the push agrees with the price, {a:.5f} and {b:.5f}')
    secs = 2.5 if quick else 26
    jobs = [(n, d, s, m, p, (q, b, k, .05, st, secs, 300 + 7 * i + a)) for i, (n, d, s, m, p, (q, b, k)) in enumerate(todo) for a, st in enumerate(('spread', 'together'))]
    with ProcessPoolExecutor(12) as ex:
        got = list(ex.map(work, jobs))
    print('   matter                         doors  records   ring   start       same   near  worst   mixed  worst    rounds   room?')
    for name, d, (job, v, ok, k) in got:
        print(f'   {name:30s} {d:4d}   {job[0]:5d}   {job[1]:5.1f}   {job[4]:8s}  {v[0]:5.2f}  {v[1]:5.3f}  {v[2]:5.3f}   {v[3]:5.3f}  {v[4]:5.3f}   {k:6d}     {"yes" if v[0] > .9 and v[1] < .2 else "no"}')
    print(f'   {time.time() - t0:.0f} seconds', file=sys.stderr)
