"""R95. Exact ranks for two-register couplings. Python + SymPy."""
from itertools import combinations, combinations_with_replacement
from sympy import I, Matrix, Rational, diag, eye, zeros

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def unit(d, a, b):
    x = zeros(d)
    x[a, b] = 1
    return x


def ambient(d):
    b = [unit(d, a, j)-unit(d, j, a) for a, j in combinations(range(d), 2)]
    if d == 3:
        b += [I*(unit(d, a, j)+unit(d, j, a)) for a, j in combinations(range(d), 2)]
        b += [I*diag(1, -1, 0), I*diag(1, 1, -2)]
    return b


def coords(b, fn):
    # Skew generators, real coordinates. Verify closure exactly.
    mat = Matrix.hstack(*(x.reshape(x.rows**2, 1) for x in b))
    images = Matrix.hstack(*(fn(x).reshape(x.rows**2, 1) for x in b))
    r = (mat.H*mat).inv()*mat.H*images
    assert mat*r == images and all(q.is_real for q in r)
    return r


def invariants(b, reflection=None):
    n = len(b)
    adj = [coords(b, lambda t: x*t-t*x) for x in b]
    R = coords(b, lambda t: reflection*t*reflection.T) if reflection is not None else None
    columns = []
    for i, j in combinations_with_replacement(range(n), 2):
        # Coefficients of a symmetric operator tensor, not of a quadratic form.
        c = unit(n, i, j)
        if i != j:
            c += c.T
        terms = [a*c+c*a.T for a in adj]
        if R is not None:
            terms.append(R*c*R.T-c)
        columns.append(Matrix.vstack(*(v.reshape(n*n, 1) for v in terms)))
    return Matrix.hstack(*columns)


def gram(b):
    d = b[0].rows
    return Matrix(len(b), len(b), lambda i,j: -(b[i]*b[j]).trace()/d)


def tensor(c):
    assert c == c.T
    return Matrix([c[i, j] for i, j in combinations_with_replacement(range(c.rows), 2)])


def hodge():
    pairs = list(combinations(range(4), 2))
    star = zeros(6)
    for j, p in enumerate(pairs):
        q = tuple(i for i in range(4) if i not in p)
        perm = p+q
        star[pairs.index(q), j] = (-1)**sum(perm[x] > perm[y] for x, y in pairs)
    assert star == star.T and star*star == eye(6)
    return star


def check(d):
    b = ambient(d)
    n = len(b)
    g = gram(b)
    c = g.inv()
    F = diag(-1, -1, 1) if d == 3 else zeros(2).row_join(-eye(2)).col_join(eye(2).row_join(zeros(2)))
    y = (eye(n)+coords(b, lambda x: F*x*F.T))/2
    assert y*y == y and y.T*g == g*y and y.rank() == 4
    assert y*c == c*y.T == y*c*y.T
    kept = [sum((col[i]*b[i] for i in range(n)), zeros(d)) for col in y.columnspace()]
    assert all(x*F == F*x for x in kept)
    k = Matrix.hstack(*(x.reshape(d*d, 1) for x in kept))
    assert k.rank() == 4
    smaller = invariants(kept)
    assert smaller.cols == 10 and smaller.rank() == 8
    ops = invariants(b)
    assert ops*tensor(c) == zeros(ops.rows, 1)
    assert ops.cols-ops.rank() == (1 if d == 3 else 2)
    print('U(3)' if d == 3 else 'SO(4)', 'unknowns rank nullity', ops.cols, ops.rank(), ops.cols-ops.rank())
    print('twirl rank', y.rank(), 'retained connected symmetry alone: unknowns rank nullity 10 8 2')
    if d == 4:
        R = diag(-1, 1, 1, 1)
        full = invariants(b, R)
        assert full.rank() == 20 and full*tensor(c) == zeros(full.rows, 1)
        star = hodge()
        assert ops*tensor(star*c) == zeros(ops.rows, 1)
        assert full*tensor(star*c) != zeros(full.rows, 1)
        assert star*y == y*star
        # Oriented pairs are 12,13,14,23,24,34 in one-based notation.
        central = Matrix([0, -1, 0, 0, -1, 0])
        assert sum((central[i]*b[i] for i in range(n)), zeros(d)) == F
        assert star*central == -central and y*central == central
        p = central*central.T*g/(central.T*g*central)[0]
        assert y*(3*eye(6)+star)*y == 2*p+4*(y-p)
        assert (y-p).rank() == 3
        print('O(4) unknowns rank nullity', full.cols, full.rank(), full.cols-full.rank())
        print('J=3, K=1 retained central and split strengths 2,4. Gap ratio', Rational(3*2, 2*4))


if __name__ == '__main__':
    check(3)
    check(4)
    print('PASS exact ranks, inverse trace tensors, independent twirl, Hodge deformation')
