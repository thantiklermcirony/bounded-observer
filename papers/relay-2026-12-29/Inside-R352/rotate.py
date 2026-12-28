"""R352. Integer Lie-rank checks on ambient real coordinates. Standard library."""
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions required.")

def primitive(x):
    d = gcd(*x)
    if not d:
        return None
    if next(a for a in x if a) < 0:
        d = -d
    return tuple(a//d for a in x)

def insert(pivots, row):
    # Fraction-free elimination with primitive integer representatives.
    x = primitive(row)
    while x is not None:
        p = next(i for i, a in enumerate(x) if a)
        if p not in pivots:
            pivots[p] = x
            return x
        y = pivots[p]
        x = primitive([y[p]*a-x[p]*b for a, b in zip(x, y)])
    return None

def rank(rows):
    pivots = {}
    for row in rows:
        insert(pivots, row)
    return len(pivots)

def skew(n, entries):
    M = [[0]*n for _ in range(n)]
    for i, j, a in entries:
        assert i < j
        M[i][j] = a
        M[j][i] = -a
    return M

def lift(D, factors):
    m = len(D)
    return skew(m+len(D[0]), ((i, m+j, factors[i]*x)
               for i, row in enumerate(D) for j, x in enumerate(row)))

def lie_rank(gates):
    n = len(gates[0])
    pairs = tuple(combinations(range(n), 2))
    pivots, queue = {}, []
    def add(row):
        x = insert(pivots, row)
        if x is not None:
            queue.append(skew(n, ((i, j, v) for (i, j), v in zip(pairs, x))))
    for S in gates:
        add([S[i][j] for i, j in pairs])
    start = len(queue)
    k = 0
    while k < len(queue):
        X = queue[k]
        k += 1
        for S in gates:
            # Both are skew, hence [S,X]_ij = sum_l (X_il S_jl - S_il X_jl).
            add([sum(X[i][l]*S[j][l]-S[i][l]*X[j][l] for l in range(n))
                 for i, j in pairs])
    return start, len(queue)

def check(name, edges, expected, twist=False, global_only=False):
    m, v = len(edges), max(max(e) for e in edges)+1
    D = [[int(j == a)-int(j == b) for j in range(v)] for a, b in edges]
    if twist:
        D[-1][edges[-1][1]] *= -1
    r = rank(D)
    n = r+m
    # Unloaded row amplitudes 1,2,3,... and each single control doubles its row.
    weights = list(range(1, m+1))
    actual = [lift(D, weights)]
    if global_only:
        actual.append(lift(D, [2*w for w in weights]))
    else:
        for i in range(m):
            actual.append(lift(D, [w*(2 if i == j else 1)
                                    for j, w in enumerate(weights)]))
    start, dimension = lie_rank(actual)
    full = n*(n-1)//2
    assert (start, dimension) == (1 if global_only else m, expected)
    assert (dimension == full) == (not global_only and name != "disconnected")
    print(f"{name:17s}{m:3d}{r:3d}{n:3d}{start:8d}{dimension:6d}{full:8d}")

def check_casimir(n):
    # Check sum J X J = transpose(X) - tr(X) I on every matrix unit X.
    J = [skew(n, [(p, q, 1)]) for p, q in combinations(range(n), 2)]
    for i in range(n):
        for j in range(n):
            for a in range(n):
                for b in range(n):
                    lhs = sum(S[a][i]*S[j][b] for S in J)
                    assert lhs == int(a == j and b == i) - int(i == j and a == b)

if __name__ == '__main__':
    path = [(0, 1), (1, 2)]
    triangle = path + [(2, 0)]
    square = path + [(2, 3), (3, 0)]
    print("Ambient integer generators. r = row rank, n = m+r.")
    print("case               m  r  n   start   Lie   so(n)")
    check("path 2", path, 6)
    check("path 3", path + [(2, 3)], 15)
    check("star", [(0, 1), (0, 2), (0, 3)], 15)
    check("triangle", triangle, 10)
    check("square", square, 21)
    check("complete 4", list(combinations(range(4), 2)), 36)
    check("square pi twist", square, 28, twist=True)
    check("disconnected", [(0, 1), (2, 3)], 2)
    check("triangle global", triangle, 1, global_only=True)
    for n in range(3, 10):
        check_casimir(n)
    print("Matrix-unit identity checked exactly for n=3 through 9.")
    print("Lie ranks and algebra only. No wait schedule synthesized.")
