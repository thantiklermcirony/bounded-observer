"""R547 exact checks. Run with Python 3.11, no third-party packages."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product


# Gaussian integers as (real, imaginary). All divisions wait until reporting.
ONE = (1, 0)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def scale(n, x):
    return n*x[0], n*x[1]


def loops(left, right):
    """Each path is an exponent in C4. Follow each cycle from its maximum."""
    sigma, a = left
    tau, b = right
    n = len(sigma)
    g = [0]*n
    z = [0]*n
    for i, t in enumerate(sigma):
        g[t] = tau[i]
        z[t] = (b[i]-a[i]) % 4
    out = []
    free = set(range(n))
    while free:
        t = max(free)
        exponent = 0
        while t in free:
            free.remove(t)
            exponent += z[t]
            t = g[t]
        out.append(exponent % 4)
    return tuple(out)


def entry(loop_list, values):
    value = ONE
    for i in loop_list:
        value = mul(value, values[i])
    return value


def cyclic_examples():
    # Catalogue ordered history pairs. Group identical comparisons to reuse
    # their values for the three assignments and the three reference traces.
    catalogue = Counter()
    for k in range(1, 4):
        histories = list(product(permutations(range(k)), product(range(4), repeat=k)))
        for a, b in product(histories, repeat=2):
            f, g = loops(a, b), loops(b, a)
            assert g == tuple(-v % 4 for v in f)
            catalogue[f, g] += 1
        print(f"Order {k}    {len(histories)} histories    {len(histories)**2} ordered pairs")
    print(f"All {sum(catalogue.values())} ordered pairs checked per assignment")

    # Coefficients of 4v and 16(v tensor v) in the group basis.
    doubled = [[(0, 1), (2, -1)], [(1, 1), (3, -1)]]
    vector = [((a, b), x*y) for terms in doubled
              for (a, x), (b, y) in product(terms, repeat=2)]
    square = [(a+b, x*y) for (a, x), (b, y) in product(vector, repeat=2)]
    assert len(square) == 64 and sum(x for _, x in square) == 0
    identity = tuple(range(4))
    for n, w in [(0, (4, 4)), (1, (3, 5)), (2, (12, 12))]:
        # w and every assigned value have common scale 4.
        t = (4*n, 0)
        v = (0, 4*(n % 2))
        actual = [t, w, scale(-1, t), scale(-1, w)]
        reference = [t, v, scale(-1, t), scale(-1, v)]
        for f, g in catalogue:
            assert len(f) == len(g)
            assert (entry(f, actual)[0] + entry(g, actual)[0] ==
                    entry(f, reference)[0] + entry(g, reference)[0])
        q = (0, 0)
        for (a, x), (b, y) in product(square, repeat=2):
            f = loops((identity, a), (identity, b))
            q = add(q, scale(x*y, entry(f, actual)))
        u = add(mul(t, t), mul(w, w))
        assert q == scale(16**2 * 4, mul(u, u))
        result = Fraction(q[0], 16**2 * 4**4)
        assert result < 0
        print(f"N={n}    real forms agree through 3    four-slot real witness {result}")


def fall(x, n):
    """Input 2x, output 2^n times the falling factorial F_n(x)."""
    value = ONE
    for j in range(n):
        value = mul(value, add(x, (-2*j, 0)))
    return value


def complementary_signs():
    samples = checks = 0
    for m in range(1, 21):
        for d in product(range(-5, 6), repeat=2):
            # d = 2 delta, l = 2 lambda and u = 2 mu.
            l, u = add((m, 0), d), add((m, 0), scale(-1, d))
            r = fall(l, m+1)
            assert fall(u, m+1) == scale((-1)**(m+1), r)

            def both(j, k):
                return add(mul(fall(l, j), fall(u, k)), mul(fall(u, j), fall(l, k)))

            top = m + (1 if m % 2 else 2)
            p = r if m % 2 else mul(d, r)
            assert both(top, 0) == scale(2, p)
            assert both(top-1, 1) == scale(-2, p)
            h = mul(d, d)
            if m == 1:
                assert both(2, 2) == scale(2, mul(p, p))
            if m == 2:
                assert both(2, 0) == scale(2, h)
                assert both(1, 1) == scale(2, add((4, 0), scale(-1, h)))
            for j in range(m//2+1, m+1):
                a = 2*j - m
                # Clear the denominator before testing, including at roots.
                lhs = mul(both(j, m-j), add(h, (-a*a, 0)))
                rhs = scale(2 * (-1)**(m-j) * (a if m % 2 else 1), p)
                assert lhs == rhs
                checks += 1
            samples += 1
    print(f"m=1..20    {samples} exact weight pairs    {checks} complementary factorizations")


if __name__ == "__main__":
    cyclic_examples()
    complementary_signs()
