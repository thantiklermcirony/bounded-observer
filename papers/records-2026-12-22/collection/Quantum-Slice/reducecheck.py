"""Exact finite mesh calculation in Reduction.md. Python 3, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Please run with assertions enabled.")

axes = range(3)
pairs = list(combinations_with_replacement(axes, 2))
origin = (0, 0, 0)
nearest = {1: F(1, 2)}
fourth = {1: F(2, 3), 2: -F(1, 12)}


def neighbours(site, weights):
    """Map axial neighbours to the direction and signed derivative weight."""
    out = {}
    for j, r, sign in product(axes, weights, [-1, 1]):
        t = list(site)
        t[j] += sign * r
        out[tuple(t)] = j, sign * weights[r]
    return out


def key(site, i, j):
    return site, min(i, j), max(i, j)


def kinetic(stencil, shared, data, mix):
    """Taylor coefficients in independent common (h,p) variations.

    In the mixed contraction every differentiation label must be shared.
    The two centre momenta are zero and do not vary. Their ADM terms and
    the p_centre * derivative(h) terms in D therefore vanish identically.
    Centre volume is fixed to one. Include the unvaried outer momenta.
    Each monomial key lists the q labels and p labels, with repetition.
    """
    out = defaultdict(F)
    for i in axes:
        D = defaultdict(F)
        for site, (j, weight) in stencil.items():
            for k in axes:
                # Independent off-diagonal p equals twice pi^{jk}.
                lab = key(site, j, k)
                h = {(): int(i == k)}
                p = {(): data.get(lab, 0)}
                if site in shared:
                    h[(key(site, i, k),)] = mix
                    p[(lab,)] = 1
                for a, b in product(h, p):
                    if h[a] and p[b]:
                        D[a, b] -= 2 * weight * h[a] * p[b] / (1 + (j != k))
        assert D[(), ()] == 0
        for (a, b), (c, d) in product(D, repeat=2):
            ac, bd = tuple(sorted(a + c)), tuple(sorted(b + d))
            out[ac, bd] += D[a, b] * D[c, d] / 2
    assert all(v == 0 or len(a) + len(b) >= 2 for (a, b), v in out.items())
    return out


def multiplicity(labels):
    return prod(factorial(n) for n in Counter(labels).values())


def contraction(k, A, B):
    """Contract Lambda^k directly from the two Taylor series."""
    return sum((factorial(k) * (-1)**len(b) * multiplicity(a) * multiplicity(b)
                * value * B.get((b, a), 0)
                for (a, b), value in A.items() if len(a) + len(b) == k), F(0))


def witness(weights, r, s, mix, t=1):
    x, y = origin, (r, s, 0)
    z, w = (r, 0, 0), (0, s, 0)
    nx, ny = neighbours(x, weights), neighbours(y, weights)
    assert y not in nx and x not in ny
    shared = nx.keys() & ny.keys()
    assert shared == {z, w}
    data = {key(z, 0, 0): t, key((-r, 0, 0), 0, 0): t}
    assert all(site not in (x, y) for site, _, _ in data)
    # Check the clock sign with gamma=1 and c0=-8 on the flat mesh.
    active = {site for site, _, _ in data}
    cells = active.union(*(set(neighbours(site, weights)) for site in active))
    for site in cells:
        D1 = -2 * sum(c * data.get(key(u, 0, 0), 0)
                      for u, (j, c) in neighbours(site, weights).items() if j == 0)
        H = F(data.get(key(site, 0, 0), 0)**2 + D1**2, 2) + F(3, 2) - 8
        assert H < 0
    A, B = (kinetic(stencil, shared, data, mix) for stencil in (nx, ny))
    assert contraction(1, A, B) == contraction(5, A, B) == 0
    third = contraction(3, A, B)
    assert third == -contraction(3, B, A)
    assert third == -132 * t * mix**3 * weights[r]**2 * weights[s]**2
    return third, -third / 24


# A second calculation with linear maps on two symmetric matrices.
# The signs and weights have been factored out. Labels here start at zero.
def rho(a, i, h):
    def entry(j, k):
        return h[pairs.index((min(j, k), max(j, k)))]
    return [int(j == a) * entry(i, k) + int(k == a) * entry(j, i)
            for j, k in pairs]


def trace_check():
    unit = [int(j == k) for j, k in pairs]
    basis = [[int(j == k) for j in range(6)] for k in range(6)]
    term1 = term2 = 0
    for i, j in product(axes, repeat=2):
        def BA(q):
            return rho(1, j, rho(0, i, q))

        def AB(q):
            return rho(0, i, rho(1, j, q))

        tr = sum(AB(v)[k] + rho(1, i, rho(0, j, v))[k]
                 for k, v in enumerate(basis))
        assert tr == 6 * int((i, j) in [(0, 1), (1, 0)])
        term1 += tr * (BA(unit)[0] - AB(unit)[0])
        term2 += BA(BA(unit))[0] - AB(AB(unit))[0]
    assert (term1, term2) == (-12, -10)
    print(f"Trace term {term1}, four-map term {term2}, Lambda^3 factor {6*(term1+term2)}")


if __name__ == "__main__":
    trace_check()
    print("stencil   r s   mix    t     Lambda^3     bracket/hbar^2    clock curvature/hbar^2")
    for name, weights, r, s, mix, t in [
        ("nearest", nearest, 1, 1, F(1), 1),
        ("nearest", nearest, 1, 1, F(1), -1),
        ("nearest", nearest, 1, 1, F(1, 2), 1),
        ("nearest", nearest, 1, 1, F(0), 1),
        ("fourth", fourth, 1, 1, F(1), 1),
        ("fourth", fourth, 1, 2, F(1), 1),
        ("fourth", fourth, 2, 2, F(1), 1),
    ]:
        third, correction = witness(weights, r, s, mix, t)
        print(f"{name:8}  {r} {s}   {str(mix):4}  {t:2}     {str(third):12} {str(correction):18} {-correction}")
    print("Exact checks passed, including zero centre momenta, zero D, positive dust and antisymmetry.")
