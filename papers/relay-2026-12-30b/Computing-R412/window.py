"""Exact continuation tests for integer windows. Standard library only."""
from fractions import Fraction
from itertools import product


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for col in range(len(v)):
            if not v[col]:
                continue
            if col not in pivots:
                pivots[col] = [x/v[col] for x in v]
                break
            v = [x-v[col]*y for x,y in zip(v, pivots[col])]
    return len(pivots)


def answer(h, u):
    buf = list(h)
    for a in u:
        buf.pop(0)
        buf.append(a)
    return sum(buf)


def test(q, w):
    histories = list(product(range(q), repeat=w))
    zeros = [(0,)*k for k in range(w+1)]
    suffixes = zeros+[(0,)*(w-1)+(1,)]
    suffixes += [s for k in range(4) for s in product(range(q), repeat=k)]
    table = [[answer(h,s) for s in suffixes] for h in histories]
    assert len({row[0] for row in table}) == w*(q-1)+1
    assert len({tuple(row[:w+1]) for row in table}) == q**w
    for row, h in zip(table, histories):
        assert tuple(row[i]-row[i+1] for i in range(w)) == h
    r = rank(table)
    assert r == w+1
    n = len(histories)
    if n <= 81:
        assert rank([[int(h==p) for p in histories] for h in histories]) == n
    print(f"q {q} w {w}  sums {len(set(row[0] for row in table)):2d}  histories {n:3d}  linear rank {r}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    for q, w in [(2,1),(2,3),(2,6),(3,2),(3,3),(3,4),(4,3),(5,3),(10,2)]:
        test(q, w)
