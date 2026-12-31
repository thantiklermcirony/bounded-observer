"""Finite checks for Rate.md. Python 3.10+ with assertions enabled."""
from fractions import Fraction as F
from itertools import permutations, product


def score(bag, variant=False):
    if 2 in bag:
        return F(1)
    count = bag.count(1)
    if variant and count == 10:
        return F(1, 81)
    return {1: F(-1, 3), 2: F(1, 9), 4: F(1, 81)}.get(count, F(1))


def source_cycles(p, q):
    """Pull endpoint cycles back through p. Emit source indices for each cycle."""
    inv = {j: i for i, j in enumerate(p)}
    todo = set(p)
    result = []
    while todo:
        j = max(todo)
        cycle = []
        while j in todo:
            todo.remove(j)
            cycle.append(inv[j])
            j = q[inv[j]]
        result.append(tuple(cycle))
    return tuple(result)


def compare(x, y, cycles):
    return tuple(min(2, sum(x[i] + y[i] for i in cycle)) for cycle in cycles)


def permute(p, colors):
    out = [None] * len(p)
    for t, j in enumerate(p):
        out[j] = colors[t]
    return tuple(out)


def sign(x, colors):
    return 1 if not any(x) or colors[x.index(1)] == 0 else -1


def check_entries(k):
    words = tuple(product(range(3), repeat=k))
    low = [x for x in words if sum(x) <= 1]
    endpoints = tuple(permutations(range(k)))
    entries = grams = 0

    # Relabel all endpoints together to put the first permutation at identity.
    # Commutative cycle products are unaffected by the choice of starting point.
    for q in endpoints:
        cycles = source_cycles(tuple(range(k)), q)
        for x, y in product(words, repeat=2):
            r = score(compare(x, y, cycles))
            if sum(x) >= 2 or sum(y) >= 2:
                assert F(1, 81) <= r <= 1
            entries += 1

    # Check both permutations explicitly against a separate coloring calculation.
    for p, q in product(endpoints, repeat=2):
        cycles = source_cycles(p, q)
        colors = [c for c in words if permute(p, c) == permute(q, c)]
        assert len(colors) == 3 ** len(cycles)
        for x, y in product(low, repeat=2):
            r = score(compare(x, y, cycles))
            assert r == F(sum(sign(x, c) * sign(y, c) for c in colors), len(colors))
            if x == y and any(x):
                assert r == 1
            grams += 1
    print("order", k, "entries up to endpoint relabeling", entries, "low Gram entries", grams)


def fixed_form(u, v, variant=False):
    # Lists are (weight, tuple of labels), all with identity permutation.
    return sum(a * b * score(tuple(min(2, i + j) for i, j in zip(x, y)), variant)
               for a, x in u for b, y in v)


def witnesses(k):
    def marked(start, length, label):
        return (0,) * start + (label,) * length + (0,) * (k - start - length)

    u = [(F(1, 3), (0,) * k)] + [(F(1, k), marked(t, 1, 1)) for t in range(k)]
    v = [(1, marked(0, 1, 2))]
    a = fixed_form(u, u)
    b = fixed_form(u, v)
    c = fixed_form(v, v)
    assert (a, b, c) == (F(8, 9 * k), F(4, 3), 1)
    assert b * b / (a * c) == 2 * k
    print("order", k, "squared excess over one", 2 * k, end="")
    m = k // 5
    if m:
        v = [(F(1, m), marked(5 * t, 5, 1)) for t in range(m)]
        b = fixed_form(u, v, True)
        c = fixed_form(v, v, True)
        assert b == F(4, 3) and c == (1 + F(80, m)) / 81
        assert b * b / (a * c) == F(162 * k * m, m + 80)
        print(" variant", b * b / (a * c), end="")
    print()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    for variant in (False, True):
        for n in range(3):
            for y in product(range(3), repeat=n):
                assert score(y + y, variant) == score(y, variant) ** 2
        signed = [(1, (0,)), (1, (1,)), (-1, (2,))]
        assert fixed_form(signed, signed, variant) == F(-5, 3)
    print("Both tables pass every short duplicate test. Signed score -5/3.")
    for k in range(1, 5):
        check_entries(k)
    for k in (1, 2, 3, 5, 10, 25, 100):
        witnesses(k)
