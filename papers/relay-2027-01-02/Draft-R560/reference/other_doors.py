"""Attempts to break hold_the_room.py, for WHY_ORDER_LEAVES_NO_MARK.md: longer runs, other numbers of doors, and walks of mixed doors. numpy only, about a minute on 12 cores.

It stops by the clock, so the last digits move a little from run to run. The price of a ring is set so that each door feels about the same in all folds."""
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, permutations

import numpy as np

import hold_the_room as H


def doors(d):
    H.DOORS = d
    H.PAIRS = {i: [(j, k) for j, k in combinations(range(d), 2) if i not in (j, k)] for i in range(d)}
    H.TRIPLES = list(combinations(range(d), 3))


def look(U):
    """ring, near, worst near, and the worst walk i, back j, out k, back l with all four unlike (or the nearest to it)"""
    q, V, d = U.shape[1], H.dag(U), len(U)
    one = [abs(np.trace(U[i] @ V[j])) ** 2 / q ** 2 for i, j in combinations(range(d), 2)]
    two = [abs(np.trace(U[i] @ V[j] @ U[k] @ V[l])) ** 2 / q ** 2 for i, j, k, l in permutations(range(d), 4) if i < k and j < l] if d > 3 else [
        abs(np.trace(U[i] @ V[j] @ U[i] @ V[k])) ** 2 / q ** 2 for i, j, k in permutations(range(d), 3) if j < k]
    return H.rings(U).mean() / q, np.mean(one), np.max(one), np.mean(two), np.max(two)


def work(job):
    d, rest = job
    doors(d)
    H.look = look
    return d, H.run(rest)


if __name__ == '__main__':
    t0 = time.time()
    rng = np.random.default_rng(2)
    for d in (3, 4, 6):
        doors(d)
        U = H.turn(H.draw(rng, 4), np.array([np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))[0] for _ in range(d)]), .3)
        D = H.draw(rng, 4)
        a = (H.price(H.turn(D, U, 1e-5), 2., 1.5, .1) - H.price(H.turn(D, U, -1e-5), 2., 1.5, .1)) / 2e-5
        b = np.einsum('iab,iba->', H.push(U, 2., 1.5, .1), D).real
        print(f'{d} doors: the push agrees with the price, {a:.5f} and {b:.5f}')
    long = [(5, 12, 3., 1, .05), (5, 12, 3., 2, 1.), (5, 12, 3., 2, 5.)]
    other = [(3, 8, 18., 0, .05), (3, 8, 72., 0, .05), (4, 8, 6., 0, .05), (4, 8, 6., 1, .05), (6, 8, 1.8, 1, .05), (6, 8, 1.8, 2, .05)]
    starts = ('spread', 'together')
    with ProcessPoolExecutor(6) as one, ProcessPoolExecutor(6) as two:
        A = [one.submit(work, (d, (q, b, n, m, s, 50, 100 + 7 * k + a))) for k, (d, q, b, n, m) in enumerate(long) for a, s in enumerate(starts)]
        B = [two.submit(work, (d, (q, b, n, m, s, 25, 200 + 7 * k + a))) for k, (d, q, b, n, m) in enumerate(other) for a, s in enumerate(starts)]
        A, B = [x.result() for x in A], [x.result() for x in B]
    for title, got in (('1. Longer runs, five doors', A), ('2. Other numbers of doors', B)):
        print(title)
        print('   doors  records   ring  matter  heavy    start       same   near  worst   mixed  worst    rounds')
        for d, (job, v, ok, k) in got:
            print(f'   {d:4d}   {job[0]:5d}   {job[1]:5.1f}   {job[2]:3d}   {job[3]:6.2f}    {job[4]:8s}  {v[0]:5.2f}  {v[1]:5.3f}  {v[2]:5.3f}   {v[3]:5.3f}  {v[4]:5.3f}    {k}')
    print(f'   {time.time() - t0:.0f} seconds', file=sys.stderr)
