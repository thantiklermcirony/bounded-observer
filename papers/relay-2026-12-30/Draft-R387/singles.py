"""Exact finite checks for Singles.md. Python 3.10+, standard library only."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement
from math import comb, factorial, isqrt, prod


# Each integer mask lists all strict prerequisites in a topological order.
def ideals(pred):
    records = [0]
    for x, need in enumerate(pred):
        records += [I | (1 << x) for I in records if I & need == need]
    return records


def J(pred):
    records = ideals(pred)
    return tuple(sum(1 << i for i, I in enumerate(records) if I != L and I & L == I)
                 for L in records)


def cells(points):
    return tuple(sum(1 << x for x, (i, j) in enumerate(points)
                     if (i, j) != (s, t) and i <= s and j <= t)
                 for s, t in points)


def rectangle(a, b):
    return cells([(i, j) for i in range(a) for j in range(b)])


@cache
def families(n):
    shapes = {'chain': tuple((1 << i) - 1 for i in range(n))}
    for a in range(2, isqrt(n) + 1):
        if n % a == 0:
            shapes[f'{a}x{n // a}'] = rectangle(a, n // a)
    if n >= 6 and n % 2 == 0:
        pred = list(shapes['chain'])
        pred[n // 2] = pred[n // 2 - 1]
        shapes['diamond'] = tuple(pred)
    q = isqrt(2 * n)
    if q >= 4 and q * (q + 1) == 2 * n:
        shapes['shifted'] = cells([(i, j) for i in range(q) for j in range(i, q)])
    if n in (16, 27):
        e = J(J(rectangle(2, 3)))
        shapes['exception'] = e if n == 16 else J(e)
    return shapes


def weights(n, records):
    """Solve the normalized imbalance law without tables of strengths."""
    records = set(records)
    pivots = {}
    constraints = []
    for I in sorted(records):
        coefs = [(1 - 2 * (I >> i & 1)) if I ^ (1 << i) in records else 0
                 for i in range(n)]
        rhs = n - 2 * I.bit_count()
        constraints.append((coefs, rhs))
        if len(pivots) == n:
            continue
        row = list(map(Q, coefs + [rhs]))
        for i in range(n):
            if row[i] and i in pivots:
                row = [x - row[i] * y for x, y in zip(row, pivots[i])]
            elif row[i]:
                pivots[i] = [x / row[i] for x in row]
                break
    assert len(pivots) == n
    w = [Q(0)] * n
    for i in reversed(range(n)):
        w[i] = pivots[i][-1] - sum(pivots[i][j] * w[j] for j in range(i + 1, n))
    assert min(w) > 0
    for row, rhs in constraints:
        assert sum(a * b for a, b in zip(row, w) if a) == rhs
    return w


def traces(pred):
    """Coefficient k multiplies p^k (1-p)^(n-k), without a binomial factor."""
    n = len(pred)
    records = ideals(pred)
    w = weights(n, records)
    extensions = {0: 1}
    totals = [Q(0)] * (n + 1)
    result = [[Q(0)] * (n + 1) for _ in range(n)]
    for I in records:
        sites = [i for i in range(n) if I >> i & 1]
        k = len(sites)
        if k:
            extensions[I] = sum(extensions.get(I ^ (1 << i), 0) for i in sites)
        mass = Q(extensions[I], factorial(k)) ** 2 * prod(w[i] for i in sites)
        assert mass > 0
        totals[k] += mass
        for i in sites:
            result[i][k] += mass
    for k in range(n + 1):
        assert totals[k] == comb(n, k)
        assert sum(row[k] for row in result) == k * totals[k]
    return result


def observe(pred):
    n = len(pred)
    signatures = Counter()
    for x, row in enumerate(traces(pred)):
        d = next(k for k, v in enumerate(row) if v)
        u = next(j for j, v in enumerate(reversed(row)) if v < comb(n, j))
        assert d == 1 + pred[x].bit_count()
        assert u == 1 + sum(mask >> x & 1 for mask in pred)
        signatures[d, u, 4 * row[2] if d == 2 else 0] += 1
    return signatures


@cache
def template(n, name):
    """Predict signatures directly from the order, without evolution."""
    pred = families(n)[name]
    result = Counter()
    for x in range(n):
        d = 1 + pred[x].bit_count()
        u = 1 + sum(mask >> x & 1 for mask in pred)
        t = 0
        if d == 2:
            r = n - u
            assert u % r == 0
            t = n * (r + 1) * (u // r)
        result[d, u, t] += 1
    return result


def prefix(n, name):
    if name == 'chain':
        return n // 2
    if name == 'diamond':
        return n // 2 - 1
    if name == 'shifted':
        return 2
    if name == 'exception':
        return 3 if n == 16 else 4
    return 1


def recover(observations):
    pending = observations.copy()
    found = Counter()

    def remove(n, name, count):
        assert count >= 0
        if count:
            found[n, name] += count
            for key, value in template(n, name).items():
                pending[key] -= count * value
                assert pending[key] >= 0
                if not pending[key]:
                    del pending[key]

    for n in sorted({u for d, u, t in pending if d == 1}, reverse=True):
        if n == 1:
            remove(n, 'chain', pending[1, 1, 0])
            continue
        rest = set(families(n))
        for a in range(2, isqrt(n - 1) + 1):
            if n % a == 0:
                b = n // a
                name = f'{a}x{b}'
                remove(n, name, pending[2, n - a, n * (a + 1) * (b - 1)])
                rest.remove(name)
        assert len({prefix(n, name) for name in rest}) == len(rest)
        for name in sorted(rest, key=lambda s: prefix(n, s), reverse=True):
            k = prefix(n, name)
            u = n + 1 - k
            remove(n, name, pending[k, u, 2 * n * (n - 1) if k == 2 else 0])
    assert not pending
    return found


def check():
    data = {}
    for n in range(1, 28):
        for name, pred in families(n).items():
            assert len(pred) == n
            observations = observe(pred)
            assert observations == template(n, name)
            assert recover(observations) == Counter([(n, name)])
            data[n, name] = observations
            if name == 'exception':
                print('J iteration, size', n, 'universal positions',
                      sorted(d for d, u, _ in observations if d + u == n + 1))
    print('Exact component checks through size 27:', len(data))
    pairs = 0
    for x, y in combinations_with_replacement(data, 2):
        assert recover(data[x] + data[y]) == Counter([x, y])
        pairs += 1
    print('All unordered products of two tested components:', pairs)
    mixed = Counter()
    expected = Counter()
    for i, (key, observations) in enumerate(data.items()):
        for _ in range(1 + i % 3):
            mixed.update(observations)
            expected[key] += 1
    assert recover(mixed) == expected
    print('Mixed product recovered:', sum(expected.values()), 'components,',
          sum(mixed.values()), 'events')
    assert traces(rectangle(2, 6))[0] == traces(rectangle(3, 4))[0]
    # Two chains 0<2, 1<3 versus 0<3, 1<2.
    assert traces((0, 0, 1, 2)) == traces((0, 0, 2, 1))
    print('Fixed bottom ambiguity and labelled chain ambiguity verified')


if __name__ == '__main__':
    check()
