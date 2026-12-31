"""Exact examples and prospective tails for the one-loop loophole. No trial data."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb, prod


def bags(n, hi):
    return [b for m in range(hi+1) for b in combinations_with_replacement(range(n), m)]


def rev(n, b):
    return tuple((-j) % n for j in b)


def score(n, d, plus, scaled=True):
    """Trace model with plus copies of the generator and d-plus of its inverse."""
    assert n in (3, 4)

    def mul(u, v):
        a, b = u
        c, e = v
        return a*c-b*e, a*e+b*c-(4-n)*b*e  # z^2 = -1 - (4-n) z

    def power(j):
        a = (1, 0)
        for _ in range(j % n):
            a = mul(a, (0, 1))
        return a

    trace = []
    for j in range(n):
        trace.append(tuple(plus*a+(d-plus)*b for a, b in zip(power(j), power(-j))))

    @lru_cache(None)
    def s(bag):
        z = (1, 0)
        for j in bag:
            z = mul(z, trace[j])
        a, b = z
        return F(2*a-(4-n)*b, 2*(d**len(bag) if scaled else 1))

    return s


def mixture(n, d, weight, scaled=True):
    first = score(n, d, d, scaled)
    second = score(n, d, d//2, scaled)

    @lru_cache(None)
    def s(b):
        return weight*first(b)+(1-weight)*second(b)

    return s


def gap(n, s, x, y):
    return (s(x+y)+s(x+rev(n, y)))/2-s(x)*s(y)


def example(n, d, weight):
    s = mixture(n, d, weight)
    a = (1, 1)
    z = gap(n, s, a, a)
    b = bags(n, 5)
    assert all(gap(n, s, x, (g,)) == 0 for x in b for g in range(n))
    assert all(s(x) == s(rev(n, x)) for x in b)
    pairs = [x for x in b if len(x) == 2]
    first = score(n, d, d)
    second = score(n, d, d//2)
    for x in b:
        for y in pairs:
            assert gap(n, s, x, y) == weight*(1-weight)*(first(x)-second(x))*(first(y)-second(y))
    assert max(abs(gap(n, s, x, y)) for x in pairs for y in pairs) == z
    print(f"C{n}, d={d}, weight={weight}: pair {s(a)}, same {s(a+a)},"
          f" reversed {s(a+rev(n,a))}, gap {z}, unscaled gap {z*d**4}")
    return z


def exchanged(n, p, q):
    """Actual cycle bags, with permutation conventions as in the Lean source."""
    sigma, a = p
    tau, b = q
    k = len(sigma)
    inv = [sigma.index(j) for j in range(k)]
    step = [tau[inv[j]] for j in range(k)]
    labels = [(b[inv[j]]-a[inv[j]]) % n for j in range(k)]
    left = set(range(k))
    out = []
    while left:
        j, total = max(left), 0
        while j in left:
            left.remove(j)
            total = (total+labels[j]) % n
            j = step[j]
        out.append(total)
    return tuple(sorted(out))


def jump_matrix(n, s, histories):
    return [[s(exchanged(n, p, q)) for q in histories] for p in histories]


def psd_rank(matrix):
    """Exact symmetric elimination. A zero diagonal must have a zero row."""
    a = [row[:] for row in matrix]
    assert a == [list(row) for row in zip(*a)]
    rank = 0
    for i, row in enumerate(a):
        assert row[i] >= 0
        if row[i] == 0:
            assert not any(row[i:])
            continue
        rank += 1
        for j in range(i+1, len(a)):
            ratio = a[j][i]/row[i]
            for k in range(i+1, len(a)):
                a[j][k] -= ratio*row[k]
    return rank


def unsigned_checks():
    for n in (3, 4):
        histories = list(product(permutations(range(2)), product(range(n), repeat=2)))
        a = jump_matrix(n, mixture(n, 2, F(1, 2), False), histories)
        print(f"C{n}, all {len(a)} two-traveller histories, exact PSD rank {psd_rank(a)}")
    s = mixture(4, 4, F(1, 4), False)
    t = score(4, 4, 3, False)
    early = bags(4, 3)
    assert all(s(x) == t(x) for x in early)
    assert s((1,)*4) == 64 and t((1,)*4) == 16
    print(f"C4, d=4: all {len(early)} bags through size three match, four copies give 64 vs 16")


def skew(b):
    # C4 written additively. The extra term changes sign under total reversal.
    sign = prod(1 if j in (0, 1) else -1 for j in b)
    odd = sum(j % 2 for j in b)
    return F(sign)*((1, 0, -1, 0)[odd % 4]+int(odd == 3))


def zero_skew(b):
    return F(not b)+F(len(b) == 3)*prod((0, 1, -1)[j] for j in b)


def asymmetric_checks():
    for n, s, baseline in [(3, zero_skew, lambda b: F(not b)), (4, skew, score(4, 1, 1))]:
        two = (1, 1)
        examples = bags(n, 7)
        for x in examples:
            assert abs(s(x)) <= 1 and s(x)+s(rev(n, x)) == 2*baseline(x)
            for g in range(n):
                assert gap(n, s, x, (g,)) == 0
            if len(x) == 2:
                assert gap(n, s, x, x) == 0
        assert gap(n, s, (1,), two) == 1
        print(f"C{n}, asymmetric total {s((0,))}: {len(examples)} bags checked,"
              " self-tests pass, singleton against pair gap 1")


def replication_check():
    # Copies of the same two-loop bag on disjoint slots plus one idle history.
    # Every difference vector has two versions with opposite marker permutations.
    r = mixture(4, 2, F(1, 2))
    raw = mixture(4, 2, F(1, 2), False)
    for m in (1, 2, 3, 6):
        k = 2*m
        zero = (0,)*k
        words = [zero]+[zero[:2*j]+(1, 1)+zero[2*j+2:] for j in range(m)]
        coeff = [-r((1, 1))]+[F(1, m)]*m
        histories, c = [], []
        for w, h in zip(words, coeff):
            for sign, swap in [(1, (0, 1)), (-1, (1, 0))]:
                histories.append((swap+tuple(range(2, k+2)), (0, 0)+w))
                c.append(sign*h)
        assert sum(c) == 0
        g = jump_matrix(4, raw, histories)
        quadratic = sum(u*v*g[i][j] for i, u in enumerate(c) for j, v in enumerate(c))
        reduced = quadratic/(2*(2**2-2)*2**k)
        assert reduced == F(1, 4)+F(1, 2*m)
    print("Actual idle/swap marker and disjoint blocks: normalised contrast 1/4 + 1/(2m), m=1,2,3,6")


def bound_check():
    for n in (3, 4):
        s = mixture(n, 2, F(1, 2))
        b = bags(n, 2)
        labels = list(product(b, range(n)))
        k = [[s(rev(n, a)+c) for c in b] for a in b]
        rank = psd_rank(k)
        kp = [[s(rev(n, a)+c+((h-g) % n,)) for c, h in labels] for a, g in labels]
        extra_rank = psd_rank(kp)
        for g, h in product(range(n), repeat=2):
            y = (g, h)
            sg, sh = s((g,)), s((h,))
            center = (sg*sh+s(((g+h) % n,)))/2
            radius = F(1, 2)-(sg**2+sh**2)/4
            assert gap(n, s, y, y)+(s(y)-center)**2 <= radius**2
            for sign in (1, -1):
                matrix = [[radius*s(rev(n, a)+c)+sign*(
                    (s(rev(n, a)+c+y)+s(rev(n, a)+c+rev(n, y)))/2
                    - center*s(rev(n, a)+c)) for c in b] for a in b]
                psd_rank(matrix)
        print(f"C{n}: disjoint/shared Gram ranks {rank}/{extra_rank},"
              f" {2*n*n} exact quadratic bounds checked")


def tail(n, threshold, probability):
    p, d = probability.numerator, probability.denominator
    mass = comb(n, threshold)*p**threshold*(d-p)**(n-threshold)
    total = mass
    for j in range(threshold, n):
        mass, rem = divmod(mass*(n-j)*p, (j+1)*(d-p))
        assert rem == 0
        total += mass
    return F(total, d**n)


def prospective():
    for n, threshold, gap_alt, err in [(800, 425, F(1, 4), F(0)),
                                       (1600, 850, F(1, 4), F(1, 100)),
                                       (4000, 2095, F(3, 16), F(1, 100))]:
        size = tail(n, threshold, F(1, 2)+err)
        power = tail(n, threshold, F(1, 2)+gap_alt/4-err)
        assert size < F(1, 20) and power > F(19, 20)
        print(f"Prospective {threshold}/{n}, gap {gap_alt}, allowance {err}:"
              f" size bound {float(size):.8f}, power bound {float(power):.8f}")


if __name__ == "__main__":
    assert example(3, 2, F(1, 2)) == F(9, 64)
    assert example(4, 2, F(1, 2)) == F(1, 4)
    assert example(4, 4, F(1, 4)) == F(3, 16)
    unsigned_checks()
    asymmetric_checks()
    replication_check()
    bound_check()
    prospective()
