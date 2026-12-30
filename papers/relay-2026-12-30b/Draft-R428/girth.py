"""R428. Exact tests of the sixth derivative, Python 3.11 standard library.

Sites in the script start at zero. Rows label inputs, columns label outputs.
All Pauli commutators and trace coefficients use unbounded Python integers.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from random import Random


def transpose(a):
    return tuple(zip(*a))


def scale(a, k):
    return tuple(tuple(k*x for x in row) for row in a)


def add(a, b, k=1):
    return tuple(tuple(x+k*y for x, y in zip(row, col)) for row, col in zip(a, b))


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in transpose(b))
                 for row in a)


def cross(x, y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def cof(a):
    return tuple(cross(a[i], a[j]) for i, j in ((1, 2), (2, 0), (0, 1)))


def det(a):
    return sum(x*y for x, y in zip(a[0], cross(a[1], a[2])))


def odd(j, k):
    g, r = mul(transpose(j), j), mul(k, transpose(k))
    c = add(cof(add(g, r)), add(cof(g), cof(r)), -1)
    if det(j) and det(k):
        assert c == transpose(c)
        assert c[0][0] > 0 and cof(c)[2][2] > 0 and det(c) > 0
    return scale(mul(mul(j, c), k), 320)


def axes(i):
    bit = 1 << i
    return ((bit, 0), (bit, bit), (0, bit))  # X, Y, Z


@lru_cache(maxsize=None)
def action(x, z, u, v):
    """i[P(x,z),P(u,v)] where P(x,z) = i^popcount(x&z) X^x Z^z."""
    y, w = x ^ u, z ^ v
    phase = ((x & z).bit_count() + (u & v).bit_count()
             + 2*(z & u).bit_count() - (y & w).bit_count()) % 4
    return (0, -2, 0, 2)[phase], (y, w)


def moments(fields, edges):
    """Apply i[H,.] six times directly and retain every singleton coefficient."""
    probes = [word for i in range(len(fields)) for word in axes(i)]
    terms = [(x, z, t) for i, row in enumerate(fields)
             for (x, z), t in zip(axes(i), row) if t]
    for (i, j), matrix in edges.items():
        assert i != j
        terms += [(x ^ u, z ^ v, t) for (x, z), row in zip(axes(i), matrix)
                  for (u, v), t in zip(axes(j), row) if t]
    columns = {}
    rows = [[] for _ in range(7)]
    for probe in probes:
        current = {probe: 1}
        for order in range(7):
            rows[order].append(tuple(current.get(w, 0) for w in probes))
            if order == 6:
                break
            nxt = defaultdict(int)
            for word, amp in current.items():
                if not amp:
                    continue
                if word not in columns:
                    adj = []
                    for x, z, t in terms:
                        c, dest = action(x, z, *word)
                        if c:
                            adj.append((dest, c*t))
                    columns[word] = adj
                for out, weight in columns[word]:
                    nxt[out] += weight*amp
            current = nxt
    return tuple(tuple(row) for row in rows)


def block(a, start, end):
    return tuple(row[3*end:3*end+3] for row in a[3*start:3*start+3])


I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ZERO = (0, 0, 0)


def triple(j, k, fields):
    plus = moments(fields, {(0, 1): j, (1, 2): k})
    minus = moments(fields, {(0, 1): j, (1, 2): scale(k, -1)})
    assert plus[:6] == minus[:6]
    assert block(plus[2], 0, 1) == scale(cof(j), 8)
    assert block(plus[2], 1, 2) == scale(cof(k), 8)
    x, y = block(plus[6], 0, 2), block(minus[6], 0, 2)
    assert add(x, y, -1) == scale(odd(j, k), 2)
    return x, y


def five_cycle(rng):
    # Oriented edges i -> i+1 around a pentagon, including 4 -> 0.
    links = [(i, (i+1) % 5) for i in range(5)]
    fields = [draw(rng) for _ in links]
    edges = {}
    for e in links:
        a = matrix(rng)
        while det(a) == 0:
            a = matrix(rng)
        edges[e] = a
    origin = moments(fields, edges)
    joint = []
    for i, e in enumerate(links):
        f = links[(i+1) % 5]
        j, k = edges[e], edges[f]
        pos = moments([ZERO]*5, {e: j, f: k})[6]
        neg = moments([ZERO]*5, {e: j, f: scale(k, -1)})[6]
        twice = add(pos, neg, -1)
        assert block(twice, e[0], f[1]) == scale(odd(j, k), 2)
        joint.append(twice)
    classes = set()
    for signs in product((1, -1), repeat=5):
        obs = moments(fields, {e: scale(edges[e], v) for e, v in zip(links, signs)})
        assert obs[:6] == origin[:6]
        predicted = origin[6]
        for i, twice in enumerate(joint):
            if signs[i] != signs[(i+1) % 5]:
                predicted = add(predicted, twice, -1)
        assert obs[6] == predicted
        classes.add(obs[6])
    assert len(classes) == 16
    print("Five-cycle: 32 signs, all singleton entries through order 5 agree.")
    print("All sixth derivatives match the sum of adjacent-pair contributions.")
    print("16 different sixth-order tables, exactly the component ambiguity.")


def draw(rng):
    return tuple(rng.randint(-3, 3) for _ in range(3))


def matrix(rng):
    return tuple(draw(rng) for _ in range(3))


def main():
    x, y = triple(I3, I3, [ZERO]*3)
    assert x == scale(I3, -4480) and y == scale(I3, -5760)
    assert odd(I3, I3) == scale(I3, 640)
    print("Isotropic path, sixth derivative from site 1 to site 3.")
    print("++ gives -4480 I, +- gives -5760 I. Odd coefficient 640 I.")
    rng = Random(428)
    regular = 0
    for _ in range(100):
        j, k = matrix(rng), matrix(rng)
        triple(j, k, [draw(rng) for _ in range(3)])
        regular += int(det(j)*det(k) != 0)
    print(f"100 integer coupling pairs with fields, {regular} invertible pairs.")
    print("All endpoint matrix identities passed, including singular cases.")
    five_cycle(rng)
    print("Exact synthetic calculations only.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
