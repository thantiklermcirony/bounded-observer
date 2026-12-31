"""R514 recovery examples. Exact checks using Python 3.10+ standard library."""

from fractions import Fraction as F
from itertools import product
from math import sqrt

if not __debug__:
    raise RuntimeError("Enable assertions.")


def add(a, b):
    return tuple(u + v for u, v in zip(a, b))


def mul(k, x):
    return tuple(k*u for u in x)


def sub(x, y):
    return add(x, mul(-1, y))


def midpoint(x, y):
    return mul(F(1, 2), add(x, y))


def det(M):
    if len(M) == 1:
        return M[0][0]
    return sum((-1)**i * u * det([r[:i] + r[i+1:] for r in M[1:]])
               for i, u in enumerate(M[0]))


def gram(B, g):
    return [[g(x, y) for y in B] for x in B]


def jordan(j, x, y):
    return sub(j(j(x, x), j(x, y)), j(x, j(j(x, x), y)))


def invariant(j, B, g):
    return all(g(j(x, y), z) == g(x, j(y, z)) for x, y, z in product(B, repeat=3))


def pairs(N, J, x, y):
    return [mul(F(1, 2), add(N(x, y), mul(s, J(x, y)))) for s in (1, -1)]


def report(z):
    return "(" + ", ".join(map(str, z)) + ")"


def two_letters():
    a, b = (F(1), F(0)), (F(0), F(1))
    B = [a, b]
    good = lambda x, y: (x[0]*y[0], x[1]*y[1]/2)
    swap = lambda x: x[::-1]
    j = lambda x, y: swap(good(x, y))
    n = lambda x, y: swap(midpoint(x, y))
    g = lambda x, y: sum(j(x, y))
    H, Y = gram(B, g), gram([n(x, x) for x in B], g)
    assert H != Y and det(Y) == det(H) == F(1, 2)
    for x, y in product(B, repeat=2):
        plus, minus = pairs(n, j, x, y)
        assert min(plus + minus) >= 0 and sum(plus + minus) == 1
        assert swap(add(plus, minus)) == midpoint(x, y)
        assert swap(sub(plus, minus)) == good(x, y)
        assert jordan(good, x, y) == (0, 0)
    assert invariant(good, B, g) and not invariant(j, B, g)
    assert jordan(j, a, b) == (0, -F(1, 2))
    print("Correctable swap. Gram diagonals (1, 1/2) and (1/2, 1), volume ratio 1.")
    print("Raw Jordan difference", report(jordan(j, a, b)), "and corrected (0, 0).")

    # An ignored update selecting a whenever either input is a.
    def biased(x, y):
        return (1-x[1]*y[1], x[1]*y[1])

    for x, y in product(B, repeat=2):
        plus, minus = pairs(biased, good, x, y)
        assert min(plus + minus) >= 0 and sum(plus + minus) == 1
    assert [biased(x, x) for x in B] == B
    z = midpoint(a, b)
    assert biased(z, z) == (F(3, 4), F(1, 4))
    assert biased(a, b) != midpoint(biased(a, a), biased(b, b))
    print("Volume-only trap. Ratio 1, but the midpoint returns", report(biased(z, z)))
    delta = sub(biased(a, b), z)
    assert g(delta, delta) == F(3, 8)
    eps = sqrt(g(delta, delta))
    lower = eps/(4+2*eps)
    # If the true probability of b is p, the biased output has probability p^2.
    # The trial correction remaps this to 1/7 + 6p^2/7.
    errors = [abs(F(1, 7)+F(6, 7)*p*p-p) for p in (F(0),F(1, 2),F(1))]
    assert max(errors) == F(1, 7)
    optimum = sqrt(1.5)/7
    assert .117 < lower <= optimum
    print(f"Midpoint lower bound {lower:.6f}, optimum on three preparations {optimum:.6f}.")


def hidden():
    # R510's reset example in coordinates (weight, x, y).
    B = [tuple(map(F, v)) for v in [(1, 1, 0), (1, 0, 1), (1, -1, -1)]]
    a, b, _ = B
    reset = (F(1), F(0), F(0))

    def coord(v):
        t, x, y = v
        w = (t-x-y)/3
        return (w+x, w+y, w)

    def j(v, w):
        t, x, y = v
        s, u, r = w
        return mul(F(1, 16), (t*s+x*u+y*r, t*u+s*x+(x*r+y*u)/2,
                               t*r+s*y+x*u/2))

    def g(v, w):
        return j(v, w)[0]

    def recovered(v, w):
        # On input letters choose a uniformly selected original index
        # independently of the report. Extend the table bilinearly.
        out = (F(0),)*3
        for i, x in enumerate(coord(v)):
            for k, y in enumerate(coord(w)):
                out = add(out, mul(x*y*g(B[i], B[k]), midpoint(B[i], B[k])))
        return out

    assert invariant(j, B, g) and not invariant(recovered, B, g)
    assert det(gram(B, g)) > 0
    for v, w in product(B, repeat=2):
        outputs = []
        for z in pairs(lambda x, y: reset, j, v, w):
            joint = [[r*q for q in coord(midpoint(v, w))] for r in coord(z)]
            assert min(map(min, joint)) >= 0
            assert tuple(map(sum, joint)) == coord(z)
            outputs.append(tuple(map(sum, zip(*joint))))
        assert add(*outputs) == coord(midpoint(v, w))
        assert sub(*outputs) == coord(recovered(v, w))
    x = mul(F(1, 3), add(a, mul(2, b)))
    assert jordan(j, x, a) == (0, 0, F(-7, 294912))
    assert jordan(recovered, x, a) == (F(1, 110592),F(-1, 221184),F(1, 73728))
    assert g(recovered(a, a), b) == F(1, 128)
    assert g(a, recovered(a, b)) == F(3, 512)
    print("Hidden original index. The visible output resets, the extra output recovers.")
    print("Raw triples agree. After tag recovery two triple means are 1/128 and 3/512.")
    print("Raw and recovered Jordan differences", report(jordan(j, x, a)),
          report(jordan(recovered, x, a)))


def bounds():
    print("Binary mixing, Euclidean comparison. Errors use the comparison norm.")
    print("retained fraction    lower      optimum      upper")
    # A binary symmetric mixing channel with centered slope r.
    # Every positive correction is affine with slope of magnitude at most
    # one. The identity attains the minimax endpoint error (1-r)/sqrt(2).
    for r in (0., .5, .9, .99, .9999, 1.):
        lower = (1-r)/sqrt(2)
        optimum = (1-r)/sqrt(2)
        radius = r/2  # least singular value of output basis divided by 2
        zeta = 2*(1-r)/(2*(1-r)+radius)
        upper = 2*zeta
        assert 0 <= lower <= optimum <= upper + 1e-12
        # Apply the mixer after both branches of classical equality.
        # The signs keep the Euclidean comparison table on the two letters.
        B = [(1., 0.), (0., 1.)]
        def mix(z):
            return add(mul(r, z), mul((1-r)*sum(z)/2, (1., 1.)))
        n = lambda x, y: mix(midpoint(x, y))
        j = lambda x, y: mix(tuple(a*b for a, b in zip(x, y)))
        for x, y in product(B, repeat=2):
            plus, minus = pairs(n, j, x, y)
            assert min(plus + minus) >= 0
            assert abs(sum(plus + minus)-1) <= 1e-12
            assert abs(sum(j(x, y))-int(x == y)) <= 1e-12
        assert abs(det(gram([mix(x) for x in B], lambda x,y: sum(j(x,y))))-r*r) <= 1e-12
        if r:
            for x in (0., .1, .5, .7, 1.):
                inverse = .5 + (1-zeta)*(x-.5)/r
                assert -1e-12 <= inverse <= 1 + 1e-12
        print(f"{r:17.4f}   {lower:9.6f}   {optimum:9.6f}  {upper:9.6f}")


if __name__ == "__main__":
    two_letters()
    hidden()
    bounds()
    print("Recovery examples passed. Synthetic calculations only.")

