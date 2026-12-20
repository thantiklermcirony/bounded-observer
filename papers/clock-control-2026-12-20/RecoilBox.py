"""Exact finite tests for RecoilBox.md. Run python -B RecoilBox.py."""
from fractions import Fraction as Q
from itertools import product
from math import floor, ceil


def add(*vectors):
    return tuple(sum(row) for row in zip(*vectors))


def scale(factor, vector):
    return tuple(factor * x for x in vector)


def norm(vector):
    return max(abs(x) for x in vector)


def walk_test(edges, capacity, eps):
    # Maximal path weight ending at each of three vertices. A strict
    # improvement on the third step requires a positive cycle.
    directed = edges + [(v, u, -a) for u, v, a in edges]
    f = [0, 0, 0]
    for step in range(3):
        g = f.copy()
        for u, v, a in directed:
            g[v] = max(g[v], f[u]+a-eps)
        if max(g) > capacity:
            return False
        if g == f:
            return True
        f = g
    return False


def paths():
    # Independent search of all bounded integer potentials. With integer
    # inputs flooring any feasible potential preserves both inequalities.
    count = accepted = 0
    for values in product(range(-3, 4), repeat=3):
        edges = [(i, (i+1) % 3, a) for i, a in enumerate(values)]
        for capacity, eps in product(range(4), range(3)):
            valid = any(all(abs(f[v]-f[u]-a) <= eps for u, v, a in edges)
                        for f in product(range(capacity+1), repeat=3))
            assert valid == walk_test(edges, capacity, eps)
            count += 1
            accepted += valid
    print("Signed triangles checked:", count, "feasible:", accepted)


def ladder(n):
    t = Q(n+1, n)
    m = 0
    while t**(m+2) <= 2:
        m += 2
    assert 3*m <= n*n and m+3 <= n*n

    def state(i, j):
        a, b = t**i, t**j
        return ((a+1/a+b+1/b)/2, (a-1/a)/2, (b-1/b)/2)

    def pairs(i, j, h, k):
        return add(state(h+i, k+j), state(h-i, k-j))

    A, B = pairs(m, 1, 0, 0), pairs(0, m+1, 0, 0)
    delta = add(A, scale(-1, B))
    assert delta[0] < 0 and delta[1:] == (0, 0)
    gap = pairs(m, 1, 2*m, 2)[1] - pairs(0, m+1, 2*m, 2)[1]
    M = floor(1/abs(delta[0]))
    assert M >= 1
    levels = [2+j*delta[0] for j in range(M+1)]
    assert 1 <= levels[-1] and levels[-1]+delta[0] < 1
    # Full basis including two unused endpoints. Every occupied lane keeps
    # its particles and every transposed block conserves the exact charges.
    table = {(lane, j): add(pair, (level, 0, 0))
             for lane, pair in enumerate((A, B))
             for j, level in enumerate(levels)}
    U = {s: s for s in table}
    for j in range(M):
        left, right = (0, j), (1, j+1)
        U[left], U[right] = right, left
    assert all(U[U[s]] == s and table[U[s]] == table[s] for s in U)
    D = 1
    step = min(gap, Q(D, M))
    f = [j*step for j in range(M+1)]
    eps = max(0, gap-Q(D, M))
    assert max(f) <= D and min(f) == 0
    assert max(abs(v-u-gap) for u, v in zip(f, f[1:])) == eps
    if n == 16:
        assert Q(49, 100) < eps < Q(1, 2)
    if n == 32:
        assert M == 22 and Q(81, 100) < eps < Q(82, 100)
    # Decimal rendering uses exact nearest integer in units of one million.
    print("N, contacts, |delta E|, transformed gap, least residual:",
          n, M, *(round(x*10**6) for x in (-delta[0], gap, eps)))


def calibration():
    # The initial and final labels form an affine pair of tables with
    # three independent, non-orthonormal reference differences.
    reference = [(1, 1, 0), (1, 0, 1), (1, -1, 0)]

    def changed(v):
        a, b, c = v
        return a+b-c, 2*b-a, c+3*b

    def combine(v):
        return add(*(scale(a, r) for a, r in zip(v, reference)))

    tests = contacts = 0
    for x in product((Q(-7, 5), Q(-2, 3), Q(0), Q(3, 7), Q(17, 11)), repeat=3):
        delta = combine(x)
        cap = sum((1+abs(a))*norm(r) for a, r in zip(x, reference))
        C = 1+sum(ceil(abs(a)) for a in x)
        path = [(0, 0, 0)]
        for j in range(1, 32):
            path.append(add(path[-1], delta))
            for i, a in enumerate(x):
                n = floor(j*a)-floor((j-1)*a)
                for _ in range(abs(n)):
                    path.append(add(path[-1], scale(-1 if n > 0 else 1, reference[i])))
            expected = combine([j*a-floor(j*a) for a in x])
            assert expected == path[-1] and len(path)-1 <= j*C
        assert max(map(norm, path)) <= cap
        transformed = list(map(changed, path))
        D = max(max(row)-min(row) for row in zip(*transformed))
        total = add(*(scale(floor(31*a), changed(r)) for a, r in zip(x, reference)))
        assert changed(path[-1]) == add(scale(31, changed(delta)), scale(-1, total))
        # A biased target produces a known residual. Test both estimates.
        perturb = (Q(1, 13), Q(-1, 27), Q(0))
        measured = add(changed(delta), perturb)
        eps = norm(perturb)
        assert norm(add(scale(31, measured), scale(-1, total))) <= D+31*C*eps
        assert norm(perturb) <= Q(D+sum(norm(changed(r)) for r in reference), 31)+C*eps
        tests += 1
        contacts += len(path)-1
    print("Reference paths:", tests, "individual transfers:", contacts)


def rank(rows):
    basis = {}
    for row in rows:
        row = list(map(Q, row))
        for i in sorted(basis):
            row = list(add(row, scale(-row[i], basis[i])))
        k = next((j for j, x in enumerate(row) if x), None)
        if k is not None:
            basis[k] = scale(1/row[k], row)
    return len(basis)


def two_stores():
    box = list(product((0, 1), repeat=3))
    size = len(box)
    free = [(2, 0, 0), (3, 1, 0), (3, 0, 1), (3, -1, 0), (3, 0, -1), (4, 1, 1)]
    cols = 2*size+len(free)
    rows = []

    def balance(i, j, k, l):
        row = [0]*cols
        row[i] += 1
        row[j] += 1
        row[k] -= 1
        row[l] -= 1
        rows.append(row)

    for e in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        edges = [(box.index(b), box.index(add(b, e))) for b in box if add(b, e) in box]
        for (i, j), (k, l) in product(edges, repeat=2):
            balance(j, size+k, i, size+l)
    assert cols-rank(rows) == 3+2+len(free)
    for i, parent in enumerate((0, 0, 0, 0, 1), 1):
        delta = add(free[i], scale(-1, free[parent]))
        b = next(b for b in box if add(b, delta) in box)
        balance(2*size+i, box.index(b), 2*size+parent, box.index(add(b, delta)))
    # The five tree edges remove all freedom except three slopes and
    # a constant each for the first copy, second copy and free species.
    assert cols-rank(rows) == 6
    assert cols-rank(rows[:-1]) == 7
    print("Two stores:", len(rows), "relations,", cols, "unknowns, nullity 6.")
    print("Removing the last transfer increases the nullity to 7.")


if __name__ == "__main__":
    paths()
    print("Energy, momentum and residual below are in millionths, W = D = 1.")
    for size in (4, 8, 16, 32, 64, 128, 256):
        ladder(size)
    calibration()
    two_stores()
