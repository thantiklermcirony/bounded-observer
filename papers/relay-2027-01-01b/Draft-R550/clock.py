"""R550. Exact synthetic checks. Python 3.11 standard library only."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb


UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))
ROWS = ((1, 0), (-1, 1))  # in quarter turns


def numerators(rows, n):
    return tuple(x*n[0]+y*n[1] for x, y in rows)


def trace(rows, n):
    terms = [UNITS[v % 4] for v in numerators(rows, n)]
    return tuple(F(sum(v), len(rows)) for v in zip(*terms))


def pair(rows, n, v):
    a, b = trace(rows, n)
    c, e = trace(rows, v)
    return a*c-b*e


def score_data():
    words = [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    readings = {}
    pivot = None
    for n in words:
        ref = n if pivot is None else pivot
        a = trace(ROWS, n)[0]
        r = pair(ROWS, n, ref)
        readings[n] = (a, ref, r)
        if pivot is None and a*a != r:
            pivot = n
    assert pivot == (0, 1) and readings[pivot][0]**2 - readings[pivot][2] == F(1, 4)
    for n, (a, ref, r) in readings.items():
        b = 2*(a*readings[ref][0]-r)
        assert (a, b) == trace(ROWS, n)
    options = []
    for rows in combinations_with_replacement(product(range(4), repeat=2), 2):
        if all(trace(rows, n)[0] == a and pair(rows, n, ref) == r
               for n, (a, ref, r) in readings.items()):
            options.append(rows)
    assert set(options) == {tuple(sorted((s*x % 4, s*y % 4) for x, y in ROWS))
                            for s in (1, -1)}
    print("Words U, V, U^2, UV, V^2")
    print("Single scores", *(a for a, _, _ in readings.values()))
    print("Pair scores using U then V as reference", *(r for _, _, r in readings.values()))
    print("Compatible joint fourth-root spectra up to row order", len(options))
    assert pair(ROWS, (1, 0), (1, 0)) == 0 and trace(ROWS, (2, 0))[0] == -1
    assert trace(ROWS, (1, 2)) == (0, 1)
    assert all(pair(ROWS, n, n) > -1 for n in product(range(-2, 3), repeat=2)
               if sum(map(abs, n)) < 3)
    assert all(pair(ROWS, n, n) > -1 for j in range(4) for n in ((j, 0), (0, j)))
    print("First perfect word UV^2 at cost 3")


def finite_costs(q):
    # Exhaust the explicitly calibrated two-row, two-control clocks of period q.
    vectors = list(product(range(q), repeat=2))
    cost = [min(i, q-i)+min(j, q-j) for i, j in vectors]
    target = q//4
    bad = [(a, b) for a, b in vectors if (a+b) % 4 == 2]
    possible = largest = ties = 0
    for (a, b), (c, e) in product(vectors, repeat=2):
        obstruction = any((a*x+c*y) % q == 0 and (b*x+e*y) % q == 0 for x, y in bad)
        best = min((cost[i] for i, (x, y) in enumerate(vectors)
                    if (a*x+b*y) % q == target and (c*x+e*y) % q == target),
                   default=None)
        assert obstruction == (best is None)
        if best is not None:
            possible += 1
            assert best <= 3*q//4
            largest = max(largest, best)
            ties += best == 3*q//4
    assert largest == 3*q//4 and ties
    print(f"Period {q}    {q**4} clocks    {possible} exact    worst cost {largest}    {ties} ties")


def sharp_family():
    cases = 0
    for q in (4, 8, 12, 16):
        for m in range(1, 5):
            # Check shortest residue costs in the triangular examples.
            cost = min(sum(min(x, q-x) for x in v)
                       for v in product(range(q), repeat=m)
                       if v[0] in (q//4, 3*q//4)
                       and all((x-v[0]) % q == v[0] for x in v[1:]))
            assert cost == (2*m-1)*q//4
            cases += 1
    print("Sharp triangular examples", cases)


def bounds():
    # eta=1/10, cos^2(pi/10)=(5+sqrt(5))/8 < 91/100.
    assert (8*F(91, 100)-5)**2 > 5
    n = 64
    cn = F(comb(2*n, n), 4**n)**2
    assert F(91, 100)**n <= cn/2
    gamma = min(F(max(min(v % 4, -v % 4) for v in (a-b, b)), 4)
                for a, b in product(range(-n, n+1), repeat=2) if (a+b) % 4 == 2)
    assert gamma == F(1, 4)
    length = 41
    assert 2*length**2 * gamma**2 * cn > 1 >= 2*(length-1)**2 * gamma**2 * cn
    # Actual distribution of two independent differences of uniform integers.
    # Each quarter-turn cosine-squared is 1, 1/2 or 0, all exact.
    values = [F(1), F(1, 2)**n, F(0), F(1, 2)**n]
    average = F(0)
    for x, y in product(range(1-length, length), repeat=2):
        u, v = numerators(ROWS, (x, y))
        chance = F((length-abs(x))*(length-abs(y)), length**4)
        average += chance*values[(u-1) % 4]*values[(v-1) % 4]
    assert average >= cn - 1/(4*length**2*gamma**2) > cn/2
    print(f"Fourier certificate    N {n}    gamma {gamma}    L {length}    cost {2*(length-1)}")
    lower = 8*(F(1, 2)-1000*F(1, 10000))**2 / 4
    assert lower == F(8, 25)
    print("Almost invariant through 1000 uses    defect at least", lower)


def delay():
    for m in (1, 2, 7, 100, 10001):
        first = next(t for t in range(m+1) if (t*(2*m+1)) % (4*m) in (m, 3*m))
        assert first == m
    print("First exact word costs for delayed scalar controls    1, 2, 7, 100, 10001")


if __name__ == "__main__":
    score_data()
    finite_costs(4)
    finite_costs(8)
    sharp_family()
    bounds()
    delay()
