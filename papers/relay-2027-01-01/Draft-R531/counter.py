"""Finite checks for Counter.md. No experimental data or files required."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import sqrt

import numpy as np


def same(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=3e-12)


def walsh(n):
    return np.array([[(-1)**((i & j).bit_count()) for j in range(n)]
                     for i in range(n)], float)


def frame(l, r):
    """Return character states, raw measurement rows and inclusion from z-perp."""
    eye = np.eye(l+r)
    i, j = np.divmod(np.arange(l*r), r)
    left, right = eye[:l], eye[l:]
    la, rb = left[i]/sqrt(2*r), right[j]/sqrt(2*l)
    rows = np.stack((la+rb, la-rb), axis=1).reshape(2*l*r, l+r)
    states = np.column_stack((walsh(l)[i]/sqrt(2*l), walsh(r)[j]/sqrt(2*r)))
    inc = np.vstack(((sqrt(r)*left[0]+sqrt(l)*right[0])/sqrt(l+r),
                     left[1:], right[1:])).T
    same(inc.T@inc, np.eye(l+r-1))
    same(states@inc@inc.T, states)
    same(rows.T@rows, eye)
    return states, rows, inc


def score(rows, mask_signs):
    """Build the actual signed effect from the complete measurement."""
    return rows.T@(np.kron(mask_signs, [1., -1.])[:, None]*rows)


def law(prob, signs):
    n = len(signs)
    same(prob.sum(axis=(1, 2)), 1)
    same(prob[:, :, 0], (1+signs)/(2*n))
    same(prob[:, :, 1], (1-signs)/(2*n))


def spectrum(l, r):
    n, size = l*r, l+r
    w = walsh(n)
    states, raw, inc = frame(l, r)
    rows = raw@inc
    same(rows.T@rows, np.eye(size-1))
    law(((states@inc@rows.T)**2).reshape(n, n, 2), w)
    full = [score(raw, h) for h in w]
    small = [score(rows, h) for h in w]
    for u in range(n):
        same(np.linalg.eigvalsh(full[u]), [-1]+[0]*(size-2)+[1])
        same(np.linalg.eigvalsh(small[u]), [2/size-1]+[0]*(size-3)+[1])
        same(small[u]@(states[u]@inc), states[u]@inc)
    best = (2+sqrt(2*(size-1)*(size-2)))/size
    found = 0.
    for u, x in combinations(range(n), 2):
        share = (u//r == x//r or u%r == x%r)
        for sign in (1, -1):
            a = np.linalg.eigvalsh(full[u]+sign*full[x])[-1]
            b = np.linalg.eigvalsh(small[u]+sign*small[x])[-1]
            same(a, sqrt(2) if share else 1)
            same(b, (best if sign == 1 else sqrt(2-2/size)) if share else 1)
            found = max(found, b)
    same(found, best)
    return n*(n-1)


def shares():
    # For both choices of product, every single and proper pair are uniform.
    for eta in (1, -1):
        triples = [(a, b, eta*a*b) for a, b in product((1, -1), repeat=2)]
        for values in triples:
            assert values[0]*values[1]*values[2] == eta
        for count in (1, 2):
            for subset in combinations(range(3), count):
                freq = Counter(tuple(values[i] for i in subset) for values in triples)
                assert len(freq) == 2**count and set(freq.values()) == {4//2**count}


def recovery(labels, expected):
    # Since shares carry zero information locally, optimal success is the
    # sum, over surrogate labels, of the largest joint mass with any word.
    n = len(labels)
    count = Counter((int(x), u) for u, x in enumerate(labels))
    best = Counter()
    for (x, _), mass in count.items():
        best[x] = max(best[x], mass)
    assert Fraction(sum(best.values()), n) == expected


def response(w, u, label, eta, prob):
    # For every supported mask, check the score. For the smallest cases,
    # check all three separate question inputs directly as well.
    n = len(w)
    same(prob.sum(), 1.)
    same(prob[:, 0]-prob[:, 1], prob.sum(1)*w[u])
    same(prob[:, 0]-prob[:, 1], prob.sum(1)*eta*w[label])
    if n <= 8:
        for v in np.flatnonzero(prob.sum(1) > 1e-12):
            for a, b in product((1, -1), repeat=2):
                for s, t in product(range(n), repeat=2):
                    z = eta*a*b
                    assert (a*w[label, s])*(b*w[label, t])*(z*w[label, v^s^t]) == w[u, v]


def odd(k):
    m = 2**k
    n = 2*m*m
    w = walsh(n)
    states, base, inc = frame(m, m)
    labels = np.arange(n) % (m*m)
    recovery(labels, Fraction(1, 2))
    averaged = np.zeros((n, n, 2))
    # Sector zero uses compressed effects. Sector one needs both relative signs.
    rows = np.zeros((2*n, 4*m-1))
    rows[:n, :2*m-1] = base@inc
    rows[n:, 2*m-1:] = base
    same(rows.T@rows, np.eye(4*m-1))
    for sector in (0, 1):
        local = states[labels].copy()
        if sector:
            local[n//2:, m:] *= -1
        prepared = np.zeros((n, 4*m-1))
        if sector:
            prepared[:, 2*m-1:] = local
        else:
            prepared[:, :2*m-1] = local@inc
        prob = ((prepared@rows.T)**2).reshape(n, n, 2)
        same(prob.sum(axis=2), np.tile(np.repeat([1-sector, sector], n//2), (n, 1))*2/n)
        averaged += prob/2
        for u in range(n):
            eta = (-1)**(sector*(u//(n//2)))
            response(w, u, labels[u], eta, prob[u])
    law(averaged, w)
    same(np.linalg.eigvalsh(score(rows, w[0])+score(rows, w[n//2]))[-1], 2)
    assert (4*m-2).bit_length() == k+2


def even(k):
    m = 2**k
    n = m*m
    h = m+1  # Half-word indices (1,1), both nonzero.
    w = walsh(n)
    states, raw, inc = frame(m, m)
    rows = np.column_stack((raw@inc, np.zeros(2*n)))
    rows[::2, -1] = w[h]/m
    same(rows.T@rows, np.eye(2*m))
    prepared = np.column_stack((states@inc, np.zeros(n)))
    prob = ((prepared@rows.T)**2).reshape(n, n, 2)
    law(prob, w)
    labels = np.arange(n)
    labels[0] = h
    recovery(labels, Fraction(n-1, n))
    for u in range(1, n):
        response(w, u, u, 1, prob[u])
    prob[0] = 0
    for sign in (1, -1):
        state = prepared[0].copy()
        state[-1] = sign
        state /= sqrt(2)
        amp = (rows@state).reshape(n, 2)
        same(amp[:, 1], 0.)
        same(amp[:, 0], (1+sign*w[h])/(sqrt(2)*m))
        assert (abs(amp[:, 0]) < 1e-12).sum() == n//2
        same(np.sort(amp[:, 0]**2), np.repeat([0., 2/n], n//2))
        response(w, 0, h, sign, amp**2)
        prob[0] += amp**2/2
    law(prob, w)
    same(np.linalg.eigvalsh(score(rows, w[0])+score(rows, w[h]))[-1], 2)
    assert (2*m-1).bit_length() == k+1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    pairs = sum(spectrum(l, r) for l, r in [(1, 2), (2, 2), (2, 4), (4, 4), (4, 8), (8, 8)])
    print('Trusted readout, lengths 1-6. Full and compressed spectra,', pairs, 'signed pairs checked.')
    shares()
    for k in range(1, 5):
        odd(k)
        even(k)
    print('Alternative readouts, lengths 2-9. Both sign laws, suppression and all supported responses passed.')
    print('Single and pair shares uniform. Optimal local recovery 1/2 odd, 1-1/N even. Both separations reach 2.')
