"""Exact periodic compatibility test for the scalar and Abelian gauge energy.

Real even finite Fourier series on (R/2pi Z)^3. Each dictionary stores
coefficients of exp(i n.x), so multiplication is unrestricted convolution.
Python 3, standard library only.
"""
from fractions import Fraction as Q

O, X, Y, Z = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)


def neg(n):
    return tuple(-i for i in n)


class Series(dict):
    def __add__(a, b):
        out = Series(a)
        for n, c in b.items():
            out[n] = out.get(n, 0) + c
            if not out[n]:
                del out[n]
        return out

    def __neg__(a):
        return -1*a

    def __sub__(a, b):
        return a + (-b)

    def __rmul__(a, c):
        return Series((n, c*v) for n, v in a.items() if c)

    def __mul__(a, b):
        out = Series()
        for (i, j, k), c in a.items():
            for (r, s, t), d in b.items():
                n = (i+r, j+s, k+t)
                out[n] = out.get(n, 0) + c*d
        return Series((n, c) for n, c in out.items() if c)

    def mean(a):
        return a.get(O, Q(0))


def const(c):
    return Series({O: Q(c)}) if c else Series()


def vec(base, *waves):
    """Vector with constant part base, plus amplitude times cos(n.x)."""
    out = tuple(map(const, base))
    for n, amp in waves:
        assert n != O and len(amp) == len(out)
        cosine = Series({n: Q(1, 2), neg(n): Q(1, 2)})
        out = add(out, tuple(a*cosine for a in amp))
    return out


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), Series())


def cross(a, b):
    return tuple(a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3))


def compatible(z):
    q, k, D, B = z
    for gradient, vectors in [(True, k), (False, (D, B))]:
        for v in vectors:
            for n in set().union(*v):
                c = tuple(f.get(n, 0) for f in v)
                if gradient:
                    if any(cross(n, c)):
                        return False
                elif sum(i*j for i, j in zip(n, c)):
                    return False
    return True


def shear(z):
    # L_01=(1,0), L_23=(0,1), R=-J L, four-form coefficient 2/3.
    q, k, D, B = z
    a, b, c, d = k
    U, V = cross(a, b), cross(c, d)
    linear = (dot(b, B), -dot(a, B), -dot(d, D), dot(c, D))
    cubic = (dot(b, V), -dot(a, V), -dot(d, U), dot(c, U))
    form = (dot(b, V), -dot(a, V), dot(d, U), -dot(c, U))
    r = tuple(p+l+Q(1, 2)*s+Q(2, 3)*t for p, l, s, t in zip(q, linear, cubic, form))
    return (r, k, add(D, U), add(B, V)), (U, V, linear, cubic, form)


def flat(z):
    q, k, D, B = z
    return q + sum(k, ()) + D + B


def momentum(z):
    q, k, D, B = z
    return add(tuple(dot(q, row) for row in zip(*k)), cross(D, B))


def means(v):
    return tuple(f.mean() for f in v)


def anchor(z):
    q, k, D, B = z
    return vec(means(q)), tuple(vec(means(v)) for v in k), vec(means(D)), vec(means(B))


def compare(z):
    a = anchor(z)
    y, pieces = shear(z)
    y0, constants = shear(a)
    assert momentum(y) == momentum(z) and momentum(y0) == momentum(a)
    change = tuple(f.mean()-g.mean() for f, g in zip(momentum(z), momentum(a)))
    u, v = flat(y), flat(y0)
    assert all(f.get(neg(n)) == c for f in u for n, c in f.items())
    residual = tuple(f.mean()-g.mean() for f, g in zip(u, v))
    excess = (dot(u, u).mean()-dot(v, v).mean())/2
    half_var = sum(c*c for f in u for n, c in f.items() if n != O)/2
    if compatible(z):
        assert not any(residual) and excess == half_var > 0
        for p, r in zip(pieces, constants):
            assert means(p) == means(r) and any(means(r)) and p != r
    return change, residual, excess, half_var


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    xy, xyz = (1, 1, 0), (1, 1, 1)
    q = vec((1, -1, 0, 1), (X, (2, 0, 0, 0)))
    k = (vec(X, (X, X)), vec(Y, (Y, Y)), vec(Z, (Z, Z)),
         vec(xyz, (xy, xy), (xyz, xyz)))
    D = vec((2, 3, 1), (X, Y), (xy, (1, -1, 0)))
    B = vec((1, 2, 1), (X, Z), (Y, X))
    z = q, k, D, B
    assert compatible(z)
    dj, err, cost, variance = compare(z)
    assert dj == (Q(3, 2), 0, 0) and cost == variance == Q(9215, 288)
    print("Four scalars, one gauge pair. All", len(err), "primed mean identities exact.")
    print("Cross products, scalar-gauge shifts, half correction and four-form checked.")
    print("Mean momentum minus momentum of means", *dj)
    print("Energy excess", cost, "  Half summed variance", variance)

    bad = q, k, D, add(B, vec(O, (X, X)))
    assert not compatible(bad)
    _, err, _, _ = compare(bad)
    assert err[1] == Q(-1, 2) and sum(bool(x) for x in err) == 1
    print("Longitudinal magnetic wave. Second primed momentum mean error", err[1])

    r = Q(3, 2)
    k_bad = (vec((0, r, 0), (X, Y)), vec((0, 0, r), (X, neg(Z))), vec(O), vec(O))
    bad = vec((0, 0, 0, 0)), k_bad, vec(O), vec(O)
    assert not compatible(bad)
    dj, err, cost, variance = compare(bad)
    assert not any(dj) and err[16] == Q(-1, 2) and cost == Q(-7, 16)
    assert variance == Q(9, 16)
    print("Non-gradient waves. Momentum unchanged. Energy excess", cost,
          "  Half summed variance", variance)
    print("PASS")
