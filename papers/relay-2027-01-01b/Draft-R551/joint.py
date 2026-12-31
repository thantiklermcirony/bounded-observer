"""Exact rational examples for Compare.md. Python 3.11 standard library."""

from fractions import Fraction as F
from itertools import product


def parameters(m, p):
    assert m >= 2 and 0 <= p <= 1
    c = (m * p - 1) / (m - 1)
    d = p + (1 - p) / (m - 1)**2
    tau = (m - 2) * (1 - p) / (m - 1)
    assert d - c*c == m*m * p * (1 - p) / (m - 1)**2
    assert (1 + (m - 1)*d) / m + tau == 1
    return c, d, tau


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def outer(x):
    return [[a*b for b in x] for a in x]


def scale(a, matrix):
    return [[a*v for v in row] for row in matrix]


def add(*matrices):
    return [[sum(entries) for entries in zip(*rows, strict=True)]
            for rows in zip(*matrices, strict=True)]


def matmul(a, b):
    return [[dot(row, col) for col in zip(*b, strict=True)] for row in a]


def trace(a):
    return sum(row[j] for j, row in enumerate(a))


def channel_example(m, height):
    # Avoid square roots by giving all orbit vectors the same squared norm n.
    # Height None represents the degenerate case p = 1.
    one = [F(1)] * m
    base = [F(j == 0) - F(1, m) for j in range(m)]
    x = one if height is None else [a + height/m for a in base]
    n = dot(x, x)
    p = sum(x)**2 / (m*n)
    c, d, tau = parameters(m, p)
    identity = [[F(i == j) for j in range(m)] for i in range(m)]
    v = [F(1), F(-1)] if m == 2 else [F(1), F(1), F(-2)] + [F(0)]*(m-3)
    reflection = add(identity, scale(-2 / dot(v, v), outer(v)))
    assert matmul(reflection, reflection) == identity
    z = [dot(row, x) for row in reflection]
    orbit = [z[i:] + z[:i] for i in range(m)]
    b = [sum(entries) / (m - 1) for entries in zip(*orbit[1:], strict=True)]
    assert dot(z, b) / n == c and dot(b, b) / n == d
    residuals = [[a-f for a, f in zip(row, b, strict=True)] for row in orbit[1:]]
    residual = scale(1 / (m*n), add(*map(outer, residuals)))
    assert trace(residual) == tau
    target = scale(1 / (m*n), add(*map(outer, orbit)))
    assert target == add(scale(1 / (m*n), outer(z)),
                         scale((m - 1) / (m*n), outer(b)), residual)
    proj = add(scale(F(1, m) if p else 0, outer(one)),
               scale(1 / dot(base, base) if p != 1 else 0, outer(base)))
    assert matmul(proj, proj) == proj
    replacement = scale(1 / tau, residual) if tau else scale(1 / n, outer(z))

    def channel(state):
        kept = matmul(proj, matmul(state, proj))
        return add(matmul(reflection, matmul(kept, reflection)),
                   scale(trace(state) - trace(kept), replacement))

    source = [x[i:] + x[:i] for i in range(m)]
    assert channel(scale(1 / n, outer(x))) == scale(1 / n, outer(z))
    assert channel(scale(1 / (m*n), add(*map(outer, source)))) == target
    return any(dot(z, w) != 0 for w in residuals)


def radical_test(a, b, target):
    """Exact test for sqrt(a) + sqrt(b) >= sqrt(target)."""
    assert min(a, b, target) >= 0
    return a + b >= target or 4*a*b >= (target - a - b)**2


def event_lower(m, p, r, q):
    # q >= L_m(p, r), with the positive part handled before squaring.
    return m*q >= r and radical_test(
        (m - 1)*(m*q - r), m**2 * p*(1 - p)*(1 - r), (m*p - 1)**2 * r)


def best_allocation(r, h, d):
    """Maximize the square-root overlap, using rational capacity ratios."""
    assert sum(r) == sum(h) == 1 and min(*r, *h) >= 0 and 0 < d <= 1
    y = [F(0)] * len(r)
    left = d
    mass = F(1)
    for i in sorted((j for j, a in enumerate(r) if a), key=lambda j: h[j]/r[j]):
        y[i] = min(h[i], left*r[i]/mass)
        left -= y[i]
        mass -= r[i]
    for i, a in enumerate(r):
        if not a:
            y[i] = min(h[i], left)
            left -= y[i]
    assert left == 0 and sum(y) == d and all(0 <= y[i] <= h[i] for i in range(len(r)))
    return y


def binary_grid():
    count = 0
    grid = [F(i, 10) for i in range(11)]
    for m, p, a, b in product((2, 3, 4, 7), grid, grid, grid):
        c, d, _ = parameters(m, p)
        q = (a + (m - 1)*b)/m
        y = best_allocation([a, 1-a], [b, 1-b], d)
        joint = radical_test(a*y[0], (1-a)*y[1], c*c)
        binary = event_lower(m, p, a, q) and event_lower(m, p, 1-a, 1-q)
        assert joint == binary
        count += 1
    return count


def strict_example(m, p, t):
    c, d, _ = parameters(m, p)
    assert c*c <= t*d and t*t*d < c*c
    r = [1-t, t, F(0)]
    h = [F(0), d*t, 1-d*t]
    q = [(a + (m - 1)*b)/m for a, b in zip(r, h, strict=True)]
    for event in product((0, 1), repeat=3):
        a, b = dot(event, r), dot(event, q)
        assert event_lower(m, p, a, b) and event_lower(m, p, 1-a, 1-b)
    y = best_allocation(r, h, d)
    assert y == [0, d*t, d*(1-t)]
    assert dot(r, y) == d*t*t < c*c  # only the middle product is nonzero
    return q


def main():
    heights = [F(0), F(1, 2), F(1), F(2), F(3), None]
    tests = [channel_example(m, a) for m, a in product(range(2, 8), heights)]
    assert any(tests)
    print(f"Exact channels checked: {len(tests)}, including p=0, 1/m, 1")
    print(f"Targets with a residual not orthogonal to z: {sum(tests)}")
    print(f"Binary interval and joint criterion agree on {binary_grid()} cases")
    q = strict_example(2, F(4, 5), F(1, 2))
    assert q == [F(1, 4), F(1, 2), F(1, 4)]
    print("m=2, p=4/5, q=(1/4,1/2,1/4): all 8 events pass")
    print("Joint overlap 1/2 < required 3/5")
    count = 0
    for m, k in product(range(2, 9), range(1, 20)):
        p = F(k, 20)
        if m*p == 1:
            continue
        c, d, _ = parameters(m, p)
        u = c*c/d
        # Strictly between u and sqrt(u) for 0 < u < 1.
        t = 2*u/(1+u)
        strict_example(m, p, t)
        count += 1
    print(f"Three-outcome gaps checked: {count} further cases")
    # A full-support perturbation of the m=2 witness.
    a, b = F(499, 1000), F(2, 1000)
    assert a + a + b == 1
    assert 4*a*b < (F(3, 5)-a)**2 and a < F(3, 5)
    for event in product((0, 1), repeat=3):
        ordinary = dot(event, [a, a, b])
        reassigned = (ordinary + dot(event, [b, a, a]))/2
        assert event_lower(2, F(4, 5), ordinary, reassigned)
    print("Full support: joint overlap (499 + 2 sqrt(998))/1000 < 3/5")


if __name__ == "__main__":
    main()
