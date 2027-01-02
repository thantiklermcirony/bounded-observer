"""Exact Kraus-product spaces for two channel families. Python 3.9+, standard library.

Represent a+b*sqrt(2) by (a,b) with integer entries. Kronecker entries and
Gaussian elimination need no divisions: all tests are over the complex span,
so scaling a row by any nonzero field element preserves its span. All Kraus
matrices are real, so adjoints are transposes. No rank tolerances are used.
"""
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O so the checks are active.")

ZERO, ONE = (0, 0), (1, 0)


def times(x, y):
    a, b = x
    c, d = y
    return a*c + 2*b*d, a*d + b*c


def add_at(row, key, value):
    a, b = row.get(key, ZERO)
    c, d = value
    val = (a+c, b+d)
    if val == ZERO:
        row.pop(key, None)
    else:
        row[key] = val


def reduce_row(row, pivots):
    """Eliminate occupied leading entries, over Q(sqrt(2))."""
    while row:
        col = min(row)
        if col not in pivots:
            break
        old = pivots[col]
        a, b = row[col]
        row = {k: times(old[col], x) for k, x in row.items()}
        for k, x in old.items():
            add_at(row, k, times((-a, -b), x))
        assert col not in row
        if row:
            # Clear a common integer factor to keep intermediate entries small.
            g = gcd(*(t for x in row.values() for t in x))
            row = {k: (a//g, b//g) for k, (a, b) in row.items()}
    return row


def kraus(d, family, mixer):
    """Sparse matrices indexed by (output,input), with one common denominator."""
    scale, x, y = mixer
    assert x != ZERO and y != ZERO
    assert tuple(a+b for a, b in zip(times(x, x), times(y, y))) == (scale**2, 0)
    z = (-x[0], -x[1])
    if family == 'pinch':
        # W columns shift e_0,...,e_{d-3} up by one, then mix on {0,d-1}.
        w = {(j+1, j): (scale, 0) for j in range(d-2)}
        w.update({(0, d-2): x, (d-1, d-2): y, (0, d-1): y, (d-1, d-1): z})
        # W^* P_0 and W^* (I-P_0).
        A = [{(j, i): a for (i, j), a in w.items() if (i == 0) == flag}
             for flag in (True, False)]
    else:
        # Measure j in the coordinate basis and prepare U e_{(j+1) mod d}.
        assert family == 'prepare'
        u = {(0, 0): x, (1, 0): y, (0, 1): y, (1, 1): z}
        u.update({(j, j): (scale, 0) for j in range(2, d)})
        A = [{(i, j): a for (i, k), a in u.items() if k == (j+1) % d}
             for j in range(d)]
    left, right = {}, {}
    for K in A:
        for (i, j), a in K.items():
            for (k, l), b in K.items():
                if i == k:
                    add_at(right, (j, l), times(a, b))
                if j == l:
                    add_at(left, (i, k), times(a, b))
    assert left == right == {(i, i): (scale**2, 0) for i in range(d)}
    return A


def advance(basis, A):
    """Generate span A_i^* X A_j for all X in the current basis and all i,j."""
    # Each nonzero K[a,u] contributes its Kraus index, input and coefficient.
    rows = {}
    for i, K in enumerate(A):
        for (a, u), c in K.items():
            rows.setdefault(a, []).append((i, u, c))
    pivots = {}
    for X in basis:
        products = {}
        for (a, b), t in X.items():
            for i, u, c in rows[a]:
                for j, v, e in rows[b]:
                    add_at(products.setdefault((i, j), {}), (u, v), times(t, times(c, e)))
        for product in products.values():
            r = reduce_row(product, pivots)
            if r:
                pivots[min(r)] = r
    return pivots


def predicted(d, family, n):
    """An independent basis of the predicted algebra, in input coordinates."""
    if family == 'pinch' and n < d:
        # One scalar on each isolated line, one shared scalar on the complement.
        for j in range(n):
            yield {(j, j): ONE}
        yield {(j, j): ONE for j in range(n, d)}
        return
    if family == 'pinch':
        r = min(n-d+1, d-1)
        block = {d-1} | set(range(r))
    else:
        block = {0} | set(range(d-min(n, d)+1, d))
    for i in range(d):
        for j in range(d):
            if i == j or (i in block and j in block):
                yield {(i, j): ONE}


def verify(d, family, mixer):
    A = kraus(d, family, mixer)
    basis = [{(i, i): ONE for i in range(d)}]
    ranks = []
    for n in range(1, 2*d):
        pivots = advance(basis, A)
        target = list(predicted(d, family, n))
        # Target matrices have disjoint nonempty support, so are independent.
        assert all(target) and sum(map(len, target)) == len(set().union(*target))
        assert len(target) == len(pivots), (family, d, n, "dimension")
        assert all(not reduce_row(x, pivots) for x in target), (family, d, n, "span")
        assert all(not reduce_row(x, pivots) for x in basis), (family, d, n, "nesting")
        # Only the computed Kraus span is fed to the next step.
        basis = list(pivots.values())
        ranks.append(len(basis))
    assert ranks.index(d*d) + 1 == (2*d-2 if family == 'pinch' else d)
    return ranks


if __name__ == '__main__':
    balanced = (2, (0, 1), (0, 1))
    rational = (5, (3, 0), (4, 0))
    print("Exact S_n from Kraus products, n=1 through 2d-1.")
    print("Mixers (1/sqrt(2),1/sqrt(2)) and (3/5,4/5) checked separately.")
    count = 0
    for d in range(2, 11):
        for family in ('pinch', 'prepare'):
            ranks = verify(d, family, balanced)
            assert ranks == verify(d, family, rational)
            print(d, family, *ranks)
            count += 2*len(ranks)
    print(count, "operator spaces passed dimension, full basis inclusion and nesting checks.")
