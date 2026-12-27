"""R270. Finite ray tests in exact rational arithmetic, with failure controls."""

from fractions import Fraction as Q


def speed(t):
    """t = exp(rapidity). Return velocity and square-root rate."""
    return (t*t-1)/(t*t+1), 2*t/(t*t+1)


def durations(offset, pair, rate):
    T, X = offset
    x, y = pair
    u, v = speed(x)[0], speed(y)[0]
    assert u > v and min(X-v*T, X-u*T) > 0
    return (X-v*T)*rate(x)/(u-v), (X-u*T)*rate(y)/(u-v)


def interval(ab, kernel):
    a, b = ab
    return a*a + b*b - 2*a*b*kernel


def difference(ab, cd):
    a, b = ab
    c, d = cd
    return a*a+b*b-c*c-d*d, 2*(a*b-c*d)


def fit(table):
    """Solve the common linear equations without any ray or offset values."""
    equations = [difference(row[i], row[j]) for row in table
                 for i, j in ((0, 1), (0, 2), (1, 2))]
    a, b = max(equations, key=lambda e: abs(e[1]))
    assert b
    h = a/b
    residual = max(abs(num-h*den) for num, den in equations)
    return h, residual, abs(b)


def local_checks():
    # Each of the three first rays outruns each of the three second rays.
    T, X = 1, 2
    pairs = [(x, y) for x in (Q(5, 4), Q(4, 3), Q(3, 2))
             for y in (Q(3, 4), Q(4, 5), Q(1))]
    for x, y in pairs:
        h = (x/y+y/x)/2
        for rate, kernel, target in (
            (lambda t: speed(t)[1], h, T*T-X*X),
            (lambda t: (X-T*speed(t)[0])*t, h, 0),
            (lambda t: (X-T*speed(t)[0])*t**2, ((x/y)**2+(y/x)**2)/2, 0),
            (lambda t: 1+speed(t)[0]/3, Q(1), (T+Q(X, 3))**2)):
            ab = durations((T, X), (x, y), rate)
            assert interval(ab, kernel) == target
    print("One placement, 3 by 3 rays. Standard rates and three degeneracies checked.")


def chain():
    offsets = [(1, 2), (2, 3), (3, 2)]
    labels = [Q(4, 3)**i for i in (-1, 0, 1, 2)]
    edges = list(zip(labels[1:], labels[:-1]))
    ks = {1-(y/x)**2 for x, y in edges}
    assert ks == {Q(7, 16)}
    readings = [[durations(offset, edge, lambda t: speed(t)[1])
                 for edge in edges] for offset in offsets]
    h, err, den = fit(readings)
    assert h == Q(25, 24) and err == 0
    print("Adjacent edges have K =", min(ks))
    print("Recovered common kernel =", h, "maximum invariance residual =", err)
    for offset, row in zip(offsets, readings):
        T, X = offset
        scores = [interval(ab, h) for ab in row]
        assert scores == [T*T-X*X]*3
        print("Offset", offset, "duration pairs",
              " ".join(f"({a},{b})" for a, b in row), "S =", scores[0])
        extra = durations(offset, (labels[-1], labels[0]), lambda t: speed(t)[1])
        a, b = extra
        extra_h = (a*a + b*b - scores[0])/(2*a*b)
        x, y = labels[-1], labels[0]
        assert extra_h == (x/y + y/x)/2
    print("Outer edge withheld kernel =", extra_h)
    radius = max(max(ab) for row in readings for ab in row)
    tol = Q(1, 10000)
    bound = 4*(2*radius*tol+tol**2)
    assert den > bound
    assert bound*(1+h)/(den-bound) < Q(167, 1000000)
    print("At entry tolerance 0.0001, kernel error below 0.000167")
    # Alter the response to one velocity consistently in all placements.
    changed = [[durations(off, pair, lambda t: speed(t)[1] *
                          (Q(101, 100) if t == labels[1] else 1))
                for pair in edges] for off in offsets]
    _, error, _ = fit(changed)
    assert error > 0
    print(f"One rate inflated by 1 percent. Fitted equation residual {float(error):.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    local_checks()
    chain()
