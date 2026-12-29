"""R391. Exact synthetic exchange histories. Python 3.10+, standard library."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, prod


def partitions(n, rows, top=None):
    if n == 0:
        yield ()
    elif rows:
        for k in range(min(n, top or n), 0, -1):
            for tail in partitions(n - k, rows - 1, k):
                yield (k,) + tail


def multiplicity(shape, d):
    a = shape + (0,) * (d - len(shape))
    m = prod(F(a[i] - a[j] + j - i, j - i)
             for i, j in combinations(range(d), 2))
    assert m.denominator == 1
    return int(m)


def tableaux_count(shape):
    hooks = (k - j + sum(h > j for h in shape[i + 1:])
             for i, k in enumerate(shape) for j in range(k))
    return factorial(sum(shape)) // prod(hooks)


def dimensions(n, d):
    ms, orbits = [], []
    space = count = 0
    for shape in partitions(n, d):
        m, f = multiplicity(shape, d), tableaux_count(shape)
        ms.append(m)
        space += m * f
        count += f
        freq = Counter(shape + (0,) * (d - len(shape)))
        orbits.append(factorial(d) // prod(map(factorial, freq.values())))
    assert space == d ** n
    assert sum(m * m for m in ms) == comb(n + d*d - 1, n)
    assert gcd(*ms) == gcd(*orbits) == d // gcd(d, n)
    if d == 2:
        assert count == comb(n, n // 2)
    return space, space // gcd(*ms), count


def paths(n, d, a=(1,), total=0, means=()):
    r = sum(a)
    if r == n:
        yield means, F(multiplicity(a, d), d ** n)
        return
    for i in range(min(len(a) + 1, d)):
        b = list(a) + ([0] if i == len(a) else [])
        if i and b[i - 1] == b[i]:
            continue
        content_sum = total + b[i] - i
        b[i] += 1
        theta = F(content_sum, comb(r + 1, 2))
        yield from paths(n, d, tuple(b), content_sum, means + (theta,))


def tensor_permutations(n, d):
    words = list(product(range(d), repeat=n))
    index = {w: k for k, w in enumerate(words)}
    def swap(w, i, j):
        v = list(w)
        v[i], v[j] = v[j], v[i]
        return index[tuple(v)]
    return {(i, j): [swap(w, i, j) for w in words]
            for i, j in combinations(range(n), 2)}


def natural_permutations(size):
    return {(i, j): [j if k == i else i if k == j else k for k in range(size)]
            for i, j in combinations(range(3), 2)}


def start(size, extra=0):
    # Integer density up to its trace. For size=3, extra=1 gives (3I+J)/12.
    return [[int(i == j) * (3 if extra else 1) + extra
             for j in range(size)] for i in range(size)]


def trace(x):
    return sum(row[i] for i, row in enumerate(x))


def step(x, choices, s):
    # Sum (I+sF) X (I+sF) for the selected involutive permutations F.
    y = [[0] * len(x) for _ in x]
    for f in choices:
        for i, u in enumerate(f):
            a, b, c = x[i], x[u], y[i]
            for j, v in enumerate(f):
                c[j] += a[j] + b[v] + s * (b[j] + a[v])
    return y


def direct(x, schedule):
    denom = trace(x) * prod(4 * len(choices) for choices in schedule)
    def visit(y, word):
        if len(word) == len(schedule):
            yield word, F(trace(y), denom)
            return
        for sign in (-1, 1):
            yield from visit(step(y, schedule[len(word)], sign), word + (sign,))
    result = dict(visit(x, ()))
    assert sum(result.values()) == 1
    return result


def compare_mimics():
    true = tensor_permutations(3, 2)
    reps = [(start(8), true), (start(4), natural_permutations(4)),
            (start(3, 1), natural_permutations(3))]
    for edges in product(true, repeat=4):
        laws = [direct(x, [[rep[e]] for e in edges]) for x, rep in reps]
        assert laws[0] == laws[1] == laws[2]
    print("Three binary slots: 8, 4 and 3 dimensions agree on 81 schedules x 16 outcomes.")


def tracial_tests():
    rep = tensor_permutations(4, 2)
    def mean(device, edges, outer=False):
        law = direct(start(16), [[device[e]] for e in edges])
        return sum(p * (w[0]*w[-1] if outer else prod(w)) for w, p in law.items())
    def comparison(device, a, b):
        i, j = a
        c = tuple(sorted(j if k == i else i if k == j else k for k in b))
        return 2 * mean(device, [b, a, c], True) - mean(device, [b, c])
    for a, b in product(rep, repeat=2):
        assert comparison(rep, a, b) == 1
    for forest in [[], [(0, 1)], [(0, 1), (2, 3)], [(0, 1), (1, 2)],
                   [(1, 2), (0, 1), (2, 3)]]:
        assert mean(rep, forest) == F(1, 2 ** len(forest))
    faulty = rep.copy()
    faulty[0, 1] = rep[0, 2]
    assert comparison(faulty, (0, 2), (0, 1)) == F(1, 4)
    print("Four binary slots: 36 conjugations and 5 forests pass. Mislabelled pair scores 1/4.")


def nested(n, d, m):
    rep = tensor_permutations(n, d)
    levels = [r for r in range(n, 1, -1) for _ in range(m if r > 2 else 1)]
    down = [[v for (i, j), v in rep.items() if j < r] for r in levels]
    law = direct(start(d ** n), down + down[::-1])
    predicted = defaultdict(F)
    table = dict(paths(n, d))
    assert len(table) == dimensions(n, d)[-1] and sum(table.values()) == 1
    for means, p in table.items():
        half = [means[r - 2] for r in levels]
        full = half + half[::-1]
        for word in law:
            predicted[word] += p * prod((1 + s * t) / 2 for s, t in zip(word, full))
    assert law == predicted
    print(f"Nested sweeps n={n} d={d} M={m}: {len(law)} exact outcomes agree.")
    if (n, d) != (3, 2):
        return
    def decode(half):
        return 2 if half[-1] < 0 else int(-1 in half[:m])
    joint = [[F(0)] * 3 for _ in range(3)]
    for word, p in law.items():
        joint[decode(word[:m+1])][decode(word[m+1:][::-1])] += p
    e = F(1, 2 ** m)
    assert joint == [[(2 + e*e)/4, e*(1-e)/4, 0],
                     [e*(1-e)/4, (1-e)**2/4, 0], [0, 0, F(1, 4)]]
    score = sum(row[i] / sum(row) for i, row in enumerate(joint))
    assert score == 6 / (2 + e)
    bound = min(map(sum, joint)) * (score - 2) / 2
    print(f"  Conditional score {score}. Sufficient TV threshold (strict): {bound}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the exact checks are active.")
    for n, d in product(range(2, 17), range(2, 13)):
        dimensions(n, d)
    print("165 size pairs: word orbits, multiplicity gcd, dimensions and commutants agree.")
    print("n d | full tracial-min unrestricted-min")
    for n, d in [(3, 2), (4, 2), (5, 2), (6, 2), (12, 2), (4, 3), (6, 4)]:
        print(n, d, "|", *dimensions(n, d))
    compare_mimics()
    tracial_tests()
    for args in [(3, 2, 1), (3, 2, 2), (3, 2, 4), (4, 2, 1), (3, 3, 1)]:
        nested(*args)
