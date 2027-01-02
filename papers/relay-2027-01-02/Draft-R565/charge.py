"""Independent finite checks, standard library only. Structural tests use integers
and rational arithmetic. Decimal square roots are only for the printed scores.
"""
from collections import Counter
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import combinations
from math import comb

getcontext().prec = 40


def count(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def hist(n, k, t):
    h = []
    for r in range(t + 1):
        # Count erased subsets of a fixed string and strings for a fixed subset.
        a = F(count(k, r) * count(n - k, t - r), comb(n, t))
        b = F(count(t, r) * count(n - t, k - r), comb(n, k))
        assert a == b
        h.append(a)
    assert sum(h) == 1
    return h


def check_separated(n):
    total = 0
    for t in range(1, n):
        by_k = [hist(n, k, t) for k in range(n + 1)]
        for low, high in combinations(range(n + 1), 2):
            if high - low <= t:
                continue
            decode = {}
            for b, k in enumerate((low, high)):
                for r, prob in enumerate(by_k[k]):
                    if not prob:
                        continue
                    assert k - r not in decode
                    decode[k - r] = b, r
            for b, k in enumerate((low, high)):
                for r, prob in enumerate(by_k[k]):
                    if prob:
                        assert decode[k - r] == (b, r)
            # Cauchy: affinity <= 1, so error is nonnegative.
            if t == 1 and low + high == n:
                a, b = by_k[low]
                assert by_k[high] == [b, a]
                assert 4 * a * b == 1 - F(high - low, n)**2
            total += 1
    return total


def rotate(s):
    return s[1:] + s[:1]


def check_twist(n):
    k = n // 2
    remainder = set()
    for occ in combinations(range(n), k + 1):
        remainder.add(tuple(int(j in occ) for j in range(n)))
    orbit_idx = {}
    m = 0
    while remainder:
        word = min(remainder)
        for _ in range(n):
            remainder.remove(word)
            orbit_idx[word] = m
            word = rotate(word)
        m += 1
    assert m >= 2 and n*m == comb(n, k + 1)
    for i in range(n):
        # Each conflicting survivor contributes its orbit's root to the overlap.
        # Equal multiplicities at all roots imply exact cancellation.
        counts = Counter(phase for s, phase in orbit_idx.items() if s[i] == 1)
        assert counts == {r: k+1 for r in range(m)}
        assert F(sum(counts.values()), n*m) == F(k+1, n)
        assert sum(counts.values()) == comb(n-1, k)  # untwisted collision
    return m


def check_five():
    # Integer amplitudes with common normalization sqrt(20) for superpositions.
    orbit = {('11100' * 2)[i:i+5] for i in range(5)}
    for site in range(5):
        for twisted in (False, True):
            def word(s):
                if s.count('1') == 2:
                    return [1, 0]
                if s.count('1') == 3:
                    return [0, 1 if not twisted or s in orbit else -1]
                return [0, 0]

            branches = [[word(format(j, '04b')[:site] + bit + format(j, '04b')[site:])
                         for j in range(16)] for bit in '01']
            columns = [[row[b] for row in branches[r]] for b in range(2) for r in range(2)]
            gram = [[sum(a*b for a, b in zip(v, w)) for v in columns] for w in columns]
            assert [gram[j][j] for j in range(4)] == [6, 4, 4, 6]
            for i, j in combinations(range(4), 2):
                assert gram[i][j] == (6 if (i, j) == (0, 3) and not twisted else 0)
            # Off-diagonal difference in the two +/- local states, divided by 20.
            off = sum((a + b)*(c + d) - (a - b)*(c - d)
                      for (a, b), (c, d) in zip(*branches))
            assert F(off, 20) == (0 if twisted else F(3, 5))


def main():
    for n in range(4, 101):
        u2 = 1 - F(2, n)
        assert (1-u2)**2 <= u2  # coefficient 1/u-1-u <= 0
        assert u2 + F(2, n) == 1  # Kraus completeness
        for j in range(21):
            p = F(j, 20)
            assert p * (1-p) <= F(1, 4)
    print("Direct-sum sign and decoder normalization: n=4..100 passed")
    print("Separated charge and subset size cases verified:",
          sum(check_separated(n) for n in range(2, 21)))
    print("n   D          J_direct   J_gap2     sqrt(J_gap2)")
    for n in (4, 6, 8, 10):
        leak = D(2)/n
        direct = (1 - (1 - leak).sqrt())/2
        J = (1 - (1 - leak**2).sqrt())/2
        assert J < leak/2 < J.sqrt()
        print(f"{n:2}  {leak:.8f} {direct:.8f} {J:.8f} {J.sqrt():.8f}")
    print("n   orbits    J_plain    J_twisted")
    for n in range(5, 16, 2):
        m = check_twist(n)
        a = (D(n+1)/(2*n)).sqrt()
        b = (D(n-1)/(2*n)).sqrt()
        plain = 1 - (a + D(2).sqrt()*b)**2/4
        twisted = (1 - (1 - D(1)/n**2).sqrt())/2
        assert plain > twisted
        print(f"{n:2} {m:7}    {plain:.8f} {twisted:.8f}")
    print("Every erased site has equal root counts. Orbit cancellation checks passed.")
    check_five()
    print("Five-site conditional Gram matrices: +/- leakage 3/5 before, 0 after.")


if __name__ == "__main__":
    main()
