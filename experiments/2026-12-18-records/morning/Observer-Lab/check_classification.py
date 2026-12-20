"""Check the finite-copy classification independently of repo code.

The first test multiplies individual matrix units along each cycle. The second
uses the row-word / transported-column formula. The third sums set partitions.
All kernel comparisons below are exact for the half-integer weights tested.
NumPy is used for spectral checks, which are only numerical.
"""
import itertools as it
import math
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction

import numpy as np


@lru_cache(None)
def inverse(s):
    return tuple(s.index(i) for i in range(len(s)))


@lru_cache(None)
def product(s, t):
    return tuple(s[i] for i in t)


@lru_cache(None)
def orbits(s):
    todo = set(range(len(s)))
    result = []
    while todo:
        i = max(todo)
        seq = []
        while i in todo:
            todo.remove(i)
            seq.append(i)
            i = s[i]
        result.append(tuple(seq))
    return tuple(result)


def matrix_unit_entry(w, x, y):
    a, sigma = x
    b, tau = y
    result = 1
    for cycle in orbits(product(tau, inverse(sigma))):
        first = last = None
        for t in cycle:
            i = inverse(sigma)[t]
            for ell, r, c in ((a[i][0], a[i][2], a[i][1]), b[i]):
                if first is None:
                    first = (ell, r)
                elif last != (ell, r):
                    return 0
                last = (ell, c)
        if first != last:
            return 0
        result *= w[first[0]][first[1]]
    return result


def words(row):
    a, sigma = row
    u = tuple((ell, r) for ell, r, _ in a)
    v = tuple((a[i][0], a[i][2]) for i in inverse(sigma))
    return u, v


def predicted_entry(w, v, sigma, tau):
    cycles = orbits(product(tau, inverse(sigma)))
    return math.prod(w[v[max(c)][0]][v[max(c)][1]] for c in cycles)


def check_algebra(w, k, exhaustive):
    units = [(ell, i, j) for ell, block in enumerate(w)
             for i in range(len(block)) for j in range(len(block))]
    rows = list(it.product(it.product(units, repeat=k), it.permutations(range(k))))
    groups = defaultdict(list)
    for x in rows:
        groups[words(x)].append(x)
    checked = 0
    if exhaustive:
        # This includes *all* entries between different words, not a sample.
        for u, group in groups.items():
            for v, other in groups.items():
                if u == v:
                    continue
                for x, y in it.product(group, other):
                    assert matrix_unit_entry(w, x, y) == 0
                    checked += 1
    lowest = math.inf
    for (_, v), group in groups.items():
        block = np.empty((len(group), len(group)))
        for i, x in enumerate(group):
            for j, y in enumerate(group):
                direct = matrix_unit_entry(w, x, y)
                assert direct == predicted_entry(w, v, x[1], y[1])
                checked += 1
                block[i, j] = direct
        assert np.array_equal(block, block.T)
        lowest = min(lowest, np.linalg.eigvalsh(block)[0])
    assert not exhaustive or checked == len(rows) ** 2
    allowed = all(min(b) >= k - 1 or (len(set(b)) == 1 and b[0] == int(b[0]))
                  for b in w)
    assert (lowest >= -1e-9) == allowed
    print(f"{w!s:24} {k} {len(rows):6d} {len(groups):6d} {checked:8d} "
          f"{'all' if exhaustive else 'within words':>12} {lowest:+.8g}")


def partitions(xs):
    if not xs:
        yield ()
        return
    head, tail = xs[0], xs[1:]
    for p in partitions(tail):
        yield ((head,),) + p
        for i in range(len(p)):
            yield p[:i] + ((head,) + p[i],) + p[i + 1:]


def check_partition_identity():
    tested = 0
    for k in range(1, 7):
        perms = tuple(it.permutations(range(k)))
        # Build invariant partitions independently by testing image sets.
        terms = defaultdict(list)
        for p in partitions(tuple(range(k))):
            maxima = sorted((max(b) for b in p), reverse=True)
            for pi in perms:
                if all({pi[i] for i in b} == set(b) for b in p):
                    terms[pi].append(maxima)
        for weights in (tuple(Fraction(2 * i + 1, 2) for i in range(k)),
                        tuple(Fraction(2 * k - 1 + i, 2) for i in range(k)),
                        (Fraction(2),) * k):
            for pi in perms:
                actual = math.prod(weights[max(c)] for c in orbits(pi))
                expanded = sum(math.prod(weights[h] - i for i, h in enumerate(maxima))
                               for maxima in terms[pi])
                assert expanded == actual
                tested += 1
    print("Exact weighted partition checks:", tested)


def main():
    print("density blocks           k   rows  words  entries       tested minimum")
    check_algebra(((1,), (1, 2)), 3, True)
    check_algebra(((1,), (2, 3)), 3, True)
    for w in (((1, 2),), ((2, 3),), ((3, 4),), ((2, 2),),
              ((2.5, 2.5),), ((1,), (2.5, 3.5))):
        check_algebra(w, 4, False)
    check_partition_identity()
    print("All checks passed.")


if __name__ == "__main__":
    main()
