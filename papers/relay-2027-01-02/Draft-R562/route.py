"""Exact two-dimensional checks of the graph record criterion. Standard library."""
from collections import defaultdict, deque
from fractions import Fraction
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

# Real orthogonal matrices represented by integer entries times a common
# positive normalizing factor, discarded up to an overall sign between steps.
I = (1, 0, 0, 1)
X = (0, 1, 1, 0)
Z = (1, 0, 0, -1)
H = (1, 1, 1, -1)


def transpose(u):
    a, b, c, d = u
    return a, c, b, d


def raw(u, v):
    a, b, c, d = u
    e, f, g, h = v
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def canon(u):
    scale = gcd(*u)
    if next(x for x in u if x) < 0:
        scale = -scale
    return tuple(x//scale for x in u)


def mul(u, v):
    return canon(raw(u, v))


def commute(family):
    # Exact equality before dropping scalar phases is essential.
    return all(raw(u, v) == raw(v, u) for u, v in product(family, repeat=2))


def defect(family):
    # R561 triple exchange sum, with equal weights on distinct transports.
    total = Fraction(0)
    for u, v, w in product(family, repeat=3):
        left = raw(raw(u, transpose(v)), w)
        right = raw(raw(w, transpose(v)), u)
        num = sum((a-b)**2 for a, b in zip(left, right))
        norm_sq = left[0]**2 + left[1]**2
        total += Fraction(num, 2 * norm_sq * len(family)**3)
    return total


def graph(edges):
    adj = defaultdict(list)
    for a, b, u in edges:
        assert mul(u, transpose(u)) == I
        adj[a].append((b, u))
        adj[b].append((a, transpose(u)))
    return adj


def tree(adj, clock):
    start = (0, 0)
    todo = deque([start])
    dist, transport = {start: 0}, {start: I}
    cycles = {I}
    longest = 0
    while todo:
        x = v, p = todo.popleft()
        for w, u in adj[v]:
            y = (w, p ^ int(clock))
            z = mul(u, transport[x])
            if y not in dist:
                todo.append(y)
                dist[y] = dist[x]+1
                transport[y] = z
            cycles.add(mul(transpose(transport[y]), z))
            longest = max(longest, 1+dist[x]+dist[y])
    return max(dist.values()), (longest+1)//2, cycles


def levels(adj, steps):
    # Enumerate every possible matrix at each endpoint, merging equal rays.
    history = [{0: {I}}]
    for _ in range(steps):
        next_level = defaultdict(set)
        for v, moves in history[-1].items():
            for w, u in adj[v]:
                next_level[w].update(mul(u, z) for z in moves)
        history.append(dict(next_level))
    return history


def test(edges, clock):
    adj = graph(edges)
    radius, stop, cycles = tree(adj, clock)
    if clock:
        assert stop == radius
    history = levels(adj, 2*stop+4)
    first = None
    for h in range(stop+3):
        # Common source alphabet, with the endpoint known.
        reach = defaultdict(set)
        for level in history[h:h+1] if clock else history[:h+1]:
            for v, moves in level.items():
                reach[v].update(moves)
        relative = {mul(transpose(a), b) for moves in reach.values()
                    for a, b in product(moves, repeat=2)}
        returns = set(history[2*h][0])
        if not clock and h:
            returns.update(history[2*h-1].get(0, ()))
        assert I in returns
        assert commute(relative) == commute(returns)
        if not commute(relative) and first is None:
            first = h
        if h >= stop:
            assert commute(relative) == commute(cycles)
        if h == stop:
            assert (defect(returns) == 0) == commute(cycles)
    return radius, stop, first


def stem(d):
    return [(j, j+1, I) for j in range(d)]


def main():
    assert not commute([X, Z]) and mul(X, Z) == mul(Z, X)
    assert mul(H, mul(Z, H)) == X
    diamond = stem(2) + [(0, 3, I), (2, 0, X), (3, 1, mul(X, Z))]
    # Tree edges 0-1-2 and 0-3, with two odd cycles sharing 0-1.
    assert test(diamond, True)[2] is None
    assert test(diamond, False)[2] == 2
    for j, level in enumerate(levels(graph(diamond), 40)):
        for v, mats in level.items():
            depth = [0, 1, 2, 1][v]
            assert all((u[0] == 0) == bool((j+depth) % 2) for u in mats)
    depolarizing = defect({I, X, Z, mul(X, Z)})
    assert depolarizing == Fraction(3, 2)
    print("Diamond. All 41 levels agree with the parity decoder.")
    print("Untimed first failure at h=2. Uniform Pauli defect", depolarizing)
    for d in range(13):
        branches = stem(d)
        for j, u in enumerate((I, X, Z), start=d+1):
            branches.extend([(d, j, I), (j, d+4, u)])
        for clock in (True, False):
            assert test(branches, clock) == (d+2, d+2, d+2)
        star = stem(d)+[(d, d+j, I) for j in (1, 2, 3)]
        star.extend([(d+1, d+2, X), (d+2, d+3, Z)])
        assert test(star, False) == (d+1, d+2, d+2)
    print("13 bipartite examples first fail at radius, with or without the clock.")
    print("13 odd examples first fail without the clock at radius plus one.")
    for n in range(2, 25):
        edges = stem(n-1)+[(0, 1, Z), (n-1, n-1, H)]
        assert test(edges, True) == (2*n-1, 2*n-1, 2*n-1)
    print("23 multigraphs, n=2 through 24. Timed first failure at 2n-1.")


if __name__ == "__main__":
    main()
