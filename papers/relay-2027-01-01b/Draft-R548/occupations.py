"""R548 finite-group checks, Python 3.11 standard library, exact arithmetic."""

from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import comb, factorial, prod


def falling(n, k):
    return comb(n, k) * factorial(k)


def compositions(total, width):
    if width == 1:
        yield (total,)
    else:
        for a in range(total + 1):
            for tail in compositions(total - a, width - 1):
                yield (a,) + tail


@lru_cache(None)
def signed_insert(s, a, b):
    """Actual permutations on one a followed by s copies of b."""
    result = 0
    for g in permutations(range(1 + s)):
        free = set(range(1 + s))
        sign_weight = 1
        while free:
            start = max(free)
            sign_weight *= a if start == 0 else b
            t = start
            free.remove(t)
            t = g[t]
            while t != start:
                free.remove(t)
                sign_weight *= -1
                t = g[t]
        result += sign_weight
    assert result == (a - s) * falling(b, s)
    return result


def unequal_counts():
    # Coordinates 0 and 1 belong to the same block. A third is external.
    targets = checks = 0
    for d in range(2, 8):
        points = list(compositions(d, 3))
        for n in points:
            if n[0] >= n[1]:
                continue
            v = list(n)
            c = 0 if n[0] > 0 else (1 if n[1] >= 2 else 2)
            v[c] -= 1
            assert min(v) >= 0 and v[0] + 1 <= v[1]
            targets += 1
            for a, b, z in points:
                value = (signed_insert(v[1], a, b)
                         * falling(a, v[0]) * falling(z, v[2]))
                assert value <= 0
                if (a, b, z) == n:
                    assert value < 0
                checks += 1
    print(f"Unequal occupations    {targets} strict witnesses    {checks} atom comparisons")


def deletion():
    checks = 0
    for d in range(2, 21):
        # Scale the signed masses by 4d. Deletion numerators scale by 4d*d.
        pi = [0] * (d + 1)
        pi[0] = pi[d] = -1
        pi[1] += 2*d+1
        pi[d-1] += 2*d+1
        nu = [(d-j)*pi[j] + (j+1)*pi[j+1] for j in range(d)]
        assert min(nu) >= 0 and sum(nu) == 4*d*d

        def moment(masses, a, b):
            m = len(masses)-1
            return sum(weight * falling(i, a) * falling(m-i, b)
                       for i, weight in enumerate(masses))

        for a in range(d):
            for b in range(d-a):
                lhs = (d-a-b)*moment(pi, a, b)
                assert lhs == moment(nu, a, b) >= 0
                checks += 1
        q = Fraction(factorial(d)*moment(pi, d, 0), 4*d)
        assert q == -Fraction(factorial(d)**2, 4*d)
        if d in (2, 3, 4, 5):
            print(f"d={d}    first failing signed quadratic value {q}")
    print(f"Deletion    dimensions 2..20    {checks} nonnegative lower-order coefficients")


def grid(m):
    """Centered individual powers, including simultaneous conjugation."""
    d = sum(m)
    cutoff = d - d % 2
    points = list(product(*(range(v+1) for v in m)))
    reflection = lambda n: tuple(v-t for v, t in zip(m, n))
    orbits = sum(n <= reflection(n) for n in points)
    assert orbits == (prod(v+1 for v in m) + int(all(v % 2 == 0 for v in m))) // 2
    assert orbits <= 2**(d-1)
    orders = [b for b in points if sum(b) % 2 == 0]
    assert len(orders) == orbits and max(map(sum, orders)) == cutoff
    q = {}
    for n in points:
        value = prod((-1)**t * comb(v, t) for t, v in zip(n, m))
        if d % 2:
            value *= 2*n[0] - m[0]
        q[n] = value
    assert all(q[n] == q[reflection(n)] for n in points)
    assert sum(q.values()) == 0 and min(q.values()) < 0
    other = {n: q[n]-min(q.values()) for n in points}
    assert sum(other[n] > 0 and n <= reflection(n) for n in points) < orbits
    highest = False
    for b in orders:
        value = sum(q[n] * prod((2*t-v)**k for t, v, k in zip(n, m, b)) for n in points)
        if sum(b) < cutoff:
            assert value == 0
        elif value:
            highest = True
    assert highest
    print(f"Grid {m}    orbits {orbits}    first distinguishing size {cutoff}")


def sparse():
    tests = 0
    for d in range(2, 26):
        for r in range(1, 10):
            nodes = sorted({(2*n-d)**2 for n in range(d+1)})[:2*r]
            ell = len(nodes)
            weights = [Fraction(1, prod(u-v for v in nodes if v != u)) for u in nodes]
            assert max(sum(sign*w > 0 for w in weights) for sign in (-1, 1)) <= r
            assert 2*(ell-1) == min(d-d%2, 4*r-2)
            for h in range(ell):
                assert sum(w*u**h for w, u in zip(weights, nodes)) == int(h == ell-1)
            tests += 1
    print(f"Sparse C4    {tests} sharp examples across dimensions 2..25 and support caps 1..9")


if __name__ == "__main__":
    unequal_counts()
    deletion()
    for sizes in ((2,), (5,), (2, 3), (1, 1, 1, 1), (2, 2, 2), (3, 4, 2)):
        grid(sizes)
    sparse()
