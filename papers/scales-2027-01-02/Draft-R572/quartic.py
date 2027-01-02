"""R572. Independent rational check of the quartic scale eigenvalue.

An edge (i, j, w, q) contributes w |exp(i t q) u_j - u_i|^2, including
both incidences if i == j. The overall scale c has been divided out.
For connected balanced networks, extract the small eigenvalue from the
characteristic determinant by a direct permutation sum. Compare it with

    (V/n) t^2 - (S + r^T L^+ r) t^4 / n + O(t^6),

where V = sum(w q^2), S = sum(w q^4)/12, L is the zero-wave Laplacian
and r is the centered vector of incident half-moments. The test graphs
probe the algebra, without requiring a geometric realization.
Run python quartic.py with standard Python and assertions enabled.
"""

from fractions import Fraction as F
from itertools import permutations
from math import factorial
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(n, edges):
    # Use tau = i t. Each matrix entry stores the coefficients of tau^0..4.
    B = [[[F(0) for _ in range(5)] for j in range(n)] for i in range(n)]
    m = [F(0)] * n
    V = S = F(0)
    for i, j, weight, offset in edges:
        w, q = F(weight), F(offset)
        assert w > 0
        B[i][i][0] += w
        B[j][j][0] += w
        for k in range(5):
            B[i][j][k] -= w * q**k / factorial(k)
            B[j][i][k] -= w * (-q)**k / factorial(k)
        m[i] += w * q**2 / 2
        m[j] += w * q**2 / 2
        V += w * q**2
        S += w * q**4 / 12
    assert all(sum(entry[1] for entry in row) == 0 for row in B)
    r = [x - V/n for x in m]
    assert sum(r) == 0

    # Ground the last site to solve L x = r. The choice of additive
    # constant drops out of r^T x because r sums to zero.
    T = [[B[i][j][0] for j in range(n-1)] + [r[i]] for i in range(n-1)]
    for i in range(n-1):
        T[i] = [x / T[i][i] for x in T[i]]
        for j in range(n-1):
            if j != i:
                T[j] = [x - T[j][i]*y for x, y in zip(T[j], T[i])]
    correction = sum((a*row[-1] for a, row in zip(r, T)), F(0))

    def det(a2, a4):
        """Coefficients of det(B(tau) - (a2 tau^2 + a4 tau^4) I)."""
        result = [F(0)] * 5
        for p in permutations(range(n)):
            inversions = sum(u > v for i, u in enumerate(p) for v in p[i+1:])
            term = [F((-1)**inversions)] + [F(0)] * 4
            for i, j in enumerate(p):
                entry = B[i][j][:]
                if i == j:
                    entry[2] -= a2
                    entry[4] -= a4
                term = [sum(x * entry[k-l] for l, x in enumerate(term[:k+1]))
                        for k in range(5)]
            result = [x + y for x, y in zip(result, term)]
        return result

    # At the simple zero, the coefficient multiplying the next unknown
    # is always the derivative of the characteristic polynomial at zero.
    base = det(0, 0)
    slope = det(1, 0)[2] - base[2]
    assert slope != 0 and base[0] == base[1] == base[3] == 0
    a2 = -base[2] / slope
    a4 = -det(a2, 0)[4] / slope
    assert det(a2, a4) == [0] * 5

    # Return to t via tau^2 = -t^2 and tau^4 = t^4.
    assert -a2 == V/n and a4 == -(S + correction)/n
    return V, correction, -a2, a4


def main():
    print("Exact values for V, correction, t^2 coefficient, t^4 coefficient")
    print("One loop", *check(1, [(0, 0, 3, 2)]))
    print("Two sites with a loop", *check(2, [(0, 1, 2, 1), (0, 1, 1, -2),
                                              (0, 0, 3, 2)]))
    rng = Random(90199)
    count = nonzero = 0
    for n in range(1, 6):
        for _ in range(8):
            edges = []
            # Constant w*q around each cycle enforces site balance.
            for _ in range(2):
                ids = rng.sample(range(n), n)
                flow = rng.choice([-3, -1, 1, 4])
                for i, j in zip(ids, ids[1:] + ids[:1]):
                    w = rng.randint(1, 4)
                    edges.append((i, j, w, F(flow, w)))
            for i in range(n):
                edges.append((i, i, rng.randint(1, 5), rng.randint(1, 5)))
            _, correction, _, _ = check(n, edges)
            count += 1
            nonzero += int(bool(correction))
    print(count, "further exact matches,", nonzero, "with nonzero correction")


if __name__ == "__main__":
    main()
