"""R232. Exact stress-jet controllability and cost for one smooth gas.

Run with Python 3.10+ and no dependencies. All assertions use rationals.
The Gram matrices refer to independent spatial derivative slots, each
counted once. The displayed RMS coefficients are rounded for readability.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement as combrep, product
from math import comb, prod, sqrt


def moments(kmax):
    """Moments of X = (U + X')/2, U uniform on [-1,1], X' independent."""
    mu = [F(1)]
    for k in range(1, kmax + 1):
        mu.append(sum((comb(k, i) * mu[i] / (k - i + 1)
                       for i in range(k) if (k - i) % 2 == 0), F(0))
                  / (2**k - 1))
    return mu


def rows(m):
    """Independent components z^{ab}_I after eliminating sum_a z^{ab}_{aI}.

    A term is (spatial derivative tuple, monomial powers, coefficient).
    Use each ordered list of time replacements, with its sign. Group repeats.
    """
    result = {}
    for a, b in combrep(range(4), 2):
        for I in combrep(range(4), m):
            if a == 0 and 0 in I:
                continue
            j = I.count(0)
            terms = {}
            for replacements in product((1, 2, 3), repeat=j):
                deriv = tuple(sorted(I[j:] + replacements))
                indices = (a, b) + replacements
                powers = tuple(indices.count(i) for i in (1, 2, 3))
                key = (deriv, powers)
                terms[key] = terms.get(key, 0) + (-1)**j
            result[a, b, I] = [(d, e, n) for (d, e), n in terms.items()]
    assert len(result) == 10 * comb(m + 3, 3) - 4 * comb(m + 2, 3)
    return result


def gram(entries, h, m):
    mu = [x * h**i for i, x in enumerate(moments(2*m + 4))]

    def inner(row, other):
        return sum((n * k * prod(mu[i+j] for i, j in zip(e, f))
                    for d, e, n in row for t, f, k in other if d == t), F(0))
    return [[inner(u, v) for v in entries] for u in entries]


def inverse_column(G, i):
    """Exact positive pivots, backsubstitution and verification."""
    n = len(G)
    A = [row[:] + [F(j == i)] for j, row in enumerate(G)]
    for j in range(n):
        assert A[j][j] > 0
        for k in range(j+1, n):
            if A[k][j]:
                c = A[k][j] / A[j][j]
                for l in range(j, n+1):
                    A[k][l] -= c * A[j][l]
    x = [F(0)] * n
    for j in reversed(range(n)):
        x[j] = (A[j][n] - sum(A[j][k] * x[k] for k in range(j+1, n))) / A[j][j]
    assert all(sum(a*b for a, b in zip(row, x)) == (k == i)
               for k, row in enumerate(G))
    return x


def check_jet(m):
    A = rows(m)
    labels = list(A)
    idx = labels.index((1, 1, (0,)*m))
    G = gram(A.values(), F(1), m)  # h=1 only for dimensionless integration
    cost2 = inverse_column(G, idx)[idx]
    h = F(1, 4)
    scaled = gram(A.values(), h, m)
    degree = [int(a > 0) + int(b > 0) + I.count(0) for a, b, I in labels]
    assert all(scaled[i][j] == G[i][j] * h**(degree[i]+degree[j])
               for i in range(len(G)) for j in range(len(G)))
    assert inverse_column(scaled, idx)[idx] == cost2 / h**(2*(m+2))
    print(f"m={m}   rank={len(G)}   C_m^2={cost2}   C_m={sqrt(cost2):.6f}"
          f"   width-halving cost x{2**(m+2)}")


def check_normalization():
    # T=diag(1,-1/2,0,0), q=5/8, U=e0, n=1/1000, h=1/4.
    T = [F(1), F(-1, 2), F(0), F(0)]
    g = [1, -1, -1, -1]
    tr = lambda A: sum(a*b for a, b in zip(A, g))
    L = lambda A: tr(A) + 4*A[1]
    n, B, q = F(1, 1000), F(5, 4*10000), F(5, 8)
    c = moments(2)[2] * F(1, 4)**2
    assert c == F(1, 144)
    assert L(g) == 0 and L(T) == F(-1, 2) and T[0] + T[1] == F(1, 2)
    for d in (F(1, 100), F(1, 10000), F(1, 1000000)):
        S = [d, d*c, d*c, d*c]
        W = (tr(T) - 2*q - n - 2*B/3 - tr(S)) / (1 + n/2)
        rho, pressure = n + B + n*W/2, B/3
        K = [T[i] - q*g[i] - S[i] - (i == 0)*(rho+pressure) for i in range(4)]
        assert W > 0 and min(K) > 0 and (W - tr(K))/2 - pressure == q
        assert L(S) == d*(1+c) == S[0]+S[1]
        print(f"delta={d}   W={W}   min(K)={min(K)}   |a-1| <= {2*d*(1+c)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to check all identities.")
    assert moments(2) == [1, 0, F(1, 9)]
    print("One smooth massive gas. Exact Gram tests at h=1 (formal) and h=1/4.")
    for order in range(3):
        check_jet(order)
    print("Central decomposition and one-way coefficient strips at h=1/4.")
    check_normalization()
