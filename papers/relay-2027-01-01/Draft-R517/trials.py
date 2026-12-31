"""Exact sign-tree laws and prospective cutoffs for Trials.md.

Python 3.11 standard library. Run python -B trials.py without optimization.
No recordings, randomness, file writes or external services are used.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, log


TRIPLE = ((0, 1), 2)
FIVE = (TRIPLE, (3, 4))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(c, v):
    return tuple(c*x for x in v)


def qubits(r, s=None):
    """Rational coefficients in an orthogonal basis with squared lengths g."""
    g = (1, 1-r*r, 1-s*s if s is not None else 1)
    vectors = [(r, 1, 0), (r, -1, 0), (1, 0, 0)]
    if s is not None:
        vectors += [(-s, 0, 1), (-s, 0, -1)]

    def dot(u, v):
        return sum(a*b*c for a, b, c in zip(g, u, v))

    def jordan(a, b):
        t, x = a[0], a[1:]
        u, y = b[0], b[1:]
        return ((t*u+dot(x, y))/2,) + scale(F(1, 2), add(scale(t, y), scale(u, x)))

    assert all(dot(v, v) == 1 for v in vectors)
    states = [tuple(map(F, (1,)+v)) for v in vectors]
    return states, lambda a: a[0], jordan


def labels(pattern):
    n = max(pattern)+1
    states = [tuple(F(int(i == j)) for j in range(n)) for i in pattern]
    return states, sum, lambda a, b: tuple(x*y for x, y in zip(a, b))


def transcript(shape, model):
    """Postorder signs. Each branch carries its unnormalized survivor."""
    leaves, trace, signed = model

    def evaluate(node):
        if isinstance(node, int):
            return {(): leaves[node]}
        left, right = map(evaluate, node)
        results = {}
        for (u, x), (v, y) in product(left.items(), right.items()):
            avg = scale(F(1, 2), add(scale(trace(x), y), scale(trace(y), x)))
            j = signed(x, y)
            for a in (1, -1):
                results[u+v+(a,)] = scale(F(1, 2), add(avg, scale(a, j)))
        return results

    law = {s: trace(x) for s, x in evaluate(shape).items()}
    assert min(law.values()) >= 0 and sum(law.values()) == 1
    return law


def partitions(n, prefix=(0,)):
    if len(prefix) == n:
        yield prefix
    else:
        for v in range(max(prefix)+2):
            yield from partitions(n, prefix+(v,))


def mean(law, score):
    return sum(p*score(*s) for s, p in law.items())


def parity(a, b):
    return a*b


def trigger(a, b):
    return a if b == -1 else 0


def routed(a, b, c, d):
    return a if b == -1 else c*d


def check_laws():
    for name, shape, size, fn in [
        ("trine", TRIPLE, 3, parity), ("trigger", TRIPLE, 3, trigger),
        ("routed", FIVE, 5, routed)
    ]:
        histogram = Counter(mean(transcript(shape, labels(p)), fn) for p in partitions(size))
        assert min(histogram) == 0 and sum(histogram.values()) == (5 if size == 3 else 52)
        counts = ", ".join(f"{score} x {histogram[score]}" for score in sorted(histogram))
        print(f"{name} partition means and multiplicities   {counts}")

    trine = transcript(TRIPLE, qubits(F(-1, 2)))
    tilted = transcript(TRIPLE, qubits(F(2, 3)))
    for law, weights in [(trine, [11, 9, 9, 3]), (tilted, [51, 1, 15, 5])]:
        assert [law[s] for s in product((1, -1), repeat=2)] == [F(x, sum(weights)) for x in weights]
    assert mean(trine, parity) == -F(1, 8)
    assert mean(tilted, trigger) == -F(1, 18)
    print("trine   (++,+-,-+,--) = (11,9,9,3)/32")
    print("tilted  (++,+-,-+,--) = (51,1,15,5)/72")

    five = transcript(FIVE, qubits(F(2, 3), F(5, 11)))
    first = mean(five, lambda a, b, c, d: trigger(a, b))
    second = mean(five, lambda a, b, c, d: c*d if b == 1 else 0)
    assert first == -F(1, 18) and second == -F(25, 264)
    assert mean(five, routed) == -F(119, 792)
    print("five    mean terms", first, second, "win probability", (1-first-second)/2)


def upper(n, k, p):
    """Exact binomial P[X >= k] by backward recursion from the all-win term."""
    if k > n:
        return F(0)
    x, y = p.numerator, p.denominator
    term = acc = x**n
    for j in range(n, k, -1):
        term, rem = divmod(term*j*(y-x), (n-j+1)*x)
        assert rem == 0
        acc += term
    return F(acc, y**n)


def fair_cutoffs(limit):
    """For each n, return the first k with fair upper tail <= 1/20."""
    k, count = 1, 0
    for n in range(1, limit+1):
        count = 2*count + comb(n-1, k-1)
        if 20*count > 2**n:
            count -= comb(n, k)
            k += 1
        assert 20*count <= 2**n < 20*(count+comb(n, k-1))
        yield n, k, F(count, 2**n)


def fixed(p, target):
    for n, k, size in fair_cutoffs(target[0]):
        miss = 1-upper(n, k, p)
        if 20*miss <= 1:
            assert (n, k) == target and upper(n, k, F(1, 2)) == size
            print(f"fixed p={p}   n={n} k={k} size<={float(size):.12f} miss={float(miss):.12f}")
            return
    raise AssertionError("No cutoff found")


def triggered():
    # First m triggers, requiring k wins. With too few triggers there is no rejection.
    m, k, n = 23, 16, 397
    size = upper(m, k, F(1, 2))
    conditional = upper(m, k, F(5, 6))
    reach = upper(n, m, F(1, 12))
    miss = 1-reach*conditional
    assert max(size, miss) <= F(1, 20)
    assert 1-upper(n-1, m, F(1, 12))*conditional > F(1, 20)
    print(f"trigger   cap={n} m={m} k={k} size<={float(size):.12f} miss={float(miss):.12f}")
    print(f"          trigger quota reached={float(reach):.12f} conditional power={float(conditional):.12f}")

    # An independent check that no smaller cap works in this count-rule family.
    for q, j, _ in fair_cutoffs(n-1):
        if upper(n-1, q, F(1, 12)) < F(19, 20):
            break
        assert upper(n-1, q, F(1, 12))*upper(q, j, F(5, 6)) < F(19, 20)

    def growth(r):
        return ((1+r)*log(1+r)+(1-r)*log(1-r))/2

    t, u = growth(1/8), growth(2/3)/12
    print(f"log growth per ideal triple   trine={t:.12f} tilted={u:.12f} ratio={u/t:.8f}")


if __name__ == "__main__":
    check_laws()
    fixed(F(9, 16), (699, 372))
    fixed(F(911, 1584), (477, 257))
    triggered()
