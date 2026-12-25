"""R142 serial relay. Build the graph from local moves, including their inverses."""
import os
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
from fractions import Fraction
from itertools import product
from math import comb, pi, sin, sqrt
import numpy as np


def model(d, n, sign, flips=(1, 1)):
    """The control is conserved. Only emission depends on its value."""
    assert d >= 1 and n >= 4*d+9 and sign in (-1, 1)
    P, left, right = 0, list(range(1, d+2)), list(range(d+2, 2*d+3))
    L, R, A, B, Q = range(2*d+3, 2*d+8)  # files, receipts, accumulator
    rules = []
    def pair(step, slots, old, new, factor=1.0):
        assert len(set(slots)) == len(slots) == len(old) == len(new)
        rules.append((step, slots, old, new, factor))

    signs = (-1, 1)
    for b in signs:
        pair(0, [P, left[0], right[0]], ('in', 0, 0),
             (0, b, ('park', sign*b)), 1/sqrt(2))
        pair(2*d+4, [left[0], right[0]], ('done', ('park', b)), ('lock', b))
    for lane, file, receipt, start, flip in [
        (left, L, A, 1, flips[0]), (right, R, B, 2*d+5, flips[1])
    ]:
        for x in signs:
            returning = ('copy', x)
            for j in range(d):
                slots = lane[j:j+2]
                pair(start+j, slots, (x, 0), (0, x))
                pair(start+2*d+1-j, slots, (0, returning), (returning, 0))
            pair(start+d, [lane[d], file], (x, 0), ('read', flip*x))
            pair(start+d+1, [lane[d], file], ('read', x), (returning, x))
            for q in (0, 1):
                pair(start+2*d+2, [lane[0], receipt, Q],
                     (returning, 0, q), ('done', x, q ^ int(x < 0)))
    h = 4*d+9
    pair(h-1, [P, left[0], right[0]], (0, 'lock', 'done'), (('out', 0), 0, 0))
    for j in range(n-h):
        pair(h+j, [P], (('out', j),), (('out', j+1),))

    def moves(state):
        for tag, slots, a, b, factor in rules:
            here = tuple(state[i] for i in slots)
            if here == a:
                change = b
            elif here == b:
                change = a
            else:
                continue
            nxt = list(state)
            for i, label in zip(slots, change):
                nxt[i] = label
            yield tuple(nxt), tag, factor

    # No step counter is part of the state. Tags set only the static strengths.
    states = [('in',)+(0,)*Q]
    pos = {states[0]: 0}
    depths = [0]
    edges = []
    for state in states:
        i = pos[state]
        t = depths[i]
        for arm in (left, right):
            assert int(state[P] != 0) + sum(state[j] != 0 for j in arm) == 1
        assert (state[P] != 0) == (t == 0 or t >= h)
        for lane, file, receipt, start in [(left, L, A, 1), (right, R, B, 2*d+5)]:
            assert bool(state[file]) == (t >= start+d+1)
            assert bool(state[receipt]) == (t >= start+2*d+3)
            if state[receipt]:
                assert state[receipt] == state[file]
            if state[lane[d]] == 'read':
                # Probe one local edge on each possible file, including the
                # one not reached here. No claim about later edited dynamics.
                for x in signs:
                    probe = list(state)
                    probe[file] = x
                    copies = [u for u, _, _ in moves(probe)
                              if u[lane[d]] == ('copy', x)]
                    assert len(copies) == 1 and copies[0][file] == x
        assert state[Q] == (int(state[A] < 0) ^ int(state[B] < 0))
        if state[B]:
            assert state[A]*state[B] == sign*flips[0]*flips[1]
        for u, tag, factor in moves(state):
            if u not in pos:
                pos[u] = len(states)
                states.append(u)
                depths.append(t+1)
            j = pos[u]
            assert abs(t-depths[j]) == 1 and min(t, depths[j]) == tag
            edges.append((i, j, tag, factor))
    depth = np.asarray(depths)
    assert len(states) == 2*n+1 and len(edges) == 4*n
    assert np.array_equal(np.bincount(depth), [1]+[2]*n)
    assert np.all(np.bincount([e[0] for e in edges]) == np.where(depth == n, 1, 2))
    # The reduced receiver is diagonal in this basis. Only equal receiver
    # contents may share a complementary configuration.
    partial = {}
    for state in states:
        assert partial.setdefault(state[:A], state[A:]) == state[A:]
    return states, depth, edges


def run(d, n, flips, shape):
    w = np.array([.5 if shape == 'flat' else sqrt((j+1)*(n-j))/n for j in range(n)])
    path = np.diag(w, 1) + np.diag(w, -1)
    eig, V = np.linalg.eigh(path)
    times = n*np.array([.1, .78, pi/3, pi/2, 2*pi/3, 2.4, pi])
    free = V @ (V[0, :, None]*np.exp(-1j*np.outer(eig, times)))
    k, h = 4*d+8, 4*d+9
    if shape == 'flat':
        av = (V**2) @ (V[0]**2)
        for j in (k, h):
            assert abs(av[j:].sum() - (1-(j+.5)/(n+2))) < 2e-12
    else:
        for j, t in enumerate(times):
            p = sin(t/n)**2
            law = [comb(n, l)*p**l*(1-p)**(n-l) for l in range(n+1)]
            assert np.max(abs(abs(free[:, j])**2-law)) < 2e-12
    results = []
    for sign in (-1, 1):
        states, depth, edges = model(d, n, sign, flips)
        H = np.zeros((len(states), len(states)))
        for i, j, tag, factor in edges:
            H[i, j] += w[tag]*factor
        assert np.array_equal(H, H.T)
        W = np.eye(n+1)[depth]
        W[1:] /= sqrt(2)
        assert np.max(abs(H @ W - W @ path)) < 1e-14
        values, U = np.linalg.eigh(H)
        vectors = U @ (U[0, :, None]*np.exp(-1j*np.outer(values, times)))
        assert np.max(abs(vectors - W @ free)) < 2e-12
        read = np.array([0 if not row[-2] else 1-2*row[-1] for row in states])
        assert np.array_equal(read != 0, depth >= k)
        assert np.all(read[read != 0] == sign*flips[0]*flips[1])
        assert np.max(abs((abs(vectors[read != 0])**2).sum(0) -
                          (abs(free[k:])**2).sum(0))) < 2e-12
        results.append((states, vectors))
    (s0, v0), (s1, v1) = results
    shared = set(s0) & set(s1)
    assert shared == {s0[0]} and s1[0] == s0[0]
    overlap = sum(v0[s0.index(x)].conj()*v1[s1.index(x)] for x in shared)
    assert np.max(abs(overlap-abs(free[0])**2)) < 2e-12
    return 2*len(times)


if __name__ == '__main__':
    count = sum(run(d, n, flips, profile)
                for d, n in [(1, 13), (2, 32), (3, 40)]
                for flips in product([-1, 1], repeat=2)
                for profile in ('flat', 'spin'))
    print(count, 'state comparisons with the scalar path')
    print('Both signs and all four file polarities. All charge, copy, readiness and overlap checks passed.')
    print('Flat, d=2. Infinite-time means from launch.')
    print(' n      ready     recombined    control visibility')
    for n in (17, 32, 64, 128, 512, 2048):
        print('%4d   %.6f    %.6f       %.6f' %
              (n, 1-16.5/(n+2), 1-17.5/(n+2), 1.5/(n+2)))
    print('Shaped, d=2 n=32, first traversal from pi/3 through 2pi/3 in t/n.')
    print('Upper bounds on failure probabilities during that interval')
    for label, cutoff in [('ready', 16), ('recombined', 17)]:
        tail = sum(Fraction(comb(32,j)*3**j, 4**32) for j in range(cutoff))
        print('%s %.10f' % (label, tail))
