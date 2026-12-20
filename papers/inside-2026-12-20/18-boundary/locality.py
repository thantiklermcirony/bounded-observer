"""Exact strip-circuit, rank and witness checks. No entropy optimizer is used."""
from collections import Counter
from itertools import zip_longest
import json
from pathlib import Path
import sys

from square import neighbours, rank, signal, square, valuation


def distance(p, q, side):
    """Physical torus graph distance, with p,q given in square coordinates."""
    u, v = p[0]-q[0], p[1]-q[1]
    return sum(min(d % side, (-d) % side) for d in (u+v, u-v))


def broadcast(chain):
    """CNOT edges for an in-place XOR broadcast. No initially blank targets."""
    edges = list(zip(chain, chain[1:]))
    return edges[:0:-1] + edges


def parallel(chains):
    return [[gate for gate in layer if gate is not None]
            for layer in zip_longest(*(broadcast(c) for c in chains))]


def circuit(grid, L):
    if L == 1:
        return []
    inner = range(L-1, -L, -1)
    rim = parallel([[(L, L)] + [(u, L) for u in inner]])
    columns = parallel([[(u, L)] + [(u, v) for v in inner if (u, v) in grid]
                        for u in inner])
    rows = parallel([[(L, v)] + [(u, v) for u in inner if (u, v) in grid]
                     for v in inner])
    assert len(columns) == len(rows) == 4*L-5
    finish = [a+b for a, b in zip_longest(reversed(rim), rows, fillvalue=[])]
    return rim + columns + finish


def image(row, transform):
    """Pull back a parity row through the linear map on strip strings."""
    parity = 0
    while row:
        mask = row & -row
        parity ^= transform[mask.bit_length()-1]
        row ^= mask
    return parity


def apply_rows(rows, v):
    return sum(((row & v).bit_count() % 2) << i for i, row in enumerate(rows))


def panel_check(j, grid, holes, rim, P, Q, side):
    """Verify the private directions and the two exact XOR readouts."""
    m = j-1
    L, q = 1 << (j-1), 1 << (j-2)
    hmask = sum(1 << grid[p] for p in holes)
    f = [sum(1 << i for (u, v), i in grid.items()
             if (valuation(u) == d) != (valuation(v) == d)) for d in range(m)]
    h = [v & hmask for v in f]
    assert all(apply_rows(P, v) == 0 for v in f)
    assert all(apply_rows(Q, v) == 0 for v in h)
    assert rank(apply_rows(P, v) for v in h) == m
    assert rank(apply_rows(Q, v) for v in f) == m
    assert rank(f+h) == 2*m
    heights = [0] + [1 << i for i in range(m-1)]
    panels = [[(u, v) for v in heights] for u in (-q, q)]
    assert all(set(panel) <= holes for panel in panels)
    # The very smallest allowed torus and the next even torus both exercise wrap.
    for torus in (side, side+1):
        for panel in panels:
            for p in panel:
                assert min(distance(p, w, torus) for w in rim) == L
        assert {distance(x, y, torus) for x in panels[0] for y in panels[1]} == {2*L}
    # r = d R. Checking the largest integer below the cutoff covers smaller radii.
    r = q-1
    cones = [{w for w in grid if any(distance(p, w, side) <= r for p in panel)}
             for panel in panels]
    assert cones[0].isdisjoint(cones[1])
    assert 2*r < L
    for panel in panels:
        rows = []
        for p in panel:
            row = sum(((v >> grid[p]) & 1) << i for i, v in enumerate(f))
            assert row == sum(((v >> grid[p]) & 1) << i for i, v in enumerate(h))
            rows.append(row)
        assert rows == [q] + [q ^ (1 << i) for i in range(m-1)]
        assert rank(rows) == m
        # A fixed coset representative contributes a known offset, removed here.
        for a in range(1 << m):
            observed = Counter()
            for b in range(1 << m):
                y = apply_rows(rows, a ^ b)
                c = (y & 1) * q | ((y >> 1) ^ ((y & 1)*(q-1)))
                assert c == a ^ b
                observed[y] += 1
            assert len(observed) == 1 << m
    return dict(panel_rank=m, panel_distance=2*L, min_rim_distance=L,
                largest_integer_radius=r, cone_site_counts=list(map(len, cones)),
                two_panel_decodings=2*(1 << (2*m)))


def check(j):
    n, L = 1 << j, 1 << (j-1)
    side = 2*(n+1)+1
    _, inside = signal(n-1, side)
    strip = sorted({w for p in inside for w in neighbours(p, side)} - inside)
    grid = {square(p): i for i, p in enumerate(strip)}
    rim = {p for p in grid if max(map(abs, p)) == L}
    holes = set(grid)-rim
    assert len(rim) == 4*n
    assert holes == {(u, v) for u in range(1-L, L) for v in range(1-L, L)
                     if valuation(u) != valuation(v)}
    # Build the parity rows directly from physical adjacency.
    A, B = {}, {}
    grid_physical = set(strip)
    for i, p in enumerate(strip):
        for w in neighbours(p, side):
            assert w not in grid_physical
            rows = A if w in inside else B
            rows[w] = rows.get(w, 0) ^ (1 << i)
    P, Q = list(A.values()), list(B.values())
    assert rank(P+Q) == len(grid)
    k = rank(P) + rank(Q) - len(grid)
    assert k == 4*(n-1)-(j-1)
    stages = circuit(grid, L)
    assert len(stages) == (6*n-11 if j >= 2 else 0)
    counts = Counter()
    identity = [1 << i for i in range(len(grid))]
    transform = identity.copy()
    for gates in stages:
        used = set()
        for p, w in gates:
            assert p in grid and w in grid and p not in used and w not in used
            used.update((p, w))
            dist = distance(p, w, side)
            assert dist in (2, 4)
            counts[dist] += 1
            transform[grid[w]] ^= transform[grid[p]]
    for (u, v), i in grid.items():
        expected = identity[i]
        if (u, v) in holes:
            for p in ((u, L), (L, v), (L, L)):
                expected ^= identity[grid[p]]
        assert transform[i] == expected
        assert image(transform[i], transform) == identity[i]
    assert rank(transform) == len(grid)
    omask = sum(identity[grid[p]] for p in rim)
    corrected_P = [image(row, transform) for row in P]
    assert all(image(row, transform) == row == (row & omask) for row in Q)
    before = rank(row & omask for row in P)
    after = rank(row & omask for row in corrected_P)
    assert before == 4*(n-1) and after == k
    assert rank(corrected_P+Q) == len(grid)
    result = dict(j=j, n=n, torus_side=side, strip=len(grid), depth=len(stages),
                  range_2_gates=counts[2], range_4_gates=counts[4], site_bits=before,
                  corrected_bits=after, saved_bits=before-after)
    if j >= 2:
        result.update(panel_check(j, grid, holes, rim, P, Q, side))
    return result


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use python -B locality.py [--record] with assertions enabled.")
    data = [check(j) for j in range(1, 8)]
    path = Path(__file__).with_suffix(".json")
    if sys.argv[1:]:
        path.write_bytes((json.dumps(data, indent=2) + "\n").encode())
    else:
        assert json.loads(path.read_bytes()) == data
    print("locality: verified 7 circuit sizes, 6 panel pairs and",
          sum(row.get("two_panel_decodings", 0) for row in data), "XOR decodings")
