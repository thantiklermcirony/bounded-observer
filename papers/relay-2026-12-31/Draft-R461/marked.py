"""R461. Exact finite exchangeable counterexamples. Python 3.11, stdlib.

The marked-sector calculation uses integer polynomials at primitive roots
of unity. The smaller-sector test evaluates the alternating word on actual
integer matrices before normalization. The box tests enumerate placements
and internal basis configurations independently of the closed formula.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import ceil, comb, factorial
from random import Random


def signed_orders(h):
    for p in permutations(range(h)):
        inversions = sum(a > b for j, a in enumerate(p) for b in p[j+1:])
        yield p, (-1)**inversions


def divide(f, g):
    """Integer polynomial division by monic g, constant coefficient first."""
    assert g[-1] == 1
    r = list(f)
    q = [0]*(len(f)-len(g)+1)
    for k in reversed(range(len(q))):
        q[k] = r[k+len(g)-1]
        for j, x in enumerate(g):
            r[k+j] -= q[k]*x
    return tuple(q), tuple(r[:len(g)-1])


@lru_cache(maxsize=None)
def cyclotomic(h):
    f = (-1,) + (0,)*(h-1) + (1,)
    for a in range(1, h):
        if h % a == 0:
            f, r = divide(f, cyclotomic(a))
            assert not any(r)
    return f


def check_shift(h):
    # For input j evaluate each word right to left. The output index is
    # common to all orders. Collect the signed amplitude by phase exponent.
    coeff = [[0]*h for _ in range(h)]
    for p, sign in signed_orders(h):
        for j in range(h):
            power = sum((j+a)*c for a, c in enumerate(reversed(p)))
            coeff[j][power % h] += sign
    for c in coeff:
        # Squared modulus on the unit circle, exponents reduced modulo h.
        square = [sum(c[j]*c[(j-k) % h] for j in range(h)) for k in range(h)]
        square[0] -= h**h
        assert not any(divide(square, cyclotomic(h))[1])
    lam = F(h**h, factorial(h)**2)
    l = ceil(1/lam)
    a = 1/((l+1)*lam)
    assert 0 < a <= 1 and (l+1)*a*lam == 1
    return lam, l+1


def multiply(A, B):
    cols = list(zip(*B))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in A]


def check_small(h):
    # Scaling X,Y to contractions multiplies every order by the same factor.
    n = h-1
    rng = Random(461+h)
    X, Y = [[[rng.randint(-2, 2) for _ in range(n)] for _ in range(n)]
            for _ in range(2)]
    powers = [[[int(i == j) for j in range(n)] for i in range(n)]]
    for _ in range(h-1):
        powers.append(multiply(powers[-1], X))
    steps = [multiply(Y, p) for p in powers]
    output = [[0]*n for _ in range(n)]
    for p, sign in signed_orders(h):
        word = powers[p[0]]
        for i in p[1:]:
            word = multiply(word, steps[i])
        for i, row in enumerate(word):
            for j, x in enumerate(row):
                output[i][j] += sign*x
    assert not any(map(any, output))


def box(N, d, r, h):
    assert N > d >= 2 and 1 <= r < d < h
    b = d-r
    positions = list(combinations(range(N), r))
    counts = [0]*(d+2)
    hits = [0]*(N+1)
    joints = 0
    for marks in positions:
        for k in range(N+1):
            hits[k] += int(any(i < k for i in marks))
        joints += int(0 in marks and 1 in marks)
        alphabets = [range(b, b+h) if i in marks else range(b) for i in range(N)]
        for state in product(*alphabets):
            for size in (d, d+1):
                counts[size] += int(len(set(state[:size])) == size)
    total = len(positions)*b**(N-r)*h**r
    weight = F(counts[d], total*factorial(d))
    expected = (F(comb(d, r), comb(N, r))*F(factorial(b), b**b)
                * F(factorial(h), factorial(h-r)*h**r) / factorial(d))
    assert weight == expected > 0 and counts[d+1] == 0
    errors = [F(x, len(positions)) for x in hits]
    assert all(errors[k] == 1-F(comb(N-k, r), comb(N, r)) for k in range(N+1))
    covariance = F(joints, len(positions)) - errors[1]**2
    assert covariance == -F(r*(N-r), N*N*(N-1))
    print(f"{N:2d} {d:2d} {r:2d} {h:2d} {str(weight):>10}      0"
          f"  {str(errors[1]):>6}  {str(errors[2]):>6}  {str(covariance):>10}")


if __name__ == "__main__":
    print("Exact marked amplitude square and polynomial degree in A")
    for h in range(3, 8):
        lam, degree = check_shift(h)
        if h <= 6:
            check_small(h)
        print(f"h={h}   lambda={str(lam):>14}   degree={degree}")
    print("Integer-matrix cancellations checked in dimensions 2 through 5.")
    print("\n N  d  r  h       P(d) P(d+1)    TV1     TV2   covariance")
    for args in ((5, 2, 1, 3), (6, 3, 1, 4), (6, 3, 2, 5),
                 (7, 4, 2, 5), (7, 4, 3, 7)):
        box(*args)
