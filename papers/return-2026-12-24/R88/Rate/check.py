"""Check the periodic schedules and the entropy construction using Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, fsum, log2, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def predecessors(commands):
    n = len(commands[0])
    assert n and all(len(f) == n and set(f) <= set(range(n)) for f in commands)
    return tuple(tuple(tuple(x for x, y in enumerate(f) if y == j)
                       for f in commands) for j in range(n))


def apply(P, n):
    return tuple(max(sum(n[x] for x in row) for row in by_command)
                 for by_command in P)


def tables(P, h):
    levels = [(1,) * len(P)]
    for _ in range(h):
        levels.append(apply(P, levels[-1]))
    return levels


def schedule(commands, h, public=None):
    """Check one injection on the entire cyclic state space per retained command."""
    P = predecessors(commands)
    if public is None:
        public = [0] * len(P)
    levels = tables(P, h)
    if min(levels[1]) > 0:
        N = levels[:-1]
        G = max(levels[h])
    else:
        N = [tuple(sum(v) for v in zip(*levels[:t + 1])) for t in range(h)]
        G = sum(max(v) for v in levels[1:])
    labels = {}
    count = Counter()
    for t, row in enumerate(N):
        for j, num in enumerate(row):
            assert num > 0
            for ell in range(num):
                labels[t, j, ell] = (public[j], count[public[j]])
                count[public[j]] += 1
    K = max(count.values())
    assert len(set(labels.values())) == len(labels)
    for f in commands:
        # Different phase counters have disjoint successor phases.
        used = set()
        for t, row in enumerate(N):
            u = (t + 1) % h
            g = G if u == 0 else 1
            need = Counter()
            for x, num in enumerate(row):
                j = f[x]
                for _ in range(num):
                    outlet, slot = divmod(need[j], N[u][j])
                    need[j] += 1
                    assert 0 <= outlet < g
                    image = labels[u, j, slot], outlet
                    assert image not in used
                    used.add(image)
        assert len(used) == len(labels)
    return K, G


def maximizing(P, y, weights):
    return max(range(len(P[y])), key=lambda i: sum(weights[x] for x in P[y][i]))


def conditional(counts):
    by = Counter()
    for (_, i, y), c in counts.items():
        by[i, y] += c
    size = sum(counts.values())
    return fsum(c * log2(by[i, y] / c) for (_, i, y), c in counts.items() if c) / size


def backward(commands, h, enumerate_leaves=False):
    """Uniform leaves via level counts. Optional independent path enumeration."""
    P = predecessors(commands)
    levels = tables(P, h)
    m = max(levels[h])
    root = levels[h].index(m)
    active = Counter({root: 1})
    joint = Counter()
    incurred = []
    for r in range(h, 0, -1):
        fresh, law = Counter(), Counter()
        for y, copies in active.items():
            i = maximizing(P, y, levels[r - 1])
            for x in P[y][i]:
                if levels[r - 1][x]:
                    fresh[x] += copies
                    law[x, i, y] += copies * levels[r - 1][x]
        active = fresh
        assert sum(law.values()) == m
        joint.update(law)
        incurred.append(law)
    assert sum(active.values()) == m
    imbalance = Counter()
    for (x, i, y), count in joint.items():
        assert commands[i][x] == y
        imbalance[x] += count
        imbalance[y] -= count
    assert all(imbalance[x] == active[x] - (m if x == root else 0) for x in range(len(P)))
    assert sum(abs(v) for v in imbalance.values()) <= 2 * m
    entropy = conditional(joint)
    assert abs(fsum(conditional(law) for law in incurred) - log2(m)) < 1e-10
    assert entropy + 1e-10 >= log2(m) / h
    assert abs(sum(joint.values()) - h * m) == 0

    if enumerate_leaves:
        def branches(y, r):
            if not r:
                yield ()
                return
            i = maximizing(P, y, levels[r - 1])
            for x in P[y][i]:
                for path in branches(x, r - 1):
                    yield ((x, i, y),) + path

        leaves = tuple(branches(root, h))
        assert len(leaves) == len(set(leaves)) == m
        assert [Counter(p[j] for p in leaves) for j in range(h)] == incurred
        # Exponentiate m times the chain-rule entropy for an exact integer check.
        ratio = Q(1)
        for law in incurred:
            group = Counter()
            for (_, i, y), c in law.items():
                group[i, y] += c
            for (_, i, y), c in law.items():
                ratio *= Q(group[i, y], c) ** c
        assert ratio == m ** m
    return m, entropy, sum(abs(v) for v in imbalance.values()) / (2 * h * m)


def classify(commands):
    """Test the component criterion by short growth witnesses or polynomial ceilings."""
    n = len(commands[0])
    P = predecessors(commands)
    reach = [{x} for x in range(n)]
    for _ in range(n):
        reach = [{f[z] for z in row for f in commands} | row for row in reach]
    fork = {j for j, pred in enumerate(P)
            if any(len(reach[j].intersection(row)) > 1 for row in pred)}
    c = len({tuple(sorted(x for x in row if j in reach[x])) for j, row in enumerate(reach)})
    levels = tables(P, 3 * n + 3)
    for h, v in enumerate(levels):
        if fork:
            assert all(v[j] >= 2 ** (h // n) for j in fork)
        else:
            assert max(v) <= sum(comb(h, j) * n**j for j in range(min(c - 1, h) + 1))
        for t in range(h + 1):
            assert max(v) <= max(levels[t]) * max(levels[h - t])
    return bool(fork)


def exhaustive():
    checked = forks = 0
    for n in (1, 2, 3):
        for commands in product(product(range(n), repeat=n), repeat=2):
            P = predecessors(commands)
            levels = tables(P, 3)

            @lru_cache(None)
            def possible(y, h):
                if not h:
                    return (1,)
                return tuple(sorted({sum(a) for row in P[y]
                                     for a in product(*(possible(x, h - 1) for x in row))}))

            for y in range(n):
                assert max(possible(y, 3)) == levels[3][y]
            backward(commands, 3, True)
            schedule(commands, 3, [j % 2 for j in range(n)])
            forks += classify(commands)
            checked += 1
    print("PASS", checked, "labelled tables with two commands, one to three states")
    print("PASS exhaustive depth-three reverse maxima, leaf counts, exact entropy products and cyclic injections")
    print("PASS growth checks against component criterion:", forks, "with a recurrent merger")


def examples():
    clear = (0, 0)
    identity = (0, 1)
    flip = (1, 0)
    print("period 4, one public reading, K includes the phase counter")
    for name, commands in (("clear alone", (clear,)), ("hold or clear", (identity, clear)),
                           ("flip or clear", (flip, clear)), ("either reset", (clear, (1, 1)))):
        m = [max(x) for x in tables(predecessors(commands), 6)]
        K, G = schedule(commands, 4)
        print(f"{name:16s} m0..6={m} K={K} G={G}")
        for h in range(1, 7):
            backward(commands, h, True)
    assert schedule((flip, clear), 4) == (18, 8)
    assert schedule((identity, clear), 4) == (14, 5)
    phi = (1 + sqrt(5)) / 2
    q = 1 / phi
    p_A = phi**2 / (1 + phi**2)
    assert abs(p_A * q + (1 - p_A) - p_A) < 1e-12
    assert abs(p_A * (-q * log2(q) - (1 - q) * log2(1 - q)) - log2(phi)) < 1e-12
    print(f"flip or clear limiting rate {log2(phi):.9f}")
    for h in (8, 64, 512):
        m, H, mismatch = backward((flip, clear), h)
        print(f"h={h:3d}  log2(m_h)/h={log2(m)/h:.9f}  empirical H={H:.9f}  TV={mismatch:.9f}")
    masks = tuple(tuple(x ^ i for x in range(32)) for i in range(32))
    assert schedule(masks, 1) == (32, 1)
    with_clear = masks + ((0,) * 32,)
    L = (1 + sqrt(125)) / 2
    for v in tables(predecessors(with_clear), 8):
        assert len(set(v[1:])) == 1 and v[0] >= v[1]
    assert apply(predecessors(with_clear), (6,) + (1,) * 31) == (37,) + (6,) * 31
    assert 6 < L < 7
    K, G = schedule(with_clear, 4)
    print(f"five signs with all flips and clear: lambda={L:.9f}, rate={log2(L):.9f}, period 4 K={K} G={G}")
    print("PASS Fibonacci stationary law and five-sign examples")


if __name__ == "__main__":
    exhaustive()
    examples()
