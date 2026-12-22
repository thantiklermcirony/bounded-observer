"""Exact finite checks for Fields.md. Python standard library only."""
from fractions import Fraction as F
from itertools import combinations, product

pairs = list(combinations(range(3), 2))
directions = [tuple(int(i == k) for i in range(3)) for k in range(3)]
directions += [tuple(int(a == i or a == j) for a in range(3)) for i, j in pairs]


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    j = 0
    for i in range(len(a[0])):
        k = next((k for k in range(j, len(a)) if a[k][i]), None)
        if k is None:
            continue
        a[j], a[k] = a[k], a[j]
        a[j] = [x/a[j][i] for x in a[j]]
        for k in range(j+1, len(a)):
            a[k] = [x-a[k][i]*y for x, y in zip(a[k], a[j])]
        j += 1
    return j


def covariance():
    # A rational example of the reflection dilation, using an orthogonal
    # Householder matrix and Pythagorean triples to avoid roundoff.
    n = 10

    def mat(f, size=n):
        return [[f(i, j) for j in range(size)] for i in range(size)]

    def multiply(a, b):
        return mat(lambda i, j: sum(a[i][l]*b[l][j] for l in range(len(a))), len(a))

    norm = sum(i*i for i in range(1, n+1))
    u = mat(lambda i, j: F(i == j)-F(2*(i+1)*(j+1), norm))
    assert multiply(u, u) == mat(lambda i, j: int(i == j))
    c = [F(3, 5), F(-5, 13)]*5
    s = [F(4, 5), F(12, 13)]*5

    def rotate(d):
        return mat(lambda i, j: sum(u[i][k]*d[k]*u[k][j] for k in range(n)))

    B, D = rotate(c), rotate(s)
    S = mat(lambda i, j: (D if (i < n) != (j < n) else B)[i % n][j % n] *
            (-1 if min(i, j) >= n else 1), 2*n)
    assert S == list(map(list, zip(*S)))
    assert multiply(S, S) == mat(lambda i, j: int(i == j), 2*n)
    # Sigma J Sigma = J/4 for the pure covariance [I S; S 5I/4].
    size = 2*n

    def sigma(i, j):
        if (i < size) != (j < size):
            return S[i % size][j % size]
        return (i == j)*(F(1) if i < size else F(5, 4))

    C = mat(sigma, 2*size)
    J = mat(lambda i, j: int(j-i == size)-int(i-j == size), 2*size)
    assert multiply(multiply(C, J), C) == [[F(x, 4) for x in row] for row in J]
    print("20 canonical modes: reflection, fixed marginals and purity pass")


def torus():
    for m, xi, L, expected in [
            (0, 0, 1, 6), (0, F(1, 6), 1, 5), (1, F(1, 6), 1, 6),
            (1, F(7, 36), 1, 5), (1, F(7, 36), 2, 6)]:
        rows = []
        for i, j in pairs:
            for sign in (1, -1):
                k = [0]*3
                k[i], k[j] = L, sign*L
                w2 = sum(t*t for t in k)+m*m
                row = [t*t-(1-4*xi)*w2 for t in k]+[k[u]*k[v] for u, v in pairs]
                assert sum(row[:3]) == (12*xi-2)*2*L*L+(12*xi-3)*m*m
                rows.append(row)
        assert rank(rows) == expected
        print("Torus m,xi,L =", m, xi, L, "stress-rate rank", expected)


def angle(L, u):
    return F(sum(l*v*v for l, v in zip(L[:3], u)) +
             2*sum(l*u[i]*u[j] for l, (i, j) in zip(L[3:], pairs)), sum(v*v for v in u))


def directions_test():
    for L in [[12, 0, 0, 0, 0, 0], [3, -1, 11, 5, -2, 8], [9, 9, 9, 0, 0, 0]]:
        xi, tr = F(0), sum(L[:3])
        # Unknown direction-independent offset must cancel.
        b = [angle(L, u)/24+F(19, 37) for u in directions]
        slope = (xi-F(1, 6))*tr/4
        recovered_trace = 4*slope/(xi-F(1, 6))
        mean = sum(b[:3])/3
        diag = [24*(t-mean)+recovered_trace/3 for t in b[:3]]
        off = [24*(v-(b[i]+b[j])/2) for v, (i, j) in zip(b[3:], pairs)]
        assert diag+off == L
        if L[0] == 12:
            assert b[0]-b[1] == F(1, 2)
    print("Three full reconstructions pass, echo angular contrast 1/2")


def symbols():
    # Flat spatially homogeneous linearization h = I + eps*L*t^j/j!,
    # b = rho + eps*F(t). Solve 2rho F = i F' + delta a + i rho delta Theta
    # for polynomial F by backward substitution on its derivatives at zero.
    L = [3, -1, 11, 5, -2, 8]
    tr = sum(L[:3])
    rho = F(7, 3)
    for u in directions:
        ell = angle(L, u)
        for xi in (F(0), F(1, 6), F(1, 4)):
            for j in range(1, 13):
                real, imag = F(0), F(0)
                for d in reversed(range(j+1)):
                    a = -rho*rho*ell*(d == j) + xi*tr*(d == j-2)
                    theta = F(tr, 2)*(d == j-1)
                    real, imag = (a-imag)/(2*rho), (real+rho*theta)/(2*rho)
                if j == 1:
                    assert (real, imag) == (0, (tr-ell)/4)
                    continue
                val = ((xi-F(1, 4))*tr+ell/4)/(2*rho)**(j-1)
                assert (real, imag) == [(val, 0), (0, val), (-val, 0), (0, -val)][(j-2) % 4]
    print("Homogeneous linearized Riccati recursion passes through metric derivative 12")


def first_derivatives():
    # For each elementary symmetric pair and derivative direction verify
    # inversion and the equivalence of trace-free Hessian and conservation.
    indices = range(4)
    sign = [-1, 1, 1, 1]
    for a, i, j in product(indices, repeat=3):
        if i > j:
            continue

        def D(b, k, l):
            return F((b == a) and sorted((k, l)) == [i, j])

        def B(b, k, l):
            return (D(b, k, l) + D(k, b, l) - D(l, b, k))/2

        for b, k, l in product(indices, repeat=3):
            assert B(b, k, l) == B(k, b, l)
            assert B(b, k, l) + B(b, l, k) == D(b, k, l)
        for b in indices:
            assert sum(sign[k]*(B(k, k, b)-D(k, k, b)+D(b, k, k)/2) for k in indices) == 0
    print("40 derivative components: Hessian inversion and conservation pass")


def homogeneous_pairs():
    # Representative finite target blocks, rescaling the normalization r.
    # The existence proof treats arbitrary finite reference subtractions.
    r, N = F(1, 8), 20
    Z, Z0 = F(15000), F(0)
    for n in range(6):
        x, y = F(3750-n), F((n-2)*10001)
        a1, a2 = x/(2*r*N*N), x/(8*r*N*N)
        for lam in (F(0), F(10**4)):
            c1, c2 = y/(2*r*N*N)+lam, -lam/4
            b1, b2 = (F(1, 4)+c1*c1)/a1, (F(1, 4)+c2*c2)/a2
            assert a1*b1-c1*c1 == a2*b2-c2*c2 == F(1, 4)
            assert r*N*N*(a1+4*a2) == x
            assert 2*r*N*N*(c1+4*c2) == y
            z = r*(b1+b2)
            if not lam:
                assert z == (5*r*r*N*N+y*y/(N*N))/(2*x)
                Z0 += z
            else:
                assert z > Z
    assert Z0 < Z
    print("12 homogeneous pairs: all determinants, spatial entries, rates and normal bracket pass")


def higher_orders():
    # Limiting signs of the two-frequency second derivative adjustment.
    for delta, sign in [(F(1, 100), 1), (F(1, 10), -1)]:
        a, b = 1-delta, delta
        d, e = F(2, 9)-2*delta, F(4, 9)+2*delta
        assert min(a, b, d, e) > 0 and d+e == F(2, 3)
        assert d-2*a+4*(e-2*b) == 0
        assert sign*(a*d-4*b*e) > 0
    print("Second derivative: positive limiting blocks and opposite endpoint signs pass")

    # Check the regular limiting systems (6) by exact interpolation.
    # Node totals produce the even rows. Opposite changes within a node
    # produce the odd rows, dropping each nonzero sqrt(B_i/A_i) factor.
    for m in range(1, 25):
        p = m//2
        frequencies = [F(1, 100)] + list(map(F, range(1, p+1)))
        s = [t*t for t in frequencies]
        D = []
        for x in s:
            v = F(-1, 2)
            for y in s:
                if x != y:
                    v *= y/(y-x)
            D.append(v)
        A = [F(5, 16)]+[F(1, 16*p)]*p if p else [F(3, 8)]
        B = [2*a+d for a, d in zip(A, D)]
        assert min(A+B) > 0 and sum(A) == F(3, 8) and sum(B) == F(1, 4)
        assert all(sum(x**j*d for x, d in zip(s, D)) == 0 for j in range(1, p+1))
        even = [[F(1)]*len(s)+[F(0)]*len(s), [F(0)]*len(s)+[F(1)]*len(s)]
        even += [[-2*x**j for x in s]+[x**j for x in s] for j in range(1, p+1)]
        odd = [[t**(2*j+1) for t in frequencies] for j in range((m+1)//2)]
        assert rank(even) == p+2 and rank(odd) == (m+1)//2
        assert len(even)+len(odd) == m+2
    print("Orders 1 through 24: positive limiting data, moments and full Jacobian ranks pass")


def infinite_step():
    # Exact preservation of the determinant in the two §10 updates.
    a, b, c = F(2, 3), F(7, 4), F(-1, 5)
    det = a*b-c*c
    assert det > 0
    for scale in [F(1, 3), F(4, 5), F(5, 4), F(3)]:
        eta = scale-1
        assert a*scale*(b/scale)-c*c == det
        assert a*(b+2*eta*c+eta*eta*a)-(c+eta*a)**2 == det
    # Linear moment ODE in scaled time, dividing out the common factor a_*.
    # The even and odd perturbations have disjoint orders of nonzero response.
    for parity, (a, b, c) in enumerate([(1, -2, 0), (0, 0, 1)]):
        for j in range(65):
            want = (1+parity)*(-8)**(j//2) if j % 2 == parity else 0
            assert a == want
            a, b, c = 2*c, -4*c, b-2*a
    print("All-order step: two determinant identities and limiting responses through 64 pass")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    covariance()
    torus()
    directions_test()
    symbols()
    first_derivatives()
    homogeneous_pairs()
    higher_orders()
    infinite_step()
