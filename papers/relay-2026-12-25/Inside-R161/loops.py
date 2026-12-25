"""Exact checks for the determinant preparation and reading argument.

Uses only integer and rational arithmetic. No device data.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod


def sign(p):
    return (-1) ** sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def insert_word(word):
    rows = []
    for a in word:
        for row in rows:
            j = next((i for i, b in enumerate(row) if b > a), len(row))
            if j == len(row):
                row.append(a)
                break
            row[j], a = a, row[j]
        else:
            rows.append([a])
    return tuple(map(len, rows))


def place(base, positions, symbols):
    it, rest = iter(symbols), iter(base)
    return tuple(next(it) if j in positions else next(rest)
                 for j in range(len(base) + len(symbols)))


def exchange_span(r, m, h):
    # Coefficients of the probability polynomial, by letter counts.
    # Generate all vectors alternating on h selected slots and row-reduce.
    basis, ranks = {}, Counter()
    for slots in combinations(range(m), h):
        for labels in combinations(range(r), h):
            for rest in product(range(r), repeat=m-h):
                row = {place(rest, slots, w): F(sign(w)) for w in permutations(labels)}
                while row:
                    k = min(row)
                    factor = row[k]
                    if k not in basis:
                        basis[k] = {w: x/factor for w, x in row.items()}
                        ranks[tuple(k.count(i) for i in range(r))] += 1
                        break
                    for w, x in basis[k].items():
                        row[w] = row.get(w, F(0)) - factor*x
                        if row[w] == 0:
                            del row[w]
    return ranks


def success(weights, m):
    # Greedy wait for the descending subsequence of full length.
    s = sum(weights)
    r = len(weights)
    masses = [1] + [0]*r
    for _ in range(m):
        t = [0]*r + [s*masses[r]]
        for i, k in enumerate(reversed(weights)):
            t[i] += (s-k)*masses[i]
            t[i+1] += k*masses[i]
        masses = t
    assert sum(masses) == s**m
    return F(masses[r], s**m)


def verify_heights():
    tables = words = points = 0
    for r, max_m in [(2,7), (3,5), (4,4)]:
        for m in range(1, max_m+1):
            tally = Counter()
            for w in product(range(r), repeat=m):
                shape = insert_word(w)
                count = tuple(w.count(i) for i in range(r))
                tally[len(shape), count] += 1
                words += 1
            for h in range(1, min(r,m)+1):
                by_height = Counter()
                for (height, count), k in tally.items():
                    if height >= h:
                        by_height[count] += k
                assert by_height == exchange_span(r, m, h)
                tables += 1
            for weights in [(1,)*r, tuple(range(1, r+1)), (7,)+(1,)*(r-1)]:
                mass = sum(k*prod(a**b for a,b in zip(weights,count))
                           for (height,count),k in tally.items() if height == r)
                assert success(weights,m) == F(mass, sum(weights)**m)
                points += 1
    print(f"{words} words, {tables} alternating span tables, {points} waiting time checks.")


def det(a):
    if not a:
        return 1
    return sum((-1)**j * x * det([row[:j] + row[j+1:] for row in a[1:]])
               for j,x in enumerate(a[0]))


def verify_fill():
    checks = 0
    for d in range(2,7):
        # Integer columns of a scaled Householder reflection.
        v = list(range(1, d+1))
        q = sum(x*x for x in v)
        rows = [[(q if i==j else 0)-2*v[i]*v[j] for j in range(d)] for i in range(d)]
        def minor(I,J):
            return det([[rows[i][j] for j in J] for i in I])
        for r in range(1,d):
            target = {I:minor(I,range(r)) for I in combinations(range(d),r)}
            target_norm = sum(x*x for x in target.values())
            assert target_norm == q**(2*r)
            for h in range(1,r+1):
                C = comb(d-h,r-h)
                # Test a superposition in wedge^h of the rotated support.
                psi = {I:sum((j+1)*minor(I,J) for j,J in enumerate(combinations(range(r),h)))
                       for I in combinations(range(d),h)}
                total = overlap = 0
                for J in combinations(range(d),r-h):
                    dot = 0
                    for I,x in psi.items():
                        if set(I).isdisjoint(J):
                            total += x*x
                            dot += x*sign(J+I)*target[tuple(sorted(J+I))]
                    overlap += dot*dot
                assert total == C*sum(x*x for x in psi.values())
                assert F(overlap, target_norm*total) == F(1,C)
                checks += 1
    print(f"{checks} exact exterior extension fidelities in rotated subspaces.")


def verify_reading():
    # Swap the final occupied direction with an unused one.
    for r in range(1,7):
        amps = {}
        for w in permutations(range(r)):
            v = ((r if w[0]==r-1 else w[0]),)+w[1:]
            amps[v] = sign(w)
        n = len(amps)
        original = F(sum(sign(w)*amps.get(w,0) for w in permutations(range(r))),n)
        assert original == F(r-1,r)
        sums = Counter()
        for v, b in amps.items():
            sums[tuple(sorted(v))] += sign(v)*b
        alt = F(sum(x*x for x in sums.values()),n*n)
        assert alt == original**2+F(1,r*r)
    print("6 leakage examples. At rank 2 the return is 1/4 but alternation alone gives 1/2.")


def verify_reuse():
    checked = 0
    for j in range(41):
        s = F(j,40)
        b = 2*s*(1-s)
        assert 1-(s*s+(1-s)**2)==b
        miss = b
        for k in range(41):
            assert miss == b*(1-b)**k <= F(1,k+1)
            miss *= s*s+(1-s)**2
            checked += 1
    print(f"{checked} repeat-use timeout comparisons.")


def main():
    verify_heights()
    verify_fill()
    verify_reading()
    verify_reuse()
    print("r=6, equal weights. Exact fractions rounded to six decimal places.")
    for m in (6,18,36,54,72):
        x = success((1,)*6,m)
        y = F(sum(comb(m,j)*5**(m-j) for j in range(6,m+1)),6**m)
        assert x == y
        print("copies %2d  exact preparation probability %.6f"%(m,x))
    p = (7,2,1)
    print("r=3, weights (7,2,1)/10, expected wait", sum(F(sum(p),i) for i in p))
    print("PASS. Synthetic examples only.")


if __name__ == "__main__":
    main()
