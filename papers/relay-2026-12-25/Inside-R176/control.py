"""Exact component checks for Control.md. Run with standard Python 3."""
from fractions import Fraction as F
from itertools import permutations
from random import Random

axes = range(3)
entries = [(i, j) for i in axes for j in axes]
slots = [(i, j) for i in axes for j in axes if i < j]
skew_test = [(i, j) for i in range(6) for j in range(i + 1, 6)]


def matrix(f):
    return tuple(tuple(f(i, j) for j in axes) for i in axes)


def scale(a, x):
    return matrix(lambda i, j: a * x[i][j])


def add(*xs):
    return matrix(lambda i, j: sum(x[i][j] for x in xs))


def neg(x):
    return scale(-1, x)


def tr(x):
    return sum(x[i][i] for i in axes)


def transpose(x):
    return matrix(lambda i, j: x[j][i])


def mul(x, y):
    return matrix(lambda i, j: sum(x[i][k] * y[k][j] for k in axes))


def diag(values):
    return matrix(lambda i, j: values[i] if i == j else 0)


I = diag([1] * 3)
zero = diag([0] * 3)
units = [matrix(lambda i, j: int((i, j) == pair)) for pair in entries]
sym = [units[k] for k in (0, 4, 8)] + [add(units[k], transpose(units[k])) for k in (1, 2, 5)]


def cross(x, y):
    xy = mul(x, y)
    return scale(F(1, 2), add(xy, mul(y, x), scale(-tr(x), y), scale(-tr(y), x),
                               scale(tr(x) * tr(y) - tr(xy), I)))


def det(x):
    return sum(x[0][i] * (x[1][j] * x[2][k] - x[1][k] * x[2][j])
               for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))


def disc(x, y):
    # Recover coefficients a t^3 + b t^2 u + c t u^2 + d u^3.
    a, d = det(x), det(y)
    p, m = det(add(x, y)), det(add(x, neg(y)))
    b, c = (p - m) * F(1, 2) - d, (p + m) * F(1, 2) - a
    return b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d


def rank(columns):
    pivots = {}
    for col in columns:
        v = {i: F(q) for i, q in enumerate(col) if q}
        while v:
            k = min(v)
            a = v[k]
            if k not in pivots:
                pivots[k] = {i: q / a for i, q in v.items()}
                break
            for i, q in pivots[k].items():
                t = v.get(i, 0) - a*q
                if t:
                    v[i] = t
                else:
                    v.pop(i, None)
    return len(pivots)


def operator(g, u, sign=1):
    gu = mul(g, u)
    return add(gu, scale(sign, transpose(gu)))


def closure_column(pure, slot, p, g):
    # B_x (pure) or one of B_y, E_x (mixed), nonzero only on sym[p].
    v = []
    for i, j in (skew_test if pure else [(i, j) for i in range(6) for j in range(6)]):
        a = operator(g, sym[j], -1) if i == p and slot == 0 else zero
        b = operator(g, sym[i], -1) if j == p and (pure or slot == 1) else zero
        v.extend(a[r][c] - b[r][c] for r, c in slots)
    return v


def hessian_column(a, b, e):
    y = [add(operator(b, cross(I, u)), neg(operator(e, cross(a, u)))) for u in sym]
    return [tr(mul(y[i], sym[j])) - tr(mul(y[j], sym[i])) for i, j in skew_test]


def derivative_column(a, u1, u2):
    return [mul(u, add(u1, scale(-a[k][k], u2)))[i][j]
            for i, j, k in permutations(axes) for u in sym]


def main():
    for pure, size, expected in ((True, 54, 45), (False, 108, 87)):
        cols = [closure_column(pure, slot, p, g)
                for slot in range(1 if pure else 2) for p in range(6) for g in units]
        assert len(cols) == size and rank(cols) == expected
        print("Skew closure", "pure" if pure else "mixed", "rank", expected, "of", size)
    for values in ((1, 2, 3), (0, -3, 5), (-2, 1, -4)):
        a = diag(values)
        pairs = [(g, zero) for g in units] + [(zero, g) for g in units]
        assert rank([hessian_column(a, *p) for p in pairs]) == 15
        assert rank([derivative_column(a, *p) for p in pairs]) == 18
        assert not any(hessian_column(a, neg(cross(a, a)), a))
        print("Pencil", values, "Hessian rank 15/18, commutator derivative rank 18/18")

    # Definite member, double generalized eigenvalue and simple third value.
    a = diag([2, 2, -1])
    pairs = [(g, zero) for g in units] + [(zero, g) for g in units]
    assert rank([hessian_column(a, *p) for p in pairs]) == 13
    candidates = [(I, zero), (zero, I)] + [(scale(2, g), g) for g in units[2::3]]
    assert all(not any(hessian_column(a, *p)) for p in candidates)
    assert rank([[q for h in p for row in h for q in row] for p in candidates]) == 5
    assert rank([[operator(g, u)[i][2] for u in sym for i in axes] for g in units]) == 9
    print("Definite pencil (2, 2, -1) Hessian rank 13/18, five kernel directions")
    print("Determination of E by all (EV + VE^T)e3 has rank 9/9")

    rng = Random(176)
    def number():
        return rng.randrange(-4, 5)

    def symmetric():
        a = matrix(lambda i, j: number())
        return add(a, transpose(a))

    def nonzero():
        return rng.choice([-3, -2, -1, 1, 2, 3])

    for _ in range(64):
        w, z, y, dw, dz, dy, du = [symmetric() for _ in range(7)]
        s, r, dr, l, dl = rng.choice([-1, 1]), number(), number(), abs(nonzero()), number()
        a, d = scale(l, w), scale(l, add(z, scale(r, w)))
        da = add(scale(dl, w), scale(l, dw))
        dd = add(scale(dl, add(z, scale(r, w))),
                 scale(l, add(dz, scale(r, dw), scale(dr, w))))
        # x = s C(z)w - r y - translation. Here du varies the translation.
        dx = add(scale(s, add(cross(dz, w), cross(z, dw))),
                 scale(-dr, y), scale(-r, dy), neg(du))
        lhs = add(cross(d, da), neg(cross(a, dd)))
        rhs = scale(l*l, add(scale(s, add(dx, scale(r, dy), du, scale(dr, y))),
                             scale(-dr, cross(w, w)), scale(-2, cross(w, dz))))
        assert lhs == rhs

        c, b = nonzero(), number()
        d = add(scale(r, a), scale(l*c, I))
        x = add(scale(s*c, cross(I, w)), scale(-r, y), scale(-b, I))
        assert disc(a, d) == 64*l**12 * disc(add(x, scale(r, y)), I)
    print("64 exact cofactor derivative identities and 64 cubic discriminant identities")

    # Oriented example W0,U,V with gradients diagonal 1,2,3. a(W0) = 1 + W0 at W0 = 1.
    grad = diag([1, 2, 3])
    a, da = F(2), F(1)
    current = (grad[1][1] * grad[2][2], 0, 0)
    residual = 2 * (1/a) * (-da/a**2) * sum(g*j for g, j in zip(grad[0], current))
    assert residual == -2*da*det(grad)/a**3 == F(-3, 2)
    assert a*residual == -2*da*det(grad)/a**2 == -3
    print("Unit T residual 0, unit S residual", residual, "at the example point")
    print("Unit S constraint rate per volume", a*residual)
    print("Finite identities only. The smooth classification is a written argument.")


if __name__ == "__main__":
    main()

