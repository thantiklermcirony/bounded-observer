"""Length.md. Exact integer and rational checks, Python 3.11 standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def budget(d, r):
    m = int(d)
    if m < 2:
        return r + 1
    h = r // (2*m-2 if d == m else 2*m)
    return (h+1)*(r+1-h)


def cutoff(d):
    if d <= 2:
        return int(d)
    lo, hi = 0, int(d*d)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if budget(d, mid) > d*d:
            hi = mid
        else:
            lo = mid
    assert budget(d, hi) > d*d >= budget(d, hi-1)
    return hi


def words():
    checked = 0
    for r in range(1, 11):
        for w in product(range(3), repeat=r):
            counts = [len({w[i:i+k] for i in range(r-k+1)}) for k in range(r+1)]
            for m in (2, 3, 4, 5):
                # Check the combinatorial lemma also at its maximal h.
                h = r//m
                for p in range(1, h+1):
                    if any(w[i:i+p]*m == w[i:i+m*p] for i in range(r-m*p+1)):
                        h = p-1
                        break
                for k, count in enumerate(counts):
                    assert count >= min(k+1, h+1, r-k+1)
                assert sum(counts) >= (h+1)*(r+1-h)
                checked += 1
    print(f"Subword bounds passed {checked:,} ternary word and power comparisons.")


def scalar():
    for r in range(1, 15):
        # Leading coefficient functional on polynomials evaluated at 0,...,r.
        coeff = [F((-1)**(r-i)*comb(r, i), factorial(r)) for i in range(r+1)]
        for j in range(r+1):
            assert sum(c*i**j for i, c in enumerate(coeff)) == int(j == r)
        norm2 = sum(c*c for c in coeff)
        delta = 1/(2*norm2**2)
        # Subtracting this positive rank-one operator from a projection
        # leaves the spectrum in [-1/2,1]. Check the ordinary null test.
        polynomial = [0]*(r-1)+[1]
        for atom in range(r+1):
            polynomial = [a-atom*b for a, b in zip([0]+polynomial, polynomial+[0])]
        moments = [sum(i**j for i in range(r+1)) for j in range(4*r+1)]
        moments[-1] -= delta
        assert len(polynomial) == 2*r+1
        assert sum(a*b*moments[i+j] for i, a in enumerate(polynomial)
                   for j, b in enumerate(polynomial)) == -delta
    print("Scalar obstruction checked at depths 1 through 14.")


def matrix():
    checked = 0
    for n in range(2, 11):
        # D=diag(0,...,n-1), B=ones. Integer forward differences suffice.
        def vector(k):
            return [(-1)**(k-a)*comb(k, a) if a <= k else 0 for a in range(n)]
        for r in range(2, 2*n-1):
            i = min(n-1, r-1)
            j = r-1-i
            assert 0 <= j < i < n
            a, b = vector(i), vector(j)
            C = [[u*y-v*x for x, y in zip(a, b)] for u, v in zip(a, b)]
            # Real skew coefficient matrix. Multiplication by i makes the
            # functional star-compatible without changing any absolute value.
            def value(p, q):
                return sum(C[h][k]*h**p*k**q for h in range(n) for k in range(n))
            assert all(C[h][h] == 0 for h in range(n))
            assert all(value(p, q) == 0 for p in range(r-1) for q in range(r-1-p))
            assert value(i, j) == factorial(i)*factorial(j)
            for d in (n+1, F(2*n+1, 2)):
                scale = d/F(n)
                norm2 = sum(x*x for row in C for x in row)/scale
                delta = (1-1/scale)/(2*norm2**2)
                assert 1/scale+delta*norm2**2 < 1
                # W(p* p) for p=w^2-tr(w)w, rank-one w=D^i B D^j.
                assert -delta*value(i, j)**4 < 0
                checked += 1
    print(f"Matrix obstruction checked at {checked} sizes, totals and depths.")


def pair():
    # Build the entire two-letter, depth-two comparison independently.
    # In this real example the cross block is symmetric, so diagonalize
    # the two permutation labels by taking their sum and difference.
    def positive(A):
        while A:
            a, *v = A[0]
            if a < 0 or (a == 0 and any(v)):
                return False
            A = [row[1:] for row in A[1:]]
            if a:
                A = [[x-b*c/a for x, c in zip(row, v)] for row, b in zip(A, v)]
        return True

    slots = ["", "D", "B", "DD", "DB", "BD", "BB"]
    pairs = list(product(slots, repeat=2))
    for d, delta, valid in [(F(2), F(0), True), (F(2), F(1, 64), False),
                            (F(5, 2), F(1, 64), True)]:
        def W(word):
            a, b, c, e = 1, 0, 0, 1
            for s in word:
                if s == "D":
                    a, c = 0, 0
                else:
                    a, b, c, e = a+b, a+b, c+e, c+e
            shift = delta if len(word) == 8 else 0
            for j in range(0, len(word), 2):
                shift *= {"DB": 1, "BD": -1}.get(word[j:j+2], 0)
            return d*(a+e)/2-shift
        def entry(row, col, sign):
            a, b = row
            c, e = col
            x, y = a[::-1]+c, b[::-1]+e
            return W(x)*W(y)+sign*W(y+x)
        checks = []
        for sign in (-1, 1):
            A = [[entry(i, j, sign) for j in pairs] for i in pairs]
            assert A == list(map(list, zip(*A)))
            checks.append(positive(A))
        assert all(checks) == valid
        p = "DB"
        assert sum((-1)**(j+k)*W(p[::-1]*j+p*k) for j, k in product((1, 2), repeat=2)) == -delta
    print("Exact 98-row comparisons. Top perturbation fails at d=2, passes at d=5/2.")


if __name__ == "__main__":
    print("  d    old sufficient    new sufficient    necessary")
    for n in (1, 2, 3, 4, 5, 10, 20, 50, 100, 1000):
        lower = max(n, 2*n-3)
        assert lower <= cutoff(n) <= n*n
        print(f"{n:4} {n*n:17} {cutoff(n):17} {lower:12}")
    words()
    scalar()
    matrix()
    pair()
    print("Exact model checks. No measured data.")
