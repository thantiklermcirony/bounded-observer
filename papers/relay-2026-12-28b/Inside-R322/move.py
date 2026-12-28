"""Boundary moves on four-dimensional polycubes. Run with python -B move.py."""
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

from collections import Counter
from itertools import product
from math import isqrt
import numpy as np


def pieces(cell):
    x, directions = cell
    for i, a in enumerate(directions):
        lower = directions[:i]+directions[i+1:]
        y = list(x)
        y[a] += 1
        yield (x, lower), -(-1)**i
        yield (tuple(y), lower), (-1)**i


def boundary(origins):
    mult = Counter(c for x in origins for c, _ in pieces((x, (0, 1, 2, 3))))
    cells = [None]*4
    cells[3] = sorted(c for c, m in mult.items() if m == 1)
    for i in (2, 1, 0):
        cells[i] = sorted({c for h in cells[i+1] for c, _ in pieces(h)})
    return cells


def incidence(high, low):
    ix = {c: j for j, c in enumerate(low)}
    b = np.zeros((len(high), len(low)), dtype=np.int64)
    for i, h in enumerate(high):
        for c, s in pieces(h):
            b[i, ix[c]] = s
    return b


def box(lengths):
    return set(product(*(range(x) for x in lengths)))


def certificate(a, nullity):
    """Eigenpairs only suggest witnesses. All enclosure tests are integer."""
    eig, vec = np.linalg.eigh(a)
    n = len(eig)
    u = 2**23
    scale = u*u
    assert n <= 300 and int(np.abs(a).sum(axis=1).max()) <= 20
    r = np.rint(scale*vec).astype(np.int64)
    y = np.rint(scale*eig).astype(np.int64)
    assert int(abs(r).max()) <= scale and int(abs(y).max()) <= 20*scale
    assert (np.diff(y) >= 0).all()
    # Every fixed-width matrix product is bounded by 300*2^46.
    # Form the larger quantities with Python integers.
    hi, lo = np.divmod(r, u)
    gram = (hi.T @ hi).astype(object)*scale
    mix = (hi.T @ lo).astype(object)
    gram += (mix+mix.T)*u+(lo.T @ lo).astype(object)
    gram -= np.eye(n, dtype=object)*(scale**2)
    residual = (a @ r).astype(object)*scale-r.astype(object)*y.astype(object)
    gram_err = n*int(abs(gram).max())
    assert gram_err < scale**2
    err = n*int(abs(residual).max())+40*gram_err
    a0 = [int(z)*scale for z in y[nullity:]]
    assert min(a0) > err and max(a0) < 20*scale**2
    low = [isqrt(z-err) for z in a0]
    high = [isqrt(z+err)+1 for z in a0]
    # Exact endpoints rounded outwards to multiples of 1e-7.
    def bounds(x, y, den):
        l, h = 10**7*x//den, (10**7*y+den-1)//den
        assert h-l <= 3
        return l, h
    return (bounds(low[-1], high[-1], scale),
            bounds(sum(low), sum(high), 2*scale))


def fmt(pair):
    return "["+", ".join(f"{z//10**7}.{z%10**7:07d}" for z in pair)+"]"


def report(label, body):
    cells = boundary(body)
    v, e, f, c = map(len, cells)
    grad, curl, div = [incidence(h, l) for h, l in zip(cells[1:], cells)]
    assert not (curl @ grad).any() and not (div @ curl).any()
    assert (np.abs(div).sum(axis=0) == 2).all()
    assert f == 3*c and e == v+2*c
    a = curl.T @ curl
    q = a.diagonal()
    assert int(sum(4-q)) == 4*(v-c)
    assert int((a*a).sum()) == int(q @ q)+12*f
    # Vertex and dual connectivity give exact ranks for grad and div.
    def connected(pairs, size):
        adj = [set() for _ in range(size)]
        for row in pairs:
            i, j = np.flatnonzero(row)
            adj[i].add(j)
            adj[j].add(i)
        todo, seen = [0], {0}
        while todo:
            more = adj[todo.pop()]-seen
            seen.update(more)
            todo.extend(more)
        return len(seen) == size
    assert connected(grad, v) and connected(div.T, c)
    assert 2*c+1 == e-v+1
    pitch, energy = certificate(a, v-1)
    m = a
    moments = []
    for j in range(1, 9):
        moments.append(int(np.trace(m)))
        if j != 8:
            assert e*int(4*max(q))**(j+1) < 2**63
            m = m @ a
    print(label, (v, e, f, c), "surplus", v-c, "q", sorted(Counter(q.tolist()).items()))
    print("  rank", 2*c+1, "trace powers", *moments)
    print("  pitch", fmt(pitch), " E", fmt(energy))
    return cells, moments, Counter(q.tolist()), pitch, energy


def compare(p, q, power):
    assert list(map(len, p[0])) == list(map(len, q[0]))
    assert p[1][:power-1] == q[1][:power-1] and p[1][power-1] != q[1][power-1]
    for i in (3, 4):
        assert p[i][1] < q[i][0] or q[i][1] < p[i][0]


def main():
    b = box((2, 2, 2, 2))
    tip = (1, 1, 1, 1)
    full, cut = report("full", b), report("corner", b-{tip})
    compare(full, cut, 2)
    for dim, count in enumerate((1, 4, 6, 4)):
        assert len(set(full[0][dim])-set(cut[0][dim])) == count
        assert len(set(cut[0][dim])-set(full[0][dim])) == count
    straight = report("straight", {(0, 0, 0, 0), (1, 0, 0, 0), (2, 0, 0, 0)})
    bent = report("bent", {(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0)})
    compare(straight, bent, 2)
    b = box((3, 2, 2, 2))
    tests = []
    for j in range(4):
        tests.append(report(f"two-{j}", b-{(0, 0, 0, 0), (2,)+(1,)*j+(0,)*(3-j)}))
    assert all(t[2] == tests[0][2] for t in tests)
    for x, y, power in ((0, 1, 4), (1, 2, 4), (2, 3, 6)):
        compare(tests[x], tests[y], power)
    print("All checks passed.")


if __name__ == "__main__":
    main()
