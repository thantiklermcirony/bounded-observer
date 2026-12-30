"""R431. Exact triangle checks with integers and fractions, Python 3.11.

Compute Taylor derivatives by direct Pauli commutators. A word uses 0=I,
1=X, 2=Y and 3=Z. Positions are zero-based in the script.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product


def word(n, *entries):
    p = [0]*n
    for i, a in entries:
        p[i] = a
    return tuple(p)


def pairs(n, x, transverse):
    return {word(n, (i, a), (j, a)): c
            for i, j in combinations(range(3), 2)
            for a, c in enumerate((x, transverse, transverse), 1)}


def triple(n, x, transverse, spectator=False):
    tail = ((3, 3),) if spectator else ()
    h = {word(n, (0, 1), (1, 1), (2, 1), *tail): x}
    for i, j in combinations(range(3), 2):
        for a in (2, 3):
            h[word(n, (i, a), (j, a), (3-i-j, 1), *tail)] = transverse
    return h


def step(h, v):
    """Real coefficients of i[H,V] with exact arithmetic."""
    out = defaultdict(int)
    for p, coeff in h.items():
        for q, val in v.items():
            phase = sum(1 if (b-a) % 3 == 1 else -1
                        for a, b in zip(p, q) if a and b and a != b) % 4
            if phase % 2:
                label = tuple(a ^ b for a, b in zip(p, q))
                out[label] += (-2 if phase == 1 else 2)*coeff*val
    return {k: x for k, x in out.items() if x}


def moments(h, n, degree):
    """Normalized trace = coefficient extraction in the Pauli basis."""
    probes = [word(n, (i, a)) for i in range(3) for a in (1, 2, 3)]
    records = [{p: 1} for p in probes]
    tables = []
    for _ in range(degree):
        records = [step(h, v) for v in records]
        tables.append(tuple(tuple(v.get(p, 0) for p in probes) for v in records))
    return tables


def signed_x(h, n):
    """First derivative with Y input and ZX output, divided by -2."""
    ans = []
    for i, j in combinations(range(3), 2):
        out = step(h, {word(n, (i, 2)): 1})
        ans.append(F(-out.get(word(n, (i, 3), (j, 1)), 0), 2))
    return tuple(ans)


def triangle():
    target = pairs(3, 29, -25)
    visible = pairs(3, 20, -24) | triple(3, 28, -7)
    hidden = pairs(4, 20, -24) | triple(4, 28, -7, spectator=True)
    a = moments(target, 3, 4)
    b = moments(visible, 3, 4)
    c = moments(hidden, 4, 4)
    assert a[:2] == b[:2] == c[:2]
    assert a[:3] == c[:3] and a[2] != b[2]
    assert (a[2][1][2], b[2][1][2], c[2][1][2]) == (0, 783328, 0)
    assert (a[3][0][0], b[3][0][0], c[3][0][0]) == (
        225000000, 290028096, 290028096)
    assert signed_x(target, 3) == (29,)*3
    assert signed_x(visible, 3) == signed_x(hidden, 4) == (20,)*3

    # Common rotation. Only signed diagonal entries and the squares of
    # off-diagonal entries are needed, keeping the comparison rational.
    w2 = (F(2, 20), F(15, 20), F(3, 20))
    assert sum(w2) == 1
    for size, base in [(54, 25), (44, 24)]:
        diag = [size*z - base for z in w2]
        off2 = [size**2*x*y for x, y in combinations(w2, 2)]
        assert diag[0] == F(-98, 5)
        assert diag[0]**2 > max([z*z for z in diag[1:]] + off2)
    print("Triangle: all 81 singleton entries at each of orders 1 and 2 agree.")
    print("Unique largest lab coefficient on each edge:", diag[0], "in both laws.")
    print("Aligned XX coefficients on all three edges: 29 versus 20.")
    print("Third derivative Y1 to Z1, target / rival / signed triple:",
          a[2][1][2], b[2][1][2], c[2][1][2])
    print("Fourth derivative X1 to X1, same order of models:",
          a[3][0][0], b[3][0][0], c[3][0][0])
    print("One spectator bit makes all singleton entries agree through order 3.")


def second_example():
    # Independent fair signs multiplied by sqrt(6) and sqrt(35).
    # The second-order commutator expansion separates into orthogonal slices.
    h = pairs(3, 2, F(4, 5)) | triple(3, 6, 1)
    h1 = pairs(3, -1, F(-2, 5))
    h2 = pairs(3, 1, F(1, 5))
    data = [moments(x, 3, 2) for x in (h, h1, h2)]
    target = moments(pairs(3, 8, 2), 3, 2)
    assert data[0][0] == target[0]
    for i, j in product(range(9), repeat=2):
        assert sum(w*t[1][i][j] for w, t in zip((1, 6, 35), data)) == target[1][i][j]
    assert F(8-5*2, 11) == (2-5*F(4, 5))/11 == F(-2, 11)
    assert signed_x(h, 3) == (2,)*3
    print("Second example: all orders 1 and 2 agree, tested entry -2/11.")
    print("Aligned XX coefficients on all three edges: 8 versus 2.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    triangle()
    second_example()
    print("Exact finite computations only. No experimental observations.")
