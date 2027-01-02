"""R574. Rational checks of Laplace exponents and hit reconstruction."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def mv(A, b):
    return [dot(row, b) for row in A]


def invert(A):
    """Exact inverse and determinant. The matrices here have positive pivots."""
    n = len(A)
    R = [list(map(F, row))+[F(i == j) for j in range(n)]
         for i, row in enumerate(A)]
    det = F(1)
    for i, row in enumerate(R):
        a = row[i]
        assert a > 0
        det *= a
        R[i] = [x/a for x in row]
        for j in range(n):
            if i != j:
                R[j] = [x-R[j][i]*y for x, y in zip(R[j], R[i])]
    return [row[n:] for row in R], det


def root(x):
    y = F(isqrt(x.numerator), isqrt(x.denominator))
    assert y*y == x
    return y


def overlap(a, b, h):
    """Invert a two-site transform, using marginal success rates a,b."""
    gap = root((h/a-1)*(h/b-1))
    smaller, larger = (1-gap)/h, (1+gap)/h
    assert 0 <= smaller <= min(1/a, 1/b)
    assert smaller == larger or larger > min(1/a, 1/b) or a*b*larger**2 == 1
    return smaller


def experiment(name, raw):
    # Vertex zero is the port. Every diagonal is counted once in the row sum.
    W = [[F(x, sum(raw[0])) for x in row] for row in raw]
    n = len(W)-1
    I = range(n)
    m = [sum(row) for row in W[1:]]
    P = [[W[i+1][j+1]/m[i] for j in I] for i in I]
    b = W[0][1:]
    A = [[m[i]*(i == j)-W[i+1][j+1] for j in I] for i in I]
    G, detA = invert(A)
    assert mv(A, [1]*n) == b and mv(G, b) == [1]*n

    def gate(z):
        # Direct probability of a mark before the next port epoch.
        Q = [[(i == j)-z[i]*P[i][j] for j in I] for i in I]
        R, _ = invert(Q)
        return dot(b, mv(R, [1-x for x in z]))

    tests = finite = 0
    for z in product([F(i, 4) for i in range(5)], repeat=n):
        h = gate(z)
        active = [i for i in I if z[i] != 1]
        B = [[G[i][j]+(i == j)*z[i]/(m[i]*(1-z[i]))
              for j in active] for i in active]
        R, _ = invert(B)
        assert sum(map(sum, R), F(0)) == h
        tests += 1
        if 0 in z:
            continue  # A hard mark has infinite killing parameter.
        lam = [m[i]*(1-z[i])/z[i] for i in I]
        K = [[A[i][j]+(i == j)*lam[i] for j in I] for i in I]
        D = [[(i == j)+G[i][j]*lam[j] for j in I] for i in I]
        Kinv, detK = invert(K)
        _, detD = invert(D)
        assert detD*detA == detK
        assert sum(b)-dot(b, mv(Kinv, b)) == h
        finite += 1

    def marks(indices, z):
        return gate([z if i in indices else F(1) for i in I])

    single = [marks([i], F(0)) for i in I]
    soft = [marks([i], F(1, 2)) for i in I]
    recovered = [1/(1/c-1/h) for h, c in zip(single, soft)]
    assert recovered == m
    # No random marks. From i, reach the port before a second visit to i.
    once = []
    for i in I:
        other = [j for j in I if i != j]
        Q = [[(j == k)-P[j][k] for k in other] for j in other]
        R, _ = invert(Q)
        before_i = mv(R, [b[j]/m[j] for j in other])
        escape = b[i]/m[i] + dot([P[i][j] for j in other], before_i)
        once.append(single[i]*escape)
        assert single[i]**2/once[i] == recovered[i]
    G2 = [[F(0)]*n for _ in I]
    for i in I:
        G2[i][i] = 1/single[i]
    nested = 0
    for i, j in combinations(I, 2):
        h = marks([i, j], F(0))
        g = overlap(single[i], single[j], h)
        if h == max(single[i], single[j]):
            nested += 1
        c = marks([i, j], F(1, 2))
        assert c > max(soft[i], soft[j])
        assert overlap(soft[i], soft[j], c) == g
        G2[i][j] = G2[j][i] = g
    assert G2 == G
    A2, _ = invert(G2)
    b2 = [sum(row) for row in A2]
    W2 = [[1-sum(b2), *b2]]
    for i in I:
        W2.append([b2[i]]+[recovered[i]*(i == j)-A2[i][j] for j in I])
    assert W2 == W
    print(name, "gate laws", tests, "finite Gaussian completions", finite,
          "nested hard pairs", nested)
    print("  hard", *single, "fair", *soft, "masses", *recovered)
    print("  exactly one visit", *once)
    return single, soft


if __name__ == "__main__":
    experiment("two branches", [[2, 3, 1, 4, 0], [3, 1, 2, 0, 0],
                                [1, 2, 5, 0, 0], [4, 0, 0, 2, 3],
                                [0, 0, 0, 3, 4]])
    experiment("cross links", [[0, 1, 1, 2], [1, 3, 1, 1],
                               [1, 1, 4, 2], [2, 1, 2, 1]])
    experiment("equal leaves", [[0, 1, 1], [1, 0, 0], [1, 0, 0]])
    h, c = experiment("holding", [[0, 1], [1, 2]])
    assert h == [1] and c == [F(3, 4)]
    # At lambda=1 the normalized clock survival per visit is 3/4.
    # The visit count before return is geometric with success 1/3.
    z = F(3, 4)
    assert 1-(z/3)/(1-2*z/3) == F(1, 2) != c[0]
    print("Holding control at lambda=1, normalized exponent 1/2, raw exponent 3/4")
    print("All pinned covariances, normalized weights and loops recovered exactly")
