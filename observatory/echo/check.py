"""Run from this checkout with Python 3.10+ and assertions enabled.

The reference computations use Floyd-Warshall distances and incident degrees.
All reported comparisons use integers or rational arithmetic.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import sys

sys.dont_write_bytecode = True
from walk import Walk, EDGES
from collective import derivative, direct, flood, overlap


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def distances(n, edges):
    d = [[n if i != j else 0 for j in range(n)] for i in range(n)]
    for a, b in edges:
        d[a][b] = d[b][a] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    return d


def boundary(edges, live, inside):
    # Sum the degrees of the vertices inside and remove internal edges twice.
    degree = Counter()
    internal = 0
    for index in live:
        i, j = edges[index]
        degree.update((i, j))
        internal += int(i in inside and j in inside)
    return sum(degree[i] for i in inside)-2*internal


def example():
    walk = Walk(14, EDGES, 5)
    assert len(EDGES) == 24
    for door in range(5):
        a, b = (list(walk.returns(root, 69, door)) for root in (12, 13))
        assert a == b
    print("Unmarked returns: 25 entries agree through tick 69.")
    d = distances(14, EDGES)
    for root, station, m in ((12, "A", 6), (13, "B", 4)):
        flags = flood(14, EDGES, root, 2)
        inside = {i for i in range(14) if d[root][i] <= 2}
        assert sum(flags) == len(inside) == 9
        assert boundary(EDGES, range(24), inside) == m
        onset = dict(walk.scan(root))
        assert Counter(onset.values())[6] == m
        for tag, first in onset.items():
            i, j = tag
            assert first == d[root][i]+d[root][j]+1
            classical = next((t for t, r in enumerate(walk.classical(root, tag, 12), 1)
                              if r > 0), None)
            assert first == classical
            signal = list(walk.differences(root, tag, 6))
            # A per-reading component error <16/15625 moves the difference
            # by <32/15625. Check both sides of the detection threshold.
            assert all(not v for t, v in enumerate(signal) if t < first)
            if first <= 6:
                assert signal[first] >= F(64,15625)
        x, p = F(3,4), F(2,3)
        all_live = overlap(flags, EDGES, range(24), x)
        assert all_live == x**m
        crossing = [j for j, (a,b) in enumerate(EDGES) if flags[a] != flags[b]]
        # Noncrossing links contribute one and have already been summed out.
        random_echo = sum(p**len(s)*(1-p)**(m-len(s))*overlap(flags, EDGES, s, x)
                          for s in subsets(crossing))
        assert random_echo == (1-p+p*x)**m
        print(station, "places", len(inside), "tick-six onsets", m,
              "all live", all_live, "random", random_echo,
              "P(+)", (1+random_echo)/2, "mean active", m*p)
    # The same reading at x=3/4 can come from two different count laws.
    assert F(3,7)+F(4,7)*x*x == x
    assert derivative([F(3,7)+F(4,7)*F(j,2)**2 for j in range(3)]) == F(8,7)
    assert derivative([F(j,2) for j in range(3)]) == 1


def small_controls():
    total = 0
    for edges in subsets(tuple(combinations(range(3), 2))):
        for flags in product((0,1), repeat=3):
            for live in subsets(range(len(edges))):
                assert overlap(flags, edges, live, F(9,25)) == direct(flags, edges, live)
                total += 1
    assert total == 216
    count = 0
    for n in (2, 3, 4):
        for edges in subsets(tuple(combinations(range(n), 2))):
            d = distances(n, edges)
            if n in d[0]:
                continue
            walk = Walk(n, edges, 3)
            for o in range(n):
                for (u,v), t in walk.scan(o):
                    assert t == d[o][u]+d[o][v]+1
                count += 1
    assert count == 166
    triangle = Walk(3, ((0,1), (0,2), (1,2)), 2)
    assert dict(triangle.scan(0))[0,1] == 3
    print(total, "full basis overlaps and", count, "rooted controls passed.")
    print("Two-door triangle: incident link first appears at tick 3.")


def irregular(n, seed):
    # Retain a leaf. Among the first n-1 vertices add extra links to a path.
    rng = Random(seed+n)
    labels = list(range(n))
    rng.shuffle(labels)
    edges = list(zip(labels, labels[1:]))
    for i, j in combinations(range(n-1), 2):
        if j > i+1 and rng.randrange(4) == 0:
            edges.append((labels[i], labels[j]))
    return sorted(tuple(sorted(pair)) for pair in edges)


def cross_checks():
    checks = Counter()
    sizes = Counter()
    for n, seed in product(range(5, 11), (11003, 27239, 59107)):
        links = irregular(n, seed)
        d = distances(n, links)
        degrees = Counter(i for e in links for i in e)
        walk = Walk(n, links, max(3, max(degrees.values())))
        M = len(links)
        settings = [F(j,M) for j in range(M+1)] + [F(9,25)]
        cases = [(F(1,6), ()), (F(1,3), range(M)),
                 (F(1,4), range(0,M,2)), (F(1,4), range(1,M,2))]
        for o in range(n):
            timings = dict(walk.scan(o))
            for i,j in links:
                assert timings[i,j] == 1+d[o][i]+d[o][j], (n,seed,o,i,j)
                checks["onsets"] += 1
            for h in range(4):
                key = n, seed, o, h
                inside = {i for i in range(n) if d[o][i] <= h}
                size = boundary(links, range(M), inside)
                sizes[size] += 1
                assert sum(t == 2*h+2 for t in timings.values()) == size, key
                checks["cuts"] += 1
                flags = flood(n, links, o, h)
                assert flags == tuple(int(i in inside) for i in range(n)), key
                checks["balls"] += 1
                values = [F(0)]*len(settings)
                mean = F(0)
                for weight, live in cases:
                    k = boundary(links, live, inside)
                    mean += weight*k
                    for j,x in enumerate(settings):
                        q = overlap(flags, links, live, x)
                        assert q == x**k, (key, live, x)
                        values[j] += weight*q
                        checks["overlaps"] += 1
                assert derivative(values[:-1]) == mean, key
                checks["means"] += 1
    assert sizes[0] == 117 and max(sizes) == 10
    assert checks == dict(onsets=1393, cuts=540, balls=540, overlaps=26608, means=540)
    print("Irregular networks:", dict(checks), "total", sum(checks.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run these checks.")
    example()
    small_controls()
    cross_checks()
    print("All computational checks passed.")
