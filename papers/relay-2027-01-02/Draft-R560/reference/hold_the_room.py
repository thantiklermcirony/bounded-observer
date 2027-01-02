"""Does the room in a fold stay open when its doors are free? For WHY_ORDER_LEAVES_NO_MARK.md. numpy only, about a minute on 12 cores.

Two blocks share five doors. Door i turns q records by a lossless table U[i]. Each ring of six steps, out i, back j, out k, back i, out j, back k, costs b q (1 - its closing / q). Matter: n kinds of
waves that go from one record to another and count with the sign turned. They bring a factor det(L + m m)^n, with L what such a wave costs on the two blocks.
same: how alike two walks look that use the same doors in another order. near: how alike two neighbour places look. A room needs same near 1 and near close to 0."""
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations

import numpy as np

DOORS = 5
PAIRS = {i: [(j, k) for j, k in combinations(range(DOORS), 2) if i not in (j, k)] for i in range(DOORS)}
TRIPLES = list(combinations(range(DOORS), 3))


def dag(a):
    return np.conj(np.swapaxes(a, -1, -2))


def rings(U):
    V = dag(U)
    return np.array([np.trace(U[i] @ V[j] @ U[k] @ V[i] @ U[j] @ V[k]).real for i, j, k in TRIPLES])


def price(U, beta, n, m2):
    s = -beta * rings(U).sum()
    if n:
        q = U.shape[1]
        H = sum(np.kron(u, u.conj()) for u in U)
        s -= n * np.linalg.slogdet((DOORS + m2) ** 2 * np.eye(q * q) - dag(H) @ H)[1]
    return s


def push(U, beta, n, m2):
    q, V = U.shape[1], dag(U)
    F = np.empty_like(U)
    for i in range(DOORS):
        j, k = np.array(PAIRS[i]).T
        X, Y = U[i] @ (V[j] @ U[k]) @ V[i], U[j] @ V[k]
        C = (X @ Y - Y @ X).sum(0)
        F[i] = -.5j * beta * (C - dag(C))
    if n:
        T = [np.kron(u, u.conj()) for u in U]
        H = sum(T)
        R = np.linalg.solve((DOORS + m2) ** 2 * np.eye(q * q) - dag(H) @ H, dag(H))
        for i in range(DOORS):
            G = (T[i] @ R).reshape(q, q, q, q)
            g = np.einsum('aibi->ab', G) - np.einsum('iaib->ab', G).T
            F[i] += 1j * n * (g - dag(g))
    return F


def turn(P, U, e):
    w, v = np.linalg.eigh(P)
    return (v * np.exp(1j * e * w)[:, None, :]) @ dag(v) @ U


def draw(rng, q):
    a = rng.normal(size=(DOORS, q, q)) + 1j * rng.normal(size=(DOORS, q, q))
    return (a + dag(a)) / 2


def look(U):
    q, V = U.shape[1], dag(U)
    one = np.array([abs(np.trace(U[i] @ V[j])) ** 2 for i, j in combinations(range(DOORS), 2)]) / q ** 2
    two = np.array([abs(np.trace(U[i] @ V[j] @ U[i] @ V[j])) ** 2 for i, j in combinations(range(DOORS), 2)]) / q ** 2
    a, c, A, C, long = U[0] @ V[-1], U[1] @ V[-1], np.eye(q), np.eye(q), []
    for _ in range(4):
        A, C = A @ a, C @ c
        long.append(np.trace(A @ C @ dag(A) @ dag(C)).real / q)
    return (rings(U).mean() / q, one.mean(), one.max(), two.mean(), *long)


def run(job):
    q, b, n, m2, start, secs, seed = job
    rng = np.random.default_rng(seed)
    if start == 'together':
        U = np.array([np.eye(q, dtype=complex)] * DOORS)
        U = turn(draw(rng, q), U, .05)
    else:
        U = np.array([np.diag(np.exp(1j * rng.uniform(0, 2 * np.pi, q))) for _ in range(DOORS)])
    beta = b * q
    e, L = .5 / np.sqrt(beta * 6 + 4 * n + 1), 10
    t0, out, ok, k = time.time(), [], 0, 0
    while time.time() - t0 < secs:
        P = draw(rng, q)
        h = (np.abs(P) ** 2).sum() / 2 + price(U, beta, n, m2)
        W = U
        d = e * rng.uniform(.7, 1.3)
        P = P - d / 2 * push(W, beta, n, m2)
        for s in range(L):
            W = turn(P, W, d)
            P = P - (d if s < L - 1 else d / 2) * push(W, beta, n, m2)
        h2 = (np.abs(P) ** 2).sum() / 2 + price(W, beta, n, m2)
        k += 1
        if np.log(rng.random()) < h - h2:
            U, ok = W, ok + 1
        if k < 40:
            e *= 1.05 if h2 - h < .5 else .8
        if time.time() - t0 > secs / 3:
            out.append(look(U))
    return job, np.mean(out, 0), ok / k, k


def table(title, jobs, secs, workers=12):
    print(title)
    print('   records   ring  matter  heavy   from spread: same  near  (next)   from together: same  near  (next)   room?')
    todo = [j + (s, secs, 7 * k + a) for k, j in enumerate(jobs) for a, s in enumerate(('spread', 'together'))]
    with ProcessPoolExecutor(workers) as ex:
        got = {r[0][:5]: r for r in ex.map(run, todo)}
    res = {}
    for j in jobs:
        a, b = got[j + ('spread',)], got[j + ('together',)]
        both = [x[1] for x in (a, b)]
        room = all(x[0] > .9 and x[1] < .2 for x in both)
        res[j] = both, room
        print(f'   {j[0]:4d}    {j[1]:5.2f}   {j[2]:3g}    {j[3]:5g}   {a[1][0]:18.2f} {a[1][1]:6.3f} {a[1][3]:6.3f}   {b[1][0]:20.2f} {b[1][1]:6.3f} {b[1][3]:6.3f}     {"yes" if room else "no"}'
              f'    (worst near {max(a[1][2], b[1][2]):.2f}; {a[3]}, {b[3]} rounds)')
    return res


if __name__ == '__main__':
    t0 = time.time()
    quick = len(sys.argv) > 1
    rng = np.random.default_rng(1)
    U = turn(draw(rng, 4), np.array([np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))[0] for _ in range(DOORS)]), .3)
    D = draw(rng, 4)
    a = (price(turn(D, U, 1e-5), 2., 1.5, .1) - price(turn(D, U, -1e-5), 2., 1.5, .1)) / 2e-5
    b = np.einsum('iab,iba->', push(U, 2., 1.5, .1), D).real
    print(f'The push agrees with the price: {a:.6f} and {b:.6f}')
    s = 1.5 if quick else 9
    one = table('1. Light alone', [(8, b, 0, .05) for b in (.05, .1, .2, .4, .8, 1.5, 3., 6., 12.)], s)
    two = table('2. With matter', [(8, b, n, .05) for n in (1, 2, 3) for b in (.2, .8, 3., 12.)], s)
    table('3. Heavy matter, two kinds', [(8, 3., 2, m) for m in (.05, 1., 5., 25., 125.)], s)
    table('4. More records', [(12, 3., n, .05) for n in (0, 1, 2)] + [(12, 3., 2, 1.)], 1.5 * s, 8)
    print('5. Long ways: how alike two ways round a patch of 1, 2, 3, 4 loops each way look')
    for name, res, key in (('light alone, ring 3', one, (8, 3., 0, .05)), ('two kinds of matter, ring 3', two, (8, 3., 2, .05)), ('two kinds of matter, ring 12', two, (8, 12., 2, .05))):
        v = np.mean([x[4:] for x in res[key][0]], 0)
        print(f'   {name:>30}: ' + ', '.join(f'{x:.2f}' for x in v))
    print(f'   {time.time() - t0:.0f} seconds', file=sys.stderr)
