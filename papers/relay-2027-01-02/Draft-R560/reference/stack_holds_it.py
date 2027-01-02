"""Steps to neighbours only, in a stack of layers. Does it hold the room? For PAST_THE_NEXT_BLOCK.md. numpy and scipy, about five minutes on 12 cores, `quick` for a few seconds. It stops by the clock, so the last digits move a little.

Each layer is a fold: two blocks, A and B, that share the doors. A block meets its doors and the same block one layer up and one layer down. Nothing else. Matter has four states at each block, two of each hand.
In a layer:       (1 + PRICE - REST) - PRICE (plain step) / D + (spin step, which changes the hand).
Between layers:   one hand steps up only, the other down only, each with weight 1. The two ends are open.
The doors' tables are the same in all layers. That is put in.

With B the part that keeps the hand and C the part that changes it, going up one layer is the table T = [[1/B, -C/B], [-C^+/B, C^+ C/B + B]]. Then the whole stack counts as
   det(B)^L det(1 + T^L) det((1 + g e) / 2),   e = (1 - T^L) / (1 + T^L),   g the sign of the hand.
The first two are the middle: the same stack closed to a ring, with one sign turned. The last is what is left at the two ends.
sort: 'ends' counts the last only, 'whole' all three, 'ring' the first two (a stack without ends).
rest: the smallest cost of any wave in the middle, in the rooms as they are. With doors that commute it is REST."""
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import eigh, inv

import hold_the_room as H
import spin_holds_it as S
from other_doors import doors
from spin_longer import look

PRICE, REST, SHORT = 5., .5, np.complex64      # the push is told in short numbers, for speed. The price that decides is told in full.
HOW = {'layers': 8, 'sort': 'ends'}
LOW = []
plain_price, plain_push = S.light_price, S.light_push


def put(a, b, s, N):
    """the table with a from block B to A and b from A to B"""
    z = np.zeros((2, s * N, 2, s * N), complex)
    z[0, :, 1], z[1, :, 0] = a, b
    return z.reshape(2 * s * N, 2 * s * N)


def parts(U):
    G = S.KIND['G']
    T = [np.kron(u, u.conj()) for u in U]
    d, N, s = len(U), len(T[0]), G.shape[1]
    P = np.kron(np.eye(s), sum(T))
    M, K = sum(np.kron(g, t) for g, t in zip(G, T)), sum(np.kron(H.dag(g), t) for g, t in zip(G, T))
    B = (1 + PRICE - REST) * np.eye(2 * s * N) - PRICE / d * put(P, H.dag(P), s, N)
    C = put(M, -H.dag(K), s, N)
    return G, T, B, C, d, N, s


def up(B, C):
    n, Bi = len(B), inv(B)
    E = np.hstack([np.eye(n, dtype=B.dtype), -C])
    F = Bi @ E
    T = H.dag(E) @ F
    T[n:, n:] += B
    return Bi, F, (T + H.dag(T)) / 2


def count(U, L, sort):
    G, T, B, C, d, N, s = parts(U)
    w, V = eigh(up(B, C)[2])
    x, n, out = L * np.log(w), len(B), 0.
    if sort != 'ring':
        g = np.repeat([1., -1.], n)
        out += np.linalg.slogdet((np.eye(2 * n) - g[:, None] * ((V * np.tanh(x / 2)) @ H.dag(V))) / 2)[1]
    if sort != 'ends':
        out += L * np.linalg.slogdet(B)[1] + np.logaddexp(0, x).sum()
    return out


def price(U, beta, n, m2):
    return plain_price(U, beta, 0, m2) - (n * count(U, HOW['layers'], HOW['sort']) if n else 0)


def push(U, beta, n, m2):
    X = plain_push(U, beta, 0, m2)
    if not n:
        return X
    q, L, sort = U.shape[1], HOW['layers'], HOW['sort']
    G, T, B, C, d, N, s = parts(U)
    Bi, F, A = up(B.astype(SHORT), C.astype(SHORT))
    w, V = eigh(A)
    k, x = len(B), L * np.log(w)
    Y = np.zeros_like(A)
    if sort != 'ring':
        g, f = np.repeat(np.array([1, -1], w.dtype), k), -np.tanh(x / 2)
        R = inv(np.eye(2 * k, dtype=A.dtype) + g[:, None] * ((V * f) @ H.dag(V))) * g
        gap = w[:, None] - w[None]
        mid = (w[:, None] + w[None]) / 2
        near = abs(gap) < 1e-3 * mid
        D = np.where(near, -L / 2 / mid / np.cosh(np.clip(L * np.log(mid) / 2, -300, 300)) ** 2, (f[:, None] - f[None]) / np.where(near, 1, gap))
        Y = V @ (D * (H.dag(V) @ R @ V)) @ H.dag(V)
        Y = (Y + H.dag(Y)) / 2
    if sort != 'ends':
        Y = Y + (V * (L / w / (1 + np.exp(-x)))) @ H.dag(V)
    J = Y @ H.dag(F)
    gB = Y[k:, k:] - F @ J + (L * Bi if sort != 'ends' else 0)
    J = J[k:].reshape(2, s, N, 2, s, N)
    gB = np.einsum('axay->xy', gB.reshape(2, s, N, 2, s, N)[1, :, :, 0])
    ba, ab = J[1, :, :, 0], H.dag(J[0, :, :, 1].reshape(s * N, s * N)).reshape(s, N, s, N)
    for i in range(d):
        R = -PRICE / d * gB - np.einsum('axby,ba->xy', ba, G[i]) + np.einsum('ab,bxay->xy', H.dag(G[i]), ab)
        W = (T[i] @ R).reshape(q, q, q, q)
        W = np.einsum('aibi->ab', W) - np.einsum('iaib->ab', W).T
        X[i] -= 1j * n * (W - H.dag(W))
    return X


def row(U, L, ring=0):
    """the whole stack written out, block by block and layer by layer. ring: 0 open ends, -1 closed with one sign turned"""
    G, T, B, C, d, N, s = parts(U)
    n = len(B)
    one, up1 = np.eye(L), np.eye(L, k=-1)
    up1[0, -1] += ring
    return np.block([[np.kron(one, B) - np.kron(up1, np.eye(n)), np.kron(one, C)], [-np.kron(one, H.dag(C)), np.kron(one, B) - np.kron(up1.T, np.eye(n))]])


def watch(U):
    G, T, B, C, d, N, s = parts(U)
    b = B - np.eye(len(B))
    LOW.append(abs(eigh(np.block([[b, C], [H.dag(C), -b]]), eigvals_only=True)).min())
    return look(U)


def work(job):
    global PRICE
    name, PRICE, d, mark, L, sort, rest = job
    doors(d)
    G = S.tables(d).copy()
    G[0] *= 1 + mark
    S.KIND.update(G=G, pairs=True)
    HOW.update(layers=L, sort=sort)
    H.look, H.price, H.push = watch, price, push
    LOW.clear()
    if rest is None:
        rng = np.random.default_rng(6)
        U = H.turn(H.draw(rng, 2), np.array([np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0] for _ in range(d)]), .3)
        D = H.draw(rng, 2)
        whole, ring = np.linalg.slogdet(row(U, L))[1], np.linalg.slogdet(row(U, L, -1))[1]
        return ({'whole': whole, 'ring': ring, 'ends': whole - ring}[sort], count(U, L, sort), (price(H.turn(D, U, 1e-5), 2., 1., .1) - price(H.turn(D, U, -1e-5), 2., 1., .1)) / 2e-5,
                np.einsum('iab,iba->', push(U, 2., 1., .1), D).real)
    got = H.run(rest)
    return name, d, got, np.mean(LOW), min(LOW)


if __name__ == '__main__':
    t0 = time.time()
    secs = 5 if len(sys.argv) > 1 else 165
    for L, sort in ((1, 'whole'), (8, 'whole'), (8, 'ring'), (8, 'ends')):
        a = work(('', 5., 5, .2, L, sort, None))
        print(f'{L} layers, {sort}: written out and by the formula {a[0]:.6f} and {a[1]:.6f}, the push agrees with the price, {a[2]:.4f} and {a[3]:.4f}')
    todo = [('8 layers', 5., 8, (6, 3., 1)), ('8 layers', 5., 8, (6, 12., 1)), ('8 layers', 5., 8, (6, 48., 1)), ('1 layer', 5., 1, (6, 12., 1)), ('8 layers, short waves cheap', 1., 8, (6, 12., 1)), ('8 layers', 5., 8, (8, 12., 1))]
    jobs = [(n, r, 5, 0, L, 'whole', (q, b, k, .05, st, secs * (1.6 if q > 6 else 1), 1300 + 7 * i + a)) for i, (n, r, L, (q, b, k)) in enumerate(todo) for a, st in enumerate(('spread', 'together'))]
    with ProcessPoolExecutor(12, max_tasks_per_child=1) as ex:
        got = list(ex.map(work, jobs))
    print('   matter                        price  records   ring   start       same   near  worst   twice  worst   mixed  worst    rest  least    rounds  kept   room?')
    for (name, d, (job, v, ok, k), mean, low), j in zip(got, jobs):
        print(f'   {name:28s}  {j[1]:4.1f}   {job[0]:5d}   {job[1]:5.1f}   {job[4]:8s}  {v[0]:5.2f}  {v[1]:5.3f}  {v[2]:5.3f}   {v[3]:5.3f}  {v[4]:5.3f}   {v[5]:5.3f}  {v[6]:5.3f}   {mean:.2f}   {low:.2f}   {k:6d}   {ok:.2f}   {"yes" if v[0] > .9 and v[1] < .2 and v[3] < .25 else "no"}')
    print(f'   {time.time() - t0:.0f} seconds', file=sys.stderr)
