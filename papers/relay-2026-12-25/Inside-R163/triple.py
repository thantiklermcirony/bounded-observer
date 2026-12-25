"""Three equal-duration swap readings. Exact arithmetic, synthetic inputs only."""
from fractions import Fraction as F
from itertools import product
from math import comb


def fits(p):
    """Equivalent to 2 p1 - 1 <= sqrt(p0 p2) + sqrt((1-p0)(1-p2))."""
    a, b, c = p
    assert all(0 <= x <= 1 for x in p)
    x, y, t = a*c, (1-a)*(1-c), 2*b-1
    r = t*t-x-y
    return t <= 0 or r <= 0 or r*r <= 4*x*y


def region():
    # A polar angle is encoded by the tangent of half that angle.
    angles = [F(i, 16) for i in range(17)]
    grid = [((1-t*t)/(1+t*t), 2*t/(1+t*t)) for t in angles]
    intervals = {(i, j): (x*y-u*v, x*y+u*v)
                 for (i, (x, u)), (j, (y, v)) in product(enumerate(grid), repeat=2)}
    observed = [set(), set(), set()]
    passed = 0
    for i, j, k in product(range(len(grid)), repeat=3):
        p = [grid[h][0]**2 for h in (i, j, k)]
        l, r = intervals[i, j]
        a, b = intervals[j, k]
        ok = fits(p)
        assert ok == (max(l, a) <= min(r, b))
        if ok:
            passed += 1
            for h in range(3):
                observed[h].add(tuple(p[:h]+p[h+1:]))
            assert 1-p[2] <= 3*(1-p[0])+6*(1-p[1])
    assert all(len(o) == len(grid)**2 for o in observed)
    print(len(grid)**3, "triples, exact ring intersection and algebraic test agree.")
    print(passed, "pass. Each two-coordinate projection covers the grid.")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b*f-c*e, c*d-a*f, a*e-b*d


def scale(x, r):
    return tuple(x*t for t in r)


def add(*rows):
    return tuple(map(sum, zip(*rows, strict=True)))


def mul(u, v):
    # Unit quaternion a I - i x.sigma
    a, x = u
    b, y = v
    return a*b-dot(x, y), add(scale(a, y), scale(b, x), cross(x, y))


def trace3(u, v, r):
    # Expectations of U^* V on three consecutive rays, as real and imaginary parts.
    a, x = u
    b, y = mul((a, scale(-1, x)), v)
    assert a*a+dot(x, x) == b*b+dot(y, y) == 1
    out = []
    for _ in range(3):
        assert dot(r, r) == 1
        out.append((b, -dot(y, r)))
        r = add(r, scale(2*a, cross(x, r)), scale(2, cross(x, cross(x, r))))
    return out


def block(n, m):
    # H0 = X + m Z, H1 = Y + m Z. E=n/4, hold time 4 arccos(3/5).
    assert 1+m*m == F(n, 4)**2
    a, b = 1, 0
    for _ in range(n):
        a, b = F(3*a-4*b, 5), F(4*a+3*b, 5)
    t = 4*b/n
    return (a, (t, 0, t*m)), (a, (0, t, t*m))


def models():
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (F(1, 3), F(-2, 3), F(2, 3))]
    left = [trace3(*block(4, 0), r) for r in axes]
    right = [trace3(*block(5, F(3, 4)), r) for r in axes]
    n = 0
    for a, b, i in product(left, right, range(9)):
        # Amplitudes, not probabilities, combine across mass blocks.
        amp = [add(scale(F(i, 8), x), scale(F(8-i, 8), y))
               for x, y in zip(a, b, strict=True)]
        p = [dot(x, x) for x in amp]
        assert fits(p)
        n += 1
    print(n, "two-mass examples pass, including single-block endpoints.")
    for k in range(4, 20):
        c, s = F(k*k-1, k*k+1), F(2*k, k*k+1)
        u = c, (0, s, 0)
        v = mul(u, (0, (0, 0, 1)))
        amp = trace3(u, v, (-s, 0, c))
        p = [dot(x, x) for x in amp]
        assert p == [c*c, c*c, (4*c**3-3*c)**2] and fits(p)
        assert (1-p[2])/(1-p[1]) == (4*c*c-1)**2
    print("16 boundary examples attain the angular bound.")


def counterexample():
    # Columns of U before normalization. First two map e0 to e1 to (e0+e2)/sqrt(2).
    columns = [(0, 1, 0), (1, 0, 1), (1, 0, -1)]
    for i, j in product(range(3), repeat=2):
        assert dot(columns[i], columns[j]) == ((1, 2, 2)[i] if i == j else 0)
    rays = [(1, 0, 0), columns[0], columns[1]]
    p = [F(dot(r, (r[0], r[1], -r[2])), dot(r, r))**2 for r in rays]
    assert p == [1, 1, 0] and not fits(p)
    print("Three-level probabilities:", *p, "rejected.")


def tail(n, indices, numerator, denominator):
    # Integer numerator over denominator ** n.
    return sum(comb(n, k)*numerator**k*(denominator-numerator)**(n-k)
               for k in indices)


def trials():
    early, late = range(7), range(37, 101)
    # On [j/1000, (j+1)/1000] use the lower endpoint for the early
    # binomial rate bound and the upper endpoint for the late one.
    a, j = max((tail(400, early, max(0, k-50), 9000)*tail(100, late, k+1, 1000), k)
               for k in range(505))
    den = 9000**400*1000**100
    assert j == 335 and 1000*a < 8*den
    miss = 200**500-tail(400, early, 1, 200)*tail(100, late, 99, 200)
    assert 1000*miss < 9*200**500

    def up(x, y):
        return "0."+str((10**9*x+y-1)//y).zfill(9)

    print("500 shots. Candidate false rejection at most", up(a, den))
    print("Specified three-level miss at most", up(miss, 200**500))
    print("505 interval bounds. Both printed risks rounded upward.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required.")
    region()
    models()
    counterexample()
    trials()
    print("PASS. Constructed examples and probability bounds only.")
