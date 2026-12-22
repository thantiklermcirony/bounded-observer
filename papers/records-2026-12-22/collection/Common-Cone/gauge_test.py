"""Exact finite examples for Gauge.md. Run with Python 3, standard library only."""
from fractions import Fraction as Q


def check(condition, name):
    if not condition:
        raise AssertionError(name)


def mat(n, entry):
    return [[entry(i, j) for j in range(n)] for i in range(n)]


def eye(n):
    return mat(n, lambda i, j: int(i == j))


def block(a, b, c, d):
    return [x+y for x, y in zip(a+c, b+d)]


def scale(s, a):
    return [[s*x for x in row] for row in a]


def add(a, b):
    return mat(len(a), lambda i, j: a[i][j]+b[i][j])


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def skew(a):
    z = scale(0, a)
    return block(z, a, scale(-1, a), z)


def flux(rows):
    m = len(rows[0])//2
    return [sum(rows[i][a]*rows[j][a+m]-rows[j][a]*rows[i][a+m]
                for a in range(m)) for i, j in ((1, 2), (2, 0), (0, 1))]


def quadratic(m, beta, broken=False):
    # H = (D + theta B)^T M (D + theta B)/2 + beta B^T M^-1 B/2.
    M = mat(m, lambda i, j: 1+int(i == j))
    inv = mat(m, lambda i, j: int(i == j)-Q(1, m+1))
    theta = mat(m, lambda i, j: Q(i+j+1, 3))
    if broken:
        theta[0][1] += 1
    check(mul(M, inv) == eye(m), "inverse")
    C = mul(M, theta)
    Ct = [list(row) for row in zip(*C)]
    check(C != Ct, "noncommuting example")
    S = block(M, C, Ct, add(mul(Ct, theta), scale(beta, inv)))
    fields = [[(1+i+2*j)**2 % 11 - 5 for j in range(2*m)] for i in range(3)]
    expected = [beta*x for x in flux(fields)]
    check((flux(mul(fields, S)) == expected) != broken, "flux law")
    z = scale(0, S)
    P = block(S, z, z, S)
    K = skew(skew(eye(m)))
    # Spatial isotropy makes this screen independent of orientation.
    symbol = mul(K, P)
    check((mul(symbol, symbol) == scale(beta, eye(4*m))) != broken, "wave cone")


def cubic():
    # H3 = Re det(D+iB) with spatial rows, three species in each row.
    # Its Hessian at a unit field on axis 3 has only blocks 12 and 21.
    def omega(a, b, c):
        i, j, k = a % 3, b % 3, c % 3
        epsilon = (i-j)*(j-k)*(k-i)//2
        return epsilon*(1, 0, -1, 0)[a//3+b//3+c//3]

    J = skew(eye(3))
    K = skew(J)
    zero = scale(0, K)
    trace = 0
    for c in range(6):
        W = mat(6, lambda a, b: omega(a, b, c))
        check(all(W[a][b] == -W[b][a] and W[a][c] == 0
                  for a in range(6) for b in range(6)), "alternation")
        check(mul(J, W) == scale(-1, mul(W, J)), "anticommutation")
        W2 = mul(W, W)
        trace += sum(W2[i][i] for i in range(6))
        L = skew(W)
        check(add(mul(L, K), mul(K, L)) == zero, "linearized cone")
        P = add(eye(12), scale(Q(1, 4), L))
        defect = add(mul(mul(P, K), P), scale(-1, K))
        check(defect == scale(Q(1, 16), mul(mul(L, K), L)), "quadratic term")
        check(max(abs(x) for row in defect for x in row) == Q(1, 16), "cubic defect")
    check(trace == -24, "Gaussian trace obstruction")
    print("PASS  Cubic passes first variation, fails at amplitude 1/4."
          " Maximum defect 1/16, trace sum -24.")


if __name__ == "__main__":
    for m in (2, 3):
        for beta in (1, Q(7, 4)):
            quadratic(m, beta)
    print("PASS  Mixed gauge flux and cone for m = 2, 3 and beta = 1, 7/4.")
    quadratic(2, 1, broken=True)
    print("PASS  Nonsymmetric shift breaks both flux and cone.")
    cubic()
