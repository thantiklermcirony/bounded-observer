"""R170. Exact order comparisons on a finite canonical ring.

Python standard library. No continuum product rule is used here.
A prime on a quantity in the text denotes a second choice of clock.
In this file 'd' denotes variation at fixed external controls.
"""

from fractions import Fraction as Q
from itertools import combinations


N = 5
EPS = Q(1, 4)
ZERO = (Q(0),) * N
ONE = (Q(1),) * N
BASIS = [tuple(Q(i == j) for i in range(N)) for j in range(N)]
P = tuple(map(Q, [1, 0, -1, 2, 1]))  # probe momentum pi, not clock momentum
T = tuple(map(Q, [1, 2, 3, 2, 1]))
CHI = tuple(map(Q, [0, 2, 1, -1, 3]))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


def mul(x, y):
    return tuple(a * b for a, b in zip(x, y, strict=True))


def div(x, y):
    return tuple(a / b for a, b in zip(x, y, strict=True))


def scale(k, x):
    return tuple(k * a for a in x)


def dot(x, y):
    return sum(mul(x, y))


def D(x):
    # Periodic, so D^T = -D. No assumption that D satisfies Leibniz.
    return tuple((x[(i + 1) % N] - x[i - 1]) / 2 for i in range(N))


def model(k, u, b, d, c, e, lam):
    # H = k*pi^2/2 + u*pi + (b+d*pi)*DT + (c+e*pi)*Dchi + lam*pi^3/6.
    # v, h, w are the partials in pi, DT, Dchi. Return their pi derivatives too.
    h = add(scale(b, ONE), scale(d, P))
    w = add(scale(c, ONE), scale(e, P))
    v = add(add(scale(k, P), scale(u, ONE)), add(scale(d, D(T)), scale(e, D(CHI))))
    v = add(v, scale(Q(lam, 2), mul(P, P)))
    return (v, h, w), (add(scale(k, ONE), scale(lam, P)), scale(d, ONE), scale(e, ONE))


def tilt(partials, variation):
    # Differentiate H' = H(pi'-eps*H', DT'-eps*Dchi, Dchi) implicitly.
    v, h, w = partials
    dv, dh, dw = variation
    a, da = add(ONE, scale(EPS, v)), scale(EPS, dv)
    assert min(a) > 0
    top = (v, h, sub(w, scale(EPS, h)))
    delta = (dv, dh, sub(dw, scale(EPS, dh)))
    values = tuple(div(x, a) for x in top)
    changes = tuple(div(sub(dx, mul(da, y)), a) for dx, y in zip(delta, values, strict=True))
    return a, da, values, changes


def gradient(partials, f):
    # Canonical derivatives of Lambda[f] in T, P_clock, chi, pi order.
    v, h, w = partials
    return scale(-1, D(mul(f, h))), f, scale(-1, D(mul(f, w))), mul(f, v)


def delta_gradient(variation, f):
    t, _, x, p = gradient(variation, f)
    return t, ZERO, x, p


def symplectic(left, right):
    t, q, x, p = left
    s, r, y, z = right
    return dot(t, r) - dot(q, s) + dot(x, z) - dot(p, y)


def bracket(partials, f, g):
    return symplectic(gradient(partials, f), gradient(partials, g))


def reading(partials, variation, f, g):
    # Delta of the full Poisson bracket, holding both profiles fixed.
    return (symplectic(delta_gradient(variation, f), gradient(partials, g))
            + symplectic(gradient(partials, f), delta_gradient(variation, g)))


def rates(partials, f):
    # Recompute the clock momentum rate by differentiating P_clock = -H.
    v, h, w = partials
    t, _, x, p = gradient(partials, f)
    dpi = scale(-1, x)
    dclock = scale(-1, add(mul(v, dpi), add(mul(h, D(f)), mul(w, D(p)))))
    return dpi, dclock, sub(scale(-1, t), dclock)


def check(name, params):
    vals, slopes = model(*params)
    a, _, tilted, _ = tilt(vals, slopes)
    hidden, exposed, tested = 0, 0, 0
    for f in BASIS:
        dpi, _, defect = rates(vals, f)
        dpi2, dclock2, defect2 = rates(tilted, mul(a, f))
        assert defect == tuple(bracket(vals, g, f) for g in BASIS)
        assert defect2 == div(defect, a)
        # pi = pi' + eps P_clock on both reconstructed paths.
        mismatch = sub(add(dpi2, scale(EPS, dclock2)), dpi)
        assert mismatch == scale(-EPS, div(defect, a))
    for f, g in combinations(BASIS, 2):
        af, ag = mul(a, f), mul(a, g)
        base = bracket(vals, f, g)
        assert bracket(tilted, af, ag) == base
        if base:
            hidden += 1
        detected = False
        for rho in BASIS + [ONE]:
            var = tuple(mul(rho, slope) for slope in slopes)
            _, da, _, tilted_var = tilt(vals, var)
            # Variation in tilted momentum is a*rho by the implicit change.
            assert sub(mul(a, rho), scale(EPS, mul(tilted[0], mul(a, rho)))) == rho
            d0 = reading(vals, var, f, g)
            d1 = reading(tilted, tilted_var, af, ag)
            rate = div(da, a)
            predicted = -bracket(vals, mul(rate, f), g) - bracket(vals, f, mul(rate, g))
            assert d1 - d0 == predicted
            if f == BASIS[0] and g == BASIS[1] and rho == BASIS[0]:
                example = (base, d0, d1, predicted)
            if base and (d1 != d0):
                detected = True
            tested += 1
        exposed += int(detected)
    print(name)
    print("  K01, first reading, tilted reading, predicted difference =", *example)
    print("  nonzero bracket pairs =", hidden, "  detected pairs =", exposed)
    print("  matched variations =", tested, "  momentum profiles =", N)
    return example, hidden, exposed


if __name__ == "__main__":
    curved = check("constant current, quadratic probe", (1, 0, 1, 0, 0, 0, 0))
    affine = check("constant current, affine probe", (0, 1, 1, 0, 0, 0, 0))
    mixed = check("variable current, gradient couplings", (2, 1, 2, 1, -1, 1, 1))
    flat = check("zero bracket", (1, 0, 0, 0, 0, 0, 0))
    assert curved == ((1, 0, Q(-1, 5), Q(-1, 5)), 5, 5)
    assert affine == ((1, 0, 0, 0), 5, 0)
    assert mixed[1] == mixed[2] > 0 and mixed[0][1] != 0
    assert flat == ((0, 0, 0, 0), 0, 0)
    print("All exact ring checks passed.")
