"""R428. Exact Pauli Lie lengths. Python 3.11 standard library only.

All simple labelled graphs through six vertices, including disconnected ones.
A word length counts primitive leaves of a nonzero binary commutator tree.
Global scalar factors are immaterial. Identity is never a target.
"""
from collections import deque
from itertools import combinations, product
from math import comb

INF = 10**6


def tree_tables(n, edges):
    """Record every labelled tree in every host graph without using Lie moves."""
    # A bit of the large integer labels a vertex set. The array index labels
    # the host edges. First mark trees on their own exact edge sets.
    singleton = sum(1 << (1 << i) for i in range(n))
    masks = [singleton] * (1 << len(edges))
    counts = [0, n] + [0] * (n-1)
    for size in range(2, n+1):
        for indices in combinations(range(len(edges)), size-1):
            components = [1 << i for i in range(n)]
            host = sites = 0
            for idx in indices:
                i, j = edges[idx]
                if components[i] == components[j]:
                    break
                joined = components[i] | components[j]
                for v in range(n):
                    if joined >> v & 1:
                        components[v] = joined
                host |= 1 << idx
                sites |= joined
            else:
                # A forest of size-1 edges using size vertices is a tree.
                if sites.bit_count() == size:
                    masks[host] |= 1 << sites
                    counts[size] += 1
    for k in range(2, n+1):
        assert counts[k] == comb(n, k) * k**(k-2)

    # Subset union. Every larger graph inherits all trees of its subgraphs.
    for k in range(len(edges)):
        bit = 1 << k
        for graph in range(len(masks)):
            if graph & bit:
                masks[graph] |= masks[graph ^ bit]

    # For each target group possible containing vertex sets by extra size.
    buckets = [[]]
    for target in range(1, 1 << n):
        row = [0] * (n - target.bit_count() + 1)
        for sites in range(1, 1 << n):
            if target & sites == target:
                row[(target ^ sites).bit_count()] |= 1 << sites
        buckets.append(row)
    return masks, buckets


def support_bfs(n, edges):
    """Right-nested support moves with singleton and edge sources at cost 1."""
    adj = [0] * n
    seeds = [1 << i for i in range(n)]
    for i, j in edges:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
        seeds.append((1 << i) | (1 << j))
    neighbors = [0] * (1 << n)
    for s in range(1, 1 << n):
        v = s & -s
        neighbors[s] = neighbors[s ^ v] | adj[v.bit_length()-1]
    dist = [INF] * (1 << n)
    for s in seeds:
        dist[s] = 1
    queue = deque(seeds)
    while queue:
        s = queue.popleft()
        # Toggle vertex v adjacent to an occupied u. Pick unlike axes at u
        # and a matching axis at v if present. Exactly one local clash.
        choices = neighbors[s]
        while choices:
            v = choices & -choices
            choices ^= v
            t = s ^ v
            if dist[t] == INF:
                dist[t] = dist[s] + 1
                queue.append(t)
    return dist


def support(p, n):
    return (p | (p >> n)) & ((1 << n)-1)


def dual(p, n):
    # Exchange X and Z bit fields to compute the symplectic pairing.
    return (p >> n) | ((p & ((1 << n)-1)) << n)


def pauli_bfs(n, edges):
    """Use full (X bits, Z bits), no support transition oracle."""
    primitive = {1 << i for i in range(n)}
    primitive.update((1 << i) | (1 << j) for i, j in edges)
    keys = [p for p in range(1, 1 << (2*n)) if support(p, n) in primitive]
    steps = [(p, dual(p, n)) for p in keys]
    assert len(keys) == 3*n + 9*len(edges)
    dist = [INF] * (1 << (2*n))
    for p in keys:
        dist[p] = 1
    queue = deque(keys)
    while queue:
        p = queue.popleft()
        for q, swapped in steps:
            if (p & swapped).bit_count() & 1:
                r = p ^ q
                if dist[r] == INF:
                    dist[r] = dist[p] + 1
                    queue.append(r)

    # No binary tree with any bracketing can improve these lengths.
    # Apply this inequality recursively to both branches of its root.
    for p in range(1, len(dist)):
        if dist[p] == INF:
            continue
        swapped = dual(p, n)
        for q in range(1, p):
            if dist[q] != INF and (q & swapped).bit_count() & 1:
                assert dist[p ^ q] <= dist[p] + dist[q]
    return dist


def distances(n, edges):
    """Independent shortest-path check for all target pairs."""
    short = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for i, j in edges:
        short[i][j] = short[j][i] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                short[i][j] = min(short[i][j], short[i][k] + short[k][j])
    return short


def exhaustive(n):
    edges = list(combinations(range(n), 2))
    trees, extras = tree_tables(n, edges)
    all_vertices = (1 << n)-1
    connected = reached = absent = strings = 0
    for graph, hulls in enumerate(trees):
        selected = [edge for i, edge in enumerate(edges) if graph >> i & 1]
        connected += (hulls >> all_vertices) & 1
        length = support_bfs(n, selected)
        for target in range(1, 1 << n):
            size = target.bit_count()
            expected = INF
            for extra, candidates in enumerate(extras[target]):
                if hulls & candidates:
                    expected = 1 if size == 1 else size-1 + 2*extra
                    break
            assert length[target] == expected, (n, selected, target, expected)
            if expected == INF:
                absent += 1
            else:
                reached += 1

        short = distances(n, selected)
        for i, j in edges:
            d = short[i][j]
            assert length[(1 << i) | (1 << j)] == (INF if d == INF else 2*d-1)
        if n <= 4:
            actual = pauli_bfs(n, selected)
            for p in range(1, len(actual)):
                assert actual[p] == length[support(p, n)]
            strings += len(actual)-1
    assert connected == (0, 1, 1, 4, 38, 728, 26704)[n]
    assert reached + absent == len(trees)*all_vertices
    print("%d %7d %9d %12d %12d %11s" %
          (n, len(trees), connected, reached, absent, strings or "-"))
    return len(trees), connected, reached + absent, strings


def example():
    # Site 1 is the least significant bit. R427 Choice, coordinate map U.
    def change(bits):
        b1, b2, b3, b4 = bits
        return b2, b1, b3, b4 ^ b2 ^ b3

    def flip(bits, mask):
        return tuple(b ^ ((mask >> i) & 1) for i, b in enumerate(bits))

    for bits in product((0, 1), repeat=4):
        assert change(flip(bits, 4)) == flip(change(bits), 12)

    path = [(0,1), (1,2), (2,3)]
    star = [(0,1), (0,2), (0,3)]
    p, s = pauli_bfs(4, path), pauli_bfs(4, star)
    assert (p[4], s[12]) == (1, 3)
    # [[X1 Z3, Y1 X4], Z1 Y3] gives X3 X4 up to scalar.
    a = 1 | (4 << 4)
    b = 1 | 8 | (1 << 4)
    c = 4 | ((1 | 4) << 4)
    assert s[a] == s[b] == s[c] == 1
    assert (a & dual(b, 4)).bit_count() % 2 == 1
    assert ((a ^ b) & dual(c, 4)).bit_count() % 2 == 1
    assert a ^ b ^ c == 12
    assert s[4] == s[8] == 1 and 4 ^ 8 == 12
    print("R427 target X3 on path has Lie length 1")
    print("Same target X3 X4 on star has Lie length 3, leaf distance 2")
    print("  witness [[X1 Z3, Y1 X4], Z1 Y3] up to nonzero scalar")
    print("  separate Pauli products take 2 slots on star")
    for name, graph, actual in (("path", path, p), ("star", star, s)):
        short = distances(4, graph)
        pairs = list(combinations(range(4), 2))
        print("  %s pair distance/length   " % name + " ".join(
            "%d%d=%d/%d" % (i+1, j+1, short[i][j], actual[(1 << i) | (1 << j)])
            for i, j in pairs))


if __name__ == "__main__":
    print("All labelled simple graphs, including disconnected hosts")
    print("n  graphs connected    reachable  unreachable  Pauli tests")
    rows = [exhaustive(n) for n in range(1, 7)]
    total, connected, supports, strings = map(sum, zip(*rows))
    print("Graph totals %d, connected %d" % (total, connected))
    print("Support comparisons %d, Pauli comparisons %d" % (supports, strings))
    print("Pair lengths equal 2*distance-1 in each component")
    print("All binary bracket shapes checked via root inequalities through n=4")
    example()
