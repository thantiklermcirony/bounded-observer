"""Finite orbit and measurement checks for Sectors.md. Standard library only."""
from collections import deque
from itertools import combinations, product
from math import cos, sin, sqrt, isclose
from cmath import exp
from random import Random


def parts(n, edges):
    """Partition a vertex set without using any charge information."""
    labels = list(range(n))
    for i, j in edges:
        old, new = labels[j], labels[i]
        labels = [new if k == old else k for k in labels]
    keys = sorted(set(labels))
    return [keys.index(k) for k in labels], len(keys)


def charge(active, labels, state):
    places, signs = state
    out = 0
    for z in places:
        out ^= 1 << labels[z]
    for i, (a, b) in enumerate(active):
        if signs & (1 << i):
            out ^= (1 << labels[a]) ^ (1 << labels[b])
    return out


def moves(active, blank, state):
    """Direct motion on the uncontracted graph. Parallel edges are distinct."""
    places, signs = state
    for i, z in enumerate(places):
        for edge, (a, b) in enumerate(active + blank):
            if z == a or z == b:
                y = b if z == a else a
                bit = (1 << edge) if edge < len(active) else 0
                yield (places[:i] + (y,) + places[i+1:], signs ^ bit)


def space(n, active, carriers):
    return list(product(product(range(n), repeat=carriers), range(1 << len(active))))


def verify(n, active, blank, r):
    """Compute all connected components from actual moves, then test labels."""
    assert parts(n, active+blank)[1] == 1
    labels, c = parts(n, blank)
    m = len(active)
    expected_size = n**r * (1 << (m-c+1))
    seen = set()
    orbits = {}
    transitions = 0
    states = space(n, active, r)
    for first in states:
        if first in seen:
            continue
        queue = deque([first])
        seen.add(first)
        key = charge(active, labels, first)
        assert key not in orbits
        count = 0
        while queue:
            u = queue.popleft()
            count += 1
            assert charge(active, labels, u) == key
            for v in moves(active, blank, u):
                transitions += 1
                if v not in seen:
                    seen.add(v)
                    queue.append(v)
        assert count == expected_size
        orbits[key] = count
    assert len(states) == len(seen)
    assert set(orbits) == {k for k in range(1 << c) if k.bit_count() % 2 == r % 2}
    return (1, len(states), transitions, len(orbits))


def atlas():
    results = [0]*4
    for n in (1, 2, 3, 4):
        pairs = list(combinations(range(n), 2))
        # Absent, blank or active independently for every possible edge.
        for assignment in product(range(3), repeat=len(pairs)):
            leaves = [[e for e, t in zip(pairs, assignment) if t == j] for j in (1, 2)]
            blank, active = leaves
            if parts(n, active+blank)[1] != 1:
                continue
            for r in (1, 2):
                results = list(map(sum, zip(results, verify(n, active, blank, r))))
    print("connected simple graphs n=1..4, 1 or 2 labeled carriers")
    print("instances, basis states, directed moves, orbits:", *results)
    results = [0]*4
    for n, active, blank in [
        (1, [(0, 0)], []),
        (2, [(0, 1), (0, 1)], [(0, 0)]),
        (3, [(0, 1), (0, 2), (1, 2)], [(0, 1)]),
        (4, [(0, 2), (1, 3), (2, 2), (0, 0)], [(0, 1), (2, 3)]),
        (5, [(1, 2), (2, 4), (2, 3)], [(1, 4), (3, 0), (0, 1), (1, 3)]),
    ]:
        for r in (1, 2, 3, 4):
            results = list(map(sum, zip(results, verify(n, active, blank, r))))
    print("loops, parallel edges and contractions, 1 to 4 labeled carriers")
    print("instances, basis states, directed moves, orbits:", *results)
    # Empty carrier register on a cycle. Two sign configurations with the
    # same charge cannot be connected if there is no one to move.
    active = [(0, 1), (1, 2), (2, 0)]
    u, v = ((), 0), ((), 7)
    assert charge(active, range(3), u) == charge(active, range(3), v)
    assert not list(moves(active, [], u)) and u != v
    print("empty-carrier counterexample passed")


def ring():
    n, d = 2597, 1280
    pair = [d, d+1, d+3] + list(range(d+5, d+37))
    one = [d, d+3] + list(range(d+5, d+37, 2))
    for bonds in (one, pair):
        a = [(j, (j+1)%n) for j in bonds]
        blank = [(j, (j+1)%n) for j in range(n) if j not in bonds]
        label, c = parts(n, blank)
        assert c == len(a)
        for source in (0, 1):
            k = 2 if bonds == pair else 1
            old = 2 if k == 2 else ((1 << c)-4)
            old |= source << k
            other = old ^ ((1 << k)-1)
            for site in (0, 512, 768, 1024, d):
                x = charge(a, label, ((site,), old))
                y = charge(a, label, ((site,), other))
                assert x ^ y == (1 << label[d]) ^ (1 << label[d+k])
                assert (x ^ y).bit_count() == 2
        print("R475 active", c, "sectors", 1 << (c-1),
              "dimension before spin and routes", 2*n, "changed charges 2")


def adaptive():
    # A four-site ring. Two detector signs, a blank, a fixed source sign.
    # Each node of the transcript tree selects a different coherent circuit.
    a, b = [(0, 1), (1, 2), (3, 0)], [(2, 3)]
    states = space(4, a, 1)
    index = {u: i for i, u in enumerate(states)}
    neighbors = [(i, index[v]) for i,u in enumerate(states) for v in moves(a,b,u)
                 if i < index[v]]
    seeds = [index[((0,), j)] for j in (1, 2)]
    rng = Random(476)

    def tree(columns, depth):
        if not depth:
            # Unnormalized columns give transcript probabilities directly.
            norms = [sum(abs(t)**2 for t in x) for x in columns]
            assert abs(norms[0]-norms[1]) < 1.e-12
            assert abs(norms[0]-(norms[2]+norms[3])/2) < 1.e-12
            return [norms[0]]
        for i in range(len(states)):
            z = exp(6j*rng.random())
            for w in columns:
                w[i] *= z
        for _ in range(3):
            rng.shuffle(neighbors)
            for i,j in neighbors:
                theta = 3*rng.random()
                t, u = cos(theta), sin(theta)*exp(6j*rng.random())
                for w in columns:
                    w[i],w[j] = t*w[i]+u*w[j], -u.conjugate()*w[i]+t*w[j]
        bias = [rng.random() for _ in states]
        probs = []
        for answer in (0, 1):
            kraus = [sqrt(p if answer else 1-p) for p in bias]
            probs.extend(tree([[z*k for z,k in zip(w,kraus)] for w in columns], depth-1))
        return probs

    cols = [[0j]*len(states) for _ in range(4)]
    x,y = seeds
    cols[0][x] = cols[1][x] = 1/sqrt(2)
    cols[0][y] = 1j/sqrt(2)
    cols[1][y] = -1j/sqrt(2)
    cols[2][x] = cols[3][y] = 1
    probs = tree(cols, 7)
    assert isclose(sum(probs), 1., abs_tol=1.e-12) and max(probs)>min(probs)*1.5
    print("adaptive circuit:", len(probs), "nonuniform leaves agree for both phases and the mixture")


def closed_cycle():
    # Remove the fixed third sign. One full lap now switches the two words.
    a,b = [(0,1),(1,2)],[(2,3),(3,0)]
    path = [((0,),1),((1,),0),((2,),2),((3,),2),((0,),2)]
    for u,v in zip(path,path[1:]):
        assert v in set(moves(a,b,u))
    for sign in (1,-1):
        w = [1/sqrt(2),0,0,0,sign/sqrt(2)]
        for j in (4,3,2):
            w[j-1],w[j] = w[j],w[j-1]
        w[0],w[1] = (w[0]+w[1])/sqrt(2),(w[0]-w[1])/sqrt(2)
        assert abs(w[int(sign<0)]-1)<1.e-12
        assert abs(w[int(sign>0)])<1.e-12
    print("two active links on a cycle: routed two-level comparison distinguishes both phases")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    atlas()
    ring()
    adaptive()
    closed_cycle()
