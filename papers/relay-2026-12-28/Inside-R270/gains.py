"""Clock calibration using squared readings and hit probabilities alone."""

from fractions import Fraction as F
from math import isqrt


def sqrt_exact(x):
    y = F(isqrt(x.numerator), isqrt(x.denominator))
    assert y*y == x
    return y


def square_z(x, y, k):
    return x*y*(2-k)**2/(1-k)


def row(raw):
    x, y, k = map(F, raw)
    return x, y, sqrt_exact(square_z(x, y, k))


def interval(row, u):
    x, y, z = row
    return u*x+y/u-z


def orientation(row, u):
    if interval(row, u) < 0:
        return "space"
    x, y, _ = row
    return "future" if u*u*x > y else "past"


def ratios(left, right):
    # The examples have nonzero A and rational roots.
    A, B, C = (b-a for a, b in zip(left, right))
    d = sqrt_exact(C*C-4*A*B)
    roots = {(C+sign*d)/(2*A) for sign in (-1, 1)}
    return sorted(r for r in roots if r > 0 and
                  orientation(left, r) == orientation(right, r))


def triple(a, b, c):
    A, B, C = (j-i for i, j in zip(a, b))
    D, E, H = (j-i for i, j in zip(a, c))
    det = A*E-B*D
    assert det
    u, v = (C*E-H*B)/det, (A*H-D*C)/det
    assert u*v == 1 and u > 0
    return u


def sqrt_box(x, base=10**10):
    # Exact rational outward rounding of a nonnegative square root.
    n = isqrt(x.numerator*base**2//x.denominator)
    lo, hi = F(n, base), F(n+1, base)
    assert lo*lo <= x < hi*hi
    return lo, hi


def box(raw, eps=F(1, 10000)):
    x, y, k = map(F, raw)
    assert 0 < k-eps < k+eps < 1
    corners = []
    for i, sign in enumerate((-1, 1)):
        X, Y = x*(1+sign*eps), y*(1+sign*eps)
        z = sqrt_box(square_z(X, Y, k+sign*eps))[i]
        corners.append((X, Y, z))
    return corners


def ratio_box(first, second):
    # X increases, Y decreases. Use monotonicity in all three contrasts.
    (x, y, z), (X, Y, Z) = first
    (a, b, c), (A, B, C) = second
    assert a > X and y > B

    def positive(i, h, l, k):
        return (k+sqrt_box(k*k+4*h*l)[i])/(2*h)

    return positive(0, A-x, y-B, c-Z), positive(1, a-X, Y-b, C-z)


def interval_box(observations, limits):
    (x, y, z), (X, Y, Z) = observations
    lo, hi = limits
    return lo*x+y/hi-Z, hi*X+Y/lo-z


def display(bounds):
    return "[%.7f, %.7f]" % tuple(map(float, bounds))


def examples():
    raw = {
        "A": (12, 27, F(8, 9)),
        "B": (F(80, 3), 192, F(4, 5)),
        "C": (20, 81, F(4, 5)),
        "D": (36, 45, F(4, 5)),
        "E": (48, 144, F(2, 3)),
    }
    records = {name: row(d) for name, d in raw.items()}
    for key, expected in [("AB", F(15, 2)), ("AC", F(9, 2)),
                          ("AE", F(13, 6)), ("CD", None)]:
        left, right = (records[k] for k in key)
        answer = ratios(left, right)
        assert answer == [F(3, 2)]+([expected] if expected else [])
        for u in answer:
            T = interval(left, u)
            assert T == interval(right, u)
            print(f"{key}  ratio {str(u):>5s}  scaled interval {str(T):>8s}  "
                  f"{orientation(left, u)}")
    u = triple(*(records[k] for k in "ABC"))
    assert u == F(3, 2)
    assert all(interval(r, u) == -24 for r in records.values())
    print("ABC gives ratio", u, "and all five rows give scaled interval -24")

    br = ratio_box(box(raw["C"]), box(raw["D"]))
    base = interval_box(box(raw["C"]), br)
    ok = interval_box(box(raw["A"]), br)
    bad = interval_box(box((12, 27, F(9, 10))), br)
    assert br[0] < u < br[1]
    assert max(base[0], ok[0]) < -24 < min(base[1], ok[1])
    assert bad[1] < base[0]
    print("Relative X,Y error and absolute K error 0.0001")
    print("CD ratio", display(br))
    print("T from C", display(base))
    print("T from A", display(ok))
    print("T from altered A", display(bad), "disjoint")

    # Independently addressable copies, two distinct sources, one gain per species.
    same = [(12, 12, F(8, 9)), (45, 81, F(4, 5)), (225, 125, F(4, 5))]
    T = [interval(row(r), F(1)) for r in same]
    gains = [sqrt_exact(v/T[0]) for v in T]
    assert gains == [1, F(3, 2), F(5, 2)]
    print("Same-gain copies, relative gains", *gains)
    ref = row((16, 4, F(3, 4)))
    assert interval(ref, F(1)) == 0 and orientation(ref, F(1)) == "future"
    path = [F(1)]
    for x, y, k in [(16, 9, F(3, 4)), (81, 25, F(8, 9))]:
        u = sqrt_exact(F(y, x)/(1-k))
        assert interval(row((x, y, k)), u) == 0
        path.append(path[-1]*u)
    assert path == gains
    print("Null reference and two mixed edges, relative gains", *path)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    examples()
