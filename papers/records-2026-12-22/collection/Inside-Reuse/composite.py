"""Exact checks for Composite.md. Python 3.10+, standard library, no randomness."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


def cosine(n, x):
    """T_n(x) for n >= 0."""
    a, b = F(1), x
    for _ in range(n):
        a, b = b, 2*x*b-a
    return a


def comparison(n, m):
    return F(2*n*m, n*n+m*m), F(m*m-n*n, n*n+m*m)


def spectrum(pairs):
    """Multiplicity of each cosine of a signed sum of phases."""
    states = Counter({(F(1), F(0)): 1})
    for a, b in pairs:
        assert a*a+b*b == 1
        new = Counter()
        for (x, y), count in states.items():
            for s in (b, -b):
                new[x*a-y*s, y*a+x*s] += count
        states = new
    result = Counter()
    for (x, y), count in states.items():
        result[x] += count
    return result


def independent_moment(pairs, k):
    # Binomial expansion of cos^k, using signed amplitudes of the separate copies.
    return sum(comb(k, j)*prod(cosine(abs(k-2*j), a) for a, _ in pairs)
               for j in range(k+1)) / 2**k


def gram_check(pairs, size):
    # Compute the Gram determinant rank by exact symmetric elimination.
    # One extra row and column establish the first zero pivot.
    moments = [independent_moment(pairs, k) for k in range(2*size+1)]
    G = [[moments[i+j] for j in range(size+1)] for i in range(size+1)]
    for k in range(size):
        assert G[k][k] > 0
        for i in range(k+1, size+1):
            ratio = G[i][k]/G[k][k]
            for j in range(k+1, size+1):
                G[i][j] -= ratio*G[k][j]
    assert G[-1][-1] == 0


def angle_list(count):
    # Fold the successive doubled angles into the first quadrant.
    a, b = F(4, 5), F(3, 5)
    pairs = []
    for _ in range(count):
        r = a/(1+b)
        assert 0 < r < 1
        assert comparison(r.numerator, r.denominator) == (a, b)
        pairs.append((a, b))
        a, b = abs(a*a-b*b), 2*a*b
    return pairs


def excess(pairs):
    x = prod(a for a, _ in pairs)
    y = prod(2*a*a-1 for a, _ in pairs)
    return 2*(y-(2*x*x-1))


def products():
    values = [(F(1), F(0)), (F(-1), F(0)), (F(0), F(1)),
              comparison(1, 3), comparison(1, 2)]
    checked = 0
    for n in range(1, 6):
        for pairs in product(values, repeat=n):
            active = [a for a, _ in pairs if abs(a) < 1]
            exact = len(active) <= 1 or (len(active) % 2 == 1 and not any(active))
            delta = excess(pairs)
            assert delta >= 0 and ((delta == 0) == exact)
            if n == 2:
                assert delta == 4*prod(b*b for _, b in pairs)
            if n <= 3:
                assert (len(spectrum(pairs)) == 1) == exact
            checked += 1
    print("Exceptions to failure: <=1 active or odd all-zero active.")
    print("Scalar tuples checked:", checked)


def sizes():
    print("N   same sector  varied sector   full same  full varied   gap(same)")
    angles = angle_list(8)
    for n in range(1, 9):
        same, varied = angles[:1]*n, angles[:n]
        ranks = []
        for pairs in (same, varied):
            dist = spectrum(pairs)
            size = len(dist)
            ranks.append(size)
            a = prod(x for x, _ in pairs)
            assert sum(dist.values()) == 2**n
            assert sum(x*w for x, w in dist.items()) == a*2**n
            assert 4*sum((x-a)**2*w for x, w in dist.items()) == 2**n*excess(pairs)
            if size <= 8:
                gram_check(pairs, size)
        assert ranks == [1+n//2, 2**(n-1)]
        # Include a separate frozen clean mode at every site.
        fixed = (F(1), F(0))
        totals = [sum(len(spectrum([p for p, keep in zip(pairs, mask) if keep] or [fixed]))
                      for mask in product((0, 1), repeat=n)) for pairs in (same, varied)]
        assert 4*totals[0] == (n+3)*2**n
        assert 2*totals[1] == 3**n+1
        print(f"{n:1d} {ranks[0]:12d} {ranks[1]:14d} {totals[0]:11d} "
              f"{totals[1]:12d}   {float(excess(same)):.8f}")
    print("Independent moment Gram checks through sector dimension 8.")


def correlated():
    seen = count = 0
    for m in range(2, 21):
        for n in range(1, m):
            if gcd(n, m) > 1:
                continue
            a, _ = comparison(n, m)
            seen += 1
            assert a.numerator > 1
            for copies in range(2, 25):
                goal = a**copies
                for k in range(copies+1):
                    assert abs(cosine(k, a)) != goal
                    count += 1
    print("Correlated-input exclusion:", seen, "overlaps,", count, "comparisons.")


def tick(state, left, right, joint):
    # Each factor is a real rotation. The joint clean reflection changes
    # precisely the double-excursion sign relative to the two separate walks.
    a, b = left
    c, d = right
    x, y, z, w = state
    x, y, z, w = c*x-d*y, d*x+c*y, c*z-d*w, d*z+c*w
    x, y, z, w = a*x-b*z, a*y-b*w, b*x+a*z, b*y+a*w
    return (x, y, z, -w if joint else w)


def witness():
    print("Uniform comparator pairs, first k with Q_k - q_k > 1/4.")
    print("n,m  a       k        q_k          Q_k        excess      joint local")
    for n, m in [(2, 6), (2, 4), (2, 3), (3, 4), (4, 5)]:
        pair = comparison(n, m)
        a = pair[0]
        start = (F(1), F(0), F(0), F(0))
        ind = joint = idle = start
        for k in range(1, 50):
            ind = tick(ind, pair, pair, False)
            joint = tick(joint, pair, pair, True)
            idle = tick(idle, pair, (F(1), F(0)), True)
            q = cosine(k, a)**2
            Q = cosine(k, a*a)**2
            for x in (ind, joint, idle):
                assert sum(z*z for z in x) == 1
            assert ind[0] == q and joint[0] == cosine(k, a*a)
            assert ind[0]**2+ind[1]**2 == idle[0]**2 == q
            local = joint[0]**2+joint[1]**2
            assert local == Q+(1-Q)*a*a/(1+a*a)
            if Q-q > F(1, 4):
                print(f"{n},{m}  {str(a):5}  {k:2}  {float(q):12.9f} {float(Q):12.9f}"
                      f" {float(Q-q):12.9f} {float(local):12.9f}")
                break
        else:
            raise AssertionError("No witness found in checked range.")


if __name__ == "__main__":
    products()
    sizes()
    correlated()
    witness()
    print("PASS: rational arithmetic before decimal display.")
