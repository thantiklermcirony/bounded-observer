"""R515. Exact moments, Gaussian reduction and sign histories. Python 3.11.

Coefficients are in increasing degree. Decimal is used only for printing.
The tag replay uses rational approximations to isolated roots. The moments
and first gap use exact rational polynomial division, independent of roots.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import lru_cache
from math import lcm, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")

ORDER = 5
DEN = 10**125
TOL = F(1, 10**100)
LETTER = (F(0), F(1))


def show(x, digits=12):
    if x == 0:
        return "0"
    with localcontext() as ctx:
        ctx.prec = digits + 12
        return f"{Decimal(x.numerator)/Decimal(x.denominator):.{digits}E}"


def scale(a, u):
    return tuple(a*x for x in u)


def add(*polys):
    out = [F(0)] * max(map(len, polys))
    for p in polys:
        for i, v in enumerate(p):
            out[i] += v
    return tuple(out)


def mul(a, b):
    out = [F(0)] * (len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i+j] += u*v
    return tuple(out)


def expect(poly, moments):
    assert len(poly) <= len(moments)
    return sum(a*b for a, b in zip(poly, moments))


def moment(j):
    # m[j] = t(p^(j+1)) = sum_i mu_i X_i^(j+1).
    return F(3, 4)*F(3, 8)**j / (1-F(1, 2**(j+2)))


def h(i):
    return 1/(4-F(2, 2**i))


def xi(i):
    return F(3, 8*2**i)


def check_chain(m):
    sums = [F(0)] * len(m)
    mass = total = F(0)
    for i in range(32):
        p = (xi(i)-xi(i+1))/h(i)
        assert p == F(3, 4*2**i)-F(3, 8*4**i) > 0
        total += p
        mu = 1/h(i)-mass
        assert mu == F(2, 2**i)
        assert mu*xi(i) == F(3, 4*4**i)
        mass += mu
        for j in range(len(m)):
            sums[j] += mu*xi(i)**(j+1)
    assert total+F(3, 2*2**32)-F(1, 2*4**32) == 1
    assert m[0] == 1 and xi(0)/h(0) == F(3, 4)
    for j, s in enumerate(sums):
        assert s+m[j]/2**(32*(j+2)) == m[j]


def orthogonal(n, m):
    # Solve the Hankel system for the monic polynomial over the rationals.
    rows = [list(m[i:i+n])+[-m[i+n]] for i in range(n)]
    for j in range(n):
        assert rows[j][j] > 0
        rows[j] = [x/rows[j][j] for x in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    p = tuple(r[-1] for r in rows)+(F(1),)
    for j in range(n):
        assert expect(p, m[j:]) == 0
    return p


def isolate(p, previous):
    # Each sign change certifies a separate root. The degree gives uniqueness.
    # Previous brackets provide convenient separators, never assumed signs.
    n = len(p)-1
    common = lcm(*(x.denominator for x in p))
    coeff = [int(common*x) for x in p]
    terms = [a*DEN**(n-i) for i, a in enumerate(coeff)]

    def val(k):
        y = terms[-1]
        for a in reversed(terms[:-1]):
            y = y*k+a
        return y

    ends = [0]+[a for a, _ in previous]+[int(DEN*xi(0))]
    bounds = []
    for lo, hi in zip(ends, ends[1:]):
        sign = val(lo)
        assert sign*val(hi) < 0
        while hi-lo > 1:
            mid = (lo+hi)//2
            v = val(mid)
            if v == 0:
                lo, hi = mid-1, mid+1
                break
            if sign*v < 0:
                hi = mid
            else:
                lo = mid
        assert 0 < lo < hi < DEN*xi(0) and val(lo)*val(hi) < 0
        assert hi-lo <= 2 and (not bounds or bounds[-1][1] < lo)
        bounds.append((lo, hi))
    assert len(bounds) == n
    return bounds


def finite_moments(p, m):
    # Expectation modulo P_n. The quadrature is defined by its first n
    # moments and supported on the roots, so this gives every moment.
    n = len(p)-1
    model = list(m[:n])
    for j in range(n+1):
        model.append(-expect(p[:-1], model[j:]))
    assert model[:2*n] == m[:2*n]
    gap = expect(mul(p, p), m)
    assert gap == m[2*n]-model[2*n] > 0
    # Q(x)=(1-P_n(x)^2/P_n(0)^2)/x interpolates 1/x at the nodes.
    q = add((F(1),), scale(-1/p[0]**2, mul(p, p)))
    assert q[0] == 0
    total = expect(q[1:], m)
    assert 2 < total < 4
    return model, gap, total


def cauchy_ratios(n):
    # m_j = c*a^j/(1-r^(j+2)). Use the Cauchy determinant on the Hankel
    # moments. The norm gap removes the last row and column (shift 0).
    # The missing mass removes the first (shift -1), i.e. projection of
    # the constant onto x,...,x^n in the measure nu/x.
    c, a, r = F(3, 4), F(3, 8), F(1, 2)
    ratio = prod((1-r**k)/(1-r**(k+n+1)) for k in range(1, n+1))
    gap = c*a**(2*n)*r**(n*(n+1))*ratio**2/(1-r**(2*n+2))
    missing = r**n/(1-r**(n+1))**2
    return gap, missing


def chain_from_nodes(bounds, model, m, total):
    # All further approximations here are rational, using interval midpoints.
    z = [F(a+b, 2*DEN) for a, b in reversed(bounds)]
    q = []
    for i, r in enumerate(z):
        L = (F(1),)
        for j, s in enumerate(z):
            if i != j:
                L = mul(L, (-s/(r-s), 1/(r-s)))
        weight = expect(L, m)
        assert weight > 0 and abs(weight-expect(mul(L, L), m)) < TOL
        if i == 0:
            endpoint = expect(L, [xi(0)**k for k in range(len(L))])
            assert endpoint >= 1 and weight+TOL >= F(3, 4)*endpoint**2
        q.append(weight)
    assert sum(q) == 1
    masses = [a/x for a, x in zip(q, z)]
    assert masses[0] > 2 and sum(masses) < 4
    assert abs(sum(masses)-total) < TOL
    levels = [1/sum(masses[:i+1]) for i in range(len(z))]
    probs = [(x-y)/v for x, y, v in zip(z, z[1:]+[F(0)], levels)]
    assert sum(probs) == 1 and min(probs) > 0
    assert all(F(1, 4) < v < F(1, 2) for v in levels)
    assert all(a > b for a, b in zip(levels, levels[1:]))
    for i, x in enumerate(z):
        assert sum(a*v for a, v in zip(probs[i:], levels[i:])) == x
    for j, y in enumerate(model):
        assert abs(sum(w*x**j for w, x in zip(q, z))-y) < TOL
    return levels, probs, masses[0]


def sign_histories(m, model, gap, levels, probs):
    # n=2. Enumerate every ordered binary tree and every sign string through
    # the first distinguishing size. Each tree has fresh independent leaves.
    n = len(levels)
    assert n == 2

    @lru_cache(maxsize=None)
    def shapes(k):
        if k == 1:
            return (None,)
        return tuple((a, b) for i in range(1, k)
                     for a in shapes(i) for b in shapes(k-i))

    def weight(poly, law):
        assert poly[0] == 0
        return expect(poly[1:], law)

    def branch(u, v, s, law):
        # Arithmetic ignored return plus signed multiplication, divided by 2.
        return scale(F(1, 4), add(scale(weight(v, law), u),
                                 scale(weight(u, law), v), scale(2*s, mul(u, v))))

    def tags(u, v, s):
        # Independent check using the stochastic tag transition directly.
        w = [F(0)]*n
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                lo, hi = sorted((i, j))
                w[lo] += a*b*(F(1, 4)+s*levels[hi]/2)
                w[hi] += a*b/4
        assert min(w) >= 0
        return tuple(w)

    @lru_cache(maxsize=None)
    def paths(tree):
        if tree is None:
            return (("", 1, LETTER, LETTER, tuple(probs)),)
        out = []
        for ta, sa, ua, va, wa in paths(tree[0]):
            for tb, sb, ub, vb, wb in paths(tree[1]):
                for s in (1, -1):
                    word = ta+tb+("+" if s == 1 else "-")
                    out.append((word, sa*sb*s, branch(ua, ub, s, m),
                                branch(va, vb, s, model), tags(wa, wb, s)))
        return tuple(out)

    num = 0
    samples = []
    for k in range(1, 2*n+2):
        chain = None
        for _ in range(k-1):
            chain = (chain, None)
        for tree in shapes(k):
            signed = paths(tree)
            assert len(signed) == 2**(k-1)
            whole = short = distance = F(0)
            for word, parity, u, v, w in signed:
                a, b = weight(u, m), weight(v, model)
                assert a > 0 and b > 0 and abs(b-sum(w)) < TOL
                assert a-b == (0 if k <= 2*n else parity*gap/2**(2*n))
                whole += a
                short += b
                distance += abs(a-b)
                num += 1
                if tree == chain and word in ("+++", "-++", "++++", "-+++"):
                    samples.append((word, a, b))
            assert whole == short == 1
            assert distance == (0 if k <= 2*n else gap)
    assert num == 275
    print("\nTwo-tag model, chain in comparison order")
    print("signs     infinite              finite                infinite minus finite")
    for word, a, b in samples:
        print(f"{word:6s}    {show(a):20s}  {show(b):20s}  {show(a-b)}")
    print("275 histories including the leaf, every ordered tree through 5 inputs.")
    print(f"Each 5-input tree has total variation {show(gap/2)} = first moment gap / 2.")


def main():
    m = [moment(j) for j in range(2*ORDER+1)]
    check_chain(m)
    print("Infinite chain versus n finite tags, synthetic checks only.")
    print("X_i = (3/8) 2^(-i), nu_i = (3/4) 4^(-i). Exact rational moment gaps.")
    print("n  matched through   mu'_0 - 2          4 - sum(mu')       first gap at 2n+1 inputs")
    bounds = []
    for n in range(1, ORDER+1):
        poly = orthogonal(n, m)
        model, gap, total = finite_moments(poly, m)
        assert (gap, 4-total) == cauchy_ratios(n)
        bounds = isolate(poly, bounds)
        levels, probs, mu0 = chain_from_nodes(bounds, model, m, total)
        print(f"{n}       {2*n:2d}          {show(mu0-2, 8):17s}  {show(4-total, 8):17s}  {show(gap, 16)}")
        if n == 2:
            two = model, gap, levels, probs
    print("Each root isolated in a disjoint rational interval of width at most 2e-125.")
    print("Finite tag probabilities normalized. Replayed moments within 1e-100.")
    print("Both Cauchy determinant ratios agree exactly, including 4 - sum(mu') = 2^(n+2)/(2^(n+1)-1)^2.")
    print(f"Two-tag exact gap = {two[1]}")
    sign_histories(m, *two)
    print("All quadrature checks passed.")


if __name__ == "__main__":
    main()

