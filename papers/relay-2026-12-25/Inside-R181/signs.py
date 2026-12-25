"""Exact checks for Signs.md. Python 3 standard library, no floating-point input."""
from fractions import Fraction as F
from itertools import combinations, product


def matrix(n, f):
    return tuple(tuple(f(i, j) for j in range(n)) for i in range(n))


def det(A):
    x = [list(r) for r in A]
    d = F(1)
    for i, row in enumerate(x):
        if not row[i]:
            j = next((j for j in range(i+1, len(x)) if x[j][i]), None)
            if j is None:
                return F(0)
            x[j], x[i] = row, x[j]
            row = x[i]
            d = -d
        d *= row[i]
        for q in x[i+1:]:
            a = q[i]/row[i]
            for l in range(i, len(x)):
                q[l] -= a*row[l]
    return d


def projectors(m, flip):
    n = 2*m
    result = {}
    for j in range(m):
        tau = -1 if j == 0 and flip else 1
        for s in (-1, 1):
            v = [F(0)]*n
            v[2*j], v[2*j+1] = F(3, 5), F(4, 5)
            h = 2*((j+1) % m)
            v[h], v[h+1] = -s*tau*F(4, 5), s*tau*F(3, 5)
            assert sum(a*a for a in v) == 2
            result[2*5**j+s] = matrix(n, lambda a,b: v[a]*v[b]/2)
    assert len(result) == n and min(result) > 0
    assert functional(result, lambda l: 1) == matrix(n, lambda a,b: int(a == b))
    return result


def functional(E, f):
    n = len(next(iter(E.values())))
    return matrix(n, lambda i,j: sum(f(l)*P[i][j] for l,P in E.items()))


def switching(J, signs):
    d = {}
    for i in J:
        if i in d:
            continue
        d[i] = 1
        todo = [i]
        while todo:
            j = todo.pop()
            for h in J:
                if not signs[j][h]:
                    continue
                if h not in d:
                    d[h] = signs[j][h]*d[j]
                    todo.append(h)
                elif d[h] != signs[j][h]*d[j]:
                    return False
    return True


def triangle_classes(E):
    # m=3 only. G is complete, fix the star at port 0 to positive signs.
    n = len(E)
    edges = list(combinations(range(1,n), 2))
    tests = set()
    for P in E.values():
        support = [i for i in range(n) if P[i][i]]
        for a,b,c in combinations(support,3):
            tests.add(((a,b),(b,c),(a,c)))
    count = 0
    for s in product((-1,1), repeat=len(edges)):
        signs = dict(zip(edges,s))
        if all(signs.get(a,1)*signs.get(b,1)*signs.get(c,1) == 1
               for a,b,c in tests):
            count += 1
    return count


def gaussian_matrix(E, m, delay):
    # I + 2 Sigma for the first port in each group, u = delay * log(2).
    def entry(i,j):
        return int(i == j) + sum(F(l, 2**(l*abs(i-j)*delay))*P[2*i][2*j]
                                  for l,P in E.items())
    return matrix(m, entry)


def determinant_test(E, R, m, delay):
    A = gaussian_matrix(E, m, delay)
    B = gaussian_matrix(R, m, delay)
    d = 4*(-1)**(m-1)
    for j in range(m):
        d *= A[j][(j+1) % m]
    a, b = det(A), det(B)
    assert a > 0 and b > 0 and a-b == d != 0
    return d


def ring(m):
    n = 2*m
    E, R = projectors(m, False), projectors(m, True)
    assert E.keys() == R.keys()
    def relative(i,j):
        if not any(P[i][j] for P in E.values()):
            return 0
        return -1 if {i//2,j//2} == {0,1} else 1
    S = matrix(n, relative)
    for l,P in E.items():
        assert R[l] == matrix(n, lambda a,b: S[a][b]*P[a][b])
    W, K = (functional(E, lambda x: x**k) for k in (1,2))
    assert len({K[a][a] for a in range(n)}) == n
    for i in range(n):
        for j in range(n):
            assert bool(S[i][j]) == bool(W[i][j]) == bool(K[i][j])
    J = tuple(range(0,n,2))
    cycle = list(zip(J,J[1:]+J[:1]))
    assert not switching(J,S)
    assert all(W[a][b] == -F(12,25) for a,b in cycle)
    assert all(sum(P[a][b] != 0 for a,b in cycle) == 1 for P in E.values())
    assert all(sum(P[a][b] != 0 for P in E.values()) == 2 for a,b in cycle)
    count = 0
    for k in range(1,m):
        for subset in combinations(range(n),k):
            assert switching(subset,S)
            count += 1
    d = determinant_test(E,R,m,0)
    print(f"m={m}, n={n}: {count} nonempty smaller subsets switch, "
          f"cycle fails, det difference at u=0 is {d}")
    if m == 3:
        assert all(S[a][b] for a in range(n) for b in range(n))
        assert triangle_classes(E) == 2
        print("  Frequencies", tuple(sorted(E)), "and exactly 2 classes among 1024 star-fixed signs")
        print("  det difference at u=log(2) is", determinant_test(E,R,m,1))
        assert [W[i][i] for i in J] == [F(q,25) for q in (818,122,610)]
        # Square (6) at M_i = 1, b_i = 1/mu_i, u = 0.
        bound_squared = 4*F(12,25)**6
        for i in J:
            bound_squared /= 27*W[i][i]**2
        assert bound_squared > F(4,10**7)**2
        print("  weak-moment difference > 4e-7 at u=0 for M_i=b_i*mu_i=1")


def partial(m):
    def weight(s):
        return matrix(m,lambda i,j: F(1,2) if i == j else
                      F(s,4) if (i-j)%m in (1,m-1) else F(0))
    B, C = weight(1), weight(-1)
    assert det(B) > 0 and det(C) == 0
    assert det([r[:-1] for r in C[:-1]]) > 0
    S = matrix(m,lambda i,j: 1 if i == j else -int(bool(B[i][j])))
    assert matrix(m,lambda i,j: S[i][j]*B[i][j]) == C
    assert not switching(range(m), S)
    assert all(switching(J,S) for J in combinations(range(m),m-1))
    print(f"partial m={m}, n={2*m-1}: swapped weights of ranks {m} and {m-1}")


def single_port():
    data = []
    for c,s in [(F(3,5),F(4,5)),(F(5,13),F(12,13))]:
        V = ((c,-s),(s,c))
        X = matrix(4, lambda a,b: F(0) if a//2 == b//2 else V[min(a,b)][max(a,b)-2])
        I = matrix(4, lambda i,j: int(i == j))
        assert matrix(4, lambda i,j: sum(X[i][k]*X[k][j] for k in range(4))) == I
        E = {2+t: matrix(4,lambda i,j: (I[i][j]+t*X[i][j])/2) for t in (-1,1)}
        assert all(P[i][i] == F(1,2) for P in E.values() for i in range(4))
        data.append(abs(functional(E,lambda x:x)[0][2]))
    assert data == [F(3,5),F(5,13)]
    print("n=4: single-port weights all 1/2 at 1 and 3, |W_13| differs:", *data)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run without -O so assertions are active.")
    single_port()
    for size in range(3,8):
        ring(size)
    for size in (3,5,7):
        partial(size)
    print("All rational checks passed. Determinants use b_i v_i = 1.")
