"""Compare individual contrasts with a joint contrast. Exact rational arithmetic."""
from fractions import Fraction
from itertools import permutations
from math import factorial


def cycles(p):
    left = set(range(len(p)))
    n = 0
    while left:
        j = min(left)
        n += 1
        while j in left:
            left.remove(j)
            j = p[j]
    return n


def relative(a, b):
    return tuple(b[a.index(j)] for j in range(len(a)))


def sign(a):
    return (-1)**sum(x > y for j, y in enumerate(a) for x in a[:j])


def test(k, t):
    rows = list(permutations(range(k)))
    c = list(map(sign, rows))
    assert sum(c) == 0
    E = [[t**cycles(relative(i, j)) for j in rows] for i in rows]
    contrasts = [E[i][i] + E[j][j] - E[i][j] - E[j][i]
                 for i in range(len(rows)) for j in range(i)]
    q = sum(ci*cj*E[i][j] for i, ci in enumerate(c)
            for j, cj in enumerate(c))
    want = Fraction(factorial(k))
    for i in range(k):
        want *= t-i
    assert q == want and min(contrasts) >= 0
    return len(contrasts), min(contrasts), q


if __name__ == "__main__":
    for t in [Fraction(3, 2), Fraction(2), Fraction(3)]:
        n, least, value = test(3, t)
        print(f"weight {t}, {n} single contrasts, minimum {least}, joint {value}")
    assert test(3, Fraction(3,2)) == (15, Fraction(9,4), Fraction(-9,4))
    assert test(2, Fraction(2))[2] == 4
    for k in range(3, 6):
        assert test(k, Fraction(2*k-3,2))[2] < 0
    print("Sign checks also passed at orders 2, 4 and 5.")

    from math import exp, log, sqrt
    t = Fraction(3, 2)
    mean = test(3, t)[2] / (6**2 * t**3)
    assert mean == Fraction(-1, 54)
    n = 100_000
    h = sqrt(2 * log(3 / 0.05) / n)
    assert -mean > h
    miss = exp(-n * (-mean-h)**2 / 2)
    assert miss < 0.012
    print(f"mean {mean}, trials {n}, threshold {h:.8f}, miss upper bound {miss:.8f}")
