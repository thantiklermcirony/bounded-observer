"""Finite exact checks for the mixture and its two obstructions. Python 3.11+."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def pivots(matrix):
    """Symmetric elimination over Q. A zero diagonal requires a zero remaining row."""
    a = [[F(x) for x in row] for row in matrix]
    assert a == [list(col) for col in zip(*a)]
    out = []
    for i, row in enumerate(a):
        if row[i] < 0 or (row[i] == 0 and any(row[i:])):
            return None
        if row[i]:
            out.append(row[i])
            for j in range(i+1, len(a)):
                q = a[j][i]/row[i]
                if q:
                    for k in range(i+1, len(a)):
                        a[j][k] -= q*row[k]
    return out


def trace_score(moment, bag):
    """Expand the polynomial product of p_n = x^n + y^n, retaining multiplicity."""
    terms = Counter({(0, 0): 1})
    for n in bag:
        out = Counter()
        for (a, b), count in terms.items():
            out[a+n, b] += count
            out[a, b+n] += count
        terms = out
    return sum(moment[key]*count for key, count in terms.items())


def moments():
    base = {(0, 0): 1, (2, 0): 3, (4, 0): 18, (2, 2): 1, (6, 0): 512, (4, 2): F(1, 2)}
    m = {(p, q): F(base.get((max(p, q), min(p, q)), 0))
         for p in range(7) for q in range(7-p)}

    def gram(indices):
        return [[m[a+c, b+d] for c, d in indices] for a, b in indices]

    for indices, expected in [([(0, 0), (2, 0), (0, 2)], [1, 9, 17]),
                              ([(1, 0), (1, 2), (3, 0)], [3, F(1, 2), F(445, 4)])]:
        ps = pivots(gram(indices))
        assert [prod(ps[:i]) for i in (1, 2, 3)] == expected
        print("Leading minors", ", ".join(map(str, expected)))
    indices = [(i-j, j) for i in range(4) for j in range(i+1)]
    assert len(pivots(gram(indices))) == 10
    values = [trace_score(m, bag) for bag in [(), (4, 2), (6,), (2, 2), (4,)]]
    assert values == [1, 1025, 1024, 38, 36]
    one, p42, p6, p22, p4 = values
    assert one+p42-p6-F(3, 2)*(p22-p4) == -1
    print("Motzkin witness from bags: 1 + 1025 - 1024 - 3/2 (38 - 36) = -1")
    for n in (4, 5, 6):
        for j in range(2*n):
            m[2*n-1-j, j] = F(0)
        indices.extend((n-j, j) for j in range(n+1))
        c = n**(2*n)
        squarings = 0
        while True:
            for j in range(2*n+1):
                m[2*n-j, j] = c*sum(t**j for t in range(n+1))
            p = pivots(gram(indices))
            if p is not None and len(p) == len(indices):
                break
            c *= c
            squarings += 1
        value = trace_score(m, (1,)*(2*n))
        assert value == c*sum((1+j)**(2*n) for j in range(n+1))
        assert value >= (n*(n+1))**(2*n)
        print(f"Degree {2*n}: positive definite size {len(p)}, multiplier squared {squarings} time(s),"
              f" normalised root at least {n*(n+1)//2}")
    return m


def cycle_bag(left, right):
    """The star on the free monoid fixes each exponent."""
    s, a = left
    t, b = right
    step = [t[s.index(i)] for i in range(len(s))]
    unseen = set(s)
    while unseen:
        i, word = max(unseen), 0
        while i in unseen:
            unseen.remove(i)
            j = s.index(i)
            word += a[j]+b[j]
            i = step[i]
        yield word


def tensor_entries(journey):
    # Sparse row/column entries of the permuted tensor product of diagonal powers.
    s, a = journey
    for bits in product(range(2), repeat=len(s)):
        target = tuple(bits[s.index(i)] for i in range(len(s)))
        y = sum(p*b for p, b in zip(a, bits))
        yield (bits, target), (sum(a)-y, y)


def exchange(m):
    for k, top in ((2, 3), (3, 1)):
        labels = list(product(permutations(range(k)), product(range(top+1), repeat=k)))
        entries = [dict(tensor_entries(j)) for j in labels]
        matrix = [[trace_score(m, cycle_bag(i, j)) for j in labels] for i in labels]
        for i, left in enumerate(entries):
            for j, right in enumerate(entries):
                actual = sum(m[left[t][0]+right[t][0], left[t][1]+right[t][1]]
                             for t in left.keys() & right.keys())
                assert actual == matrix[i][j]
        ps = pivots(matrix)
        assert ps is not None
        print(f"Free monoid, {k} travellers: {len(labels)**2} tensor entries match,"
              f" positive semidefinite rank {len(ps)}")


def dimension_one():
    # Generator exponents modulo three with inversion as star.
    a = [[1 if (j-i) % 3 == 0 else -1 for j in range(3)] for i in range(3)]
    reduced = [[a[i][j]-a[2][j]-a[i][2]+a[2][2] for j in range(2)] for i in range(2)]
    assert len(pivots(reduced)) == 2 and sum(map(sum, a)) == -3
    assert a[0][1] < min(1, F(-1, 2))
    print("C3 total 1: positive on differences, all-ones quadratic value -3")


def continuous():
    # Haar moments on the infinite cyclic group are exact Fourier coefficients.
    powers = range(-12, 13)
    r = lambda exponents: int(sum(exponents) == 0)
    kernel = [[r((-j, k)) for j in powers] for k in powers]
    assert len(pivots(kernel)) == len(powers)
    assert F(r((1, 1))+r((1, -1)), 2)-r((1,))**2 == F(1, 2)
    print("Uniform phase: 25 independent powers, diagonal singleton discrepancy 1/2")


def parity(d):
    # One representative per conjugate pair. Signs are encoded as set bits.
    D = 2*(d//2)
    size = 1 << (d-1)
    reps = range(size)
    sets = range(1 << d)
    even = [s for s in sets if s.bit_count() % 2 == 0]
    assert len(even) == size
    sign = lambda e, s: (-1)**((e & s).bit_count())
    # For each subset s, read the real product over distinct generators in s.
    # The trace on g_j is d-1+i*epsilon_j. Use pairs of integers throughout.
    def bag(e, s):
        x, y = 1, 0
        for j in range(d):
            if (1 << j) & s:
                z = sign(e, 1 << j)
                x, y = (d-1)*x-z*y, z*x+(d-1)*y
        return x

    # Integer weights 1,...,size. Recover them from scores by centring and inversion.
    scores = [sum((e+1)*bag(e, s) for e in reps) for s in sets]
    coeff = {}
    for s in even:
        v = sum((1-d)**(s.bit_count()-t.bit_count())*scores[t] for t in sets if t & s == t)
        coeff[s] = v*(-1)**(s.bit_count()//2)
        assert coeff[s] == sum((e+1)*sign(e, s) for e in reps)
    for e in reps:
        assert sum(coeff[s]*sign(e, s) for s in even) == size*(e+1)

    # Test all lower-degree sign monomials, including odd ones, on the full cube.
    high = (1 << D)-1
    for s in sets:
        if s.bit_count() < D:
            assert sum(sign(e, s)*sign(e, high) for e in sets) == 0
    delta = F(sum(sign(e, high)*bag(e, high) for e in reps), size//2)
    assert delta == 2*(-1)**(D//2)
    print(f"C4^{d}: {size} orbit weights recovered, first parity contrast at {D} loops = {delta}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exchange(moments())
    dimension_one()
    continuous()
    for dimension in range(2, 9):
        parity(dimension)
