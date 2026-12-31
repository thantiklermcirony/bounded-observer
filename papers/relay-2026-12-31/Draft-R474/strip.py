"""R474. Certified stationary scattering through two 128-edge phase strips.

Standard library only. Integer pairs enclose real intervals with denominator
2**384. All operations round outwards. To avoid repeated interval blow-up,
form the full transfer polynomials in h = E - sqrt(3) before evaluating
their values over subintervals. The common positive denominator stays out
of the matrix products. No sampling or floating-point arithmetic.
"""
from math import isqrt


BITS = 384
UNIT = 1 << BITS
ZERO = (0, 0)
ONE = (UNIT, UNIT)


def whole(n):
    return (n*UNIT, n*UNIT)


def neg(x):
    return -x[1], -x[0]


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[1], x[1]-y[0]


def times(x, n):
    assert n >= 0
    return x[0]*n, x[1]*n


def mul(x, y):
    a, b = x
    c, d = y
    v = a*c, a*d, b*c, b*d
    return min(v) >> BITS, -((-max(v)) >> BITS)


def square(x):
    a, b = x
    lo = 0 if a <= 0 <= b else min(a*a, b*b)
    return lo >> BITS, -((-max(a*a, b*b)) >> BITS)


def half(x):
    return x[0]//2, -(-x[1]//2)


def root(x):
    assert x[0] >= 0
    return isqrt(x[0]*UNIT), isqrt(x[1]*UNIT)+1


def encloses(x, y):
    return x[0] <= y[0] and y[1] <= x[1]


def contains_zero(x):
    return x[0] <= 0 <= x[1]


# Polynomial coefficients are in ascending degree in h.
def plus(f, g):
    if len(f) < len(g):
        f, g = g, f
    return [add(x, y) for x, y in zip(f, g)]+f[len(g):]


def minus(f, g):
    return plus(f, [neg(x) for x in g])


def scale(f, c):
    return [mul(x, c) for x in f]


def linear(f, c):
    """Multiply by c+h."""
    return plus(scale(f, c), [ZERO]+f)


def evaluate(f, h):
    if h == ZERO:
        return f[0]
    result = f[-1]
    for j in range(len(f)-2, -1, -1):
        result = add(mul(result, h), f[j])
    return result


def phases():
    # Five half angles from pi/2 to pi/64.
    c = ZERO
    for _ in range(5):
        a = half(sub(ONE, c))
        c = root(half(add(ONE, c)))
    s = root(a)
    # Start at -pi/2. Entry j is the phase after j positive increments.
    values = [(ZERO, neg(ONE))]
    for _ in range(128):
        x, y = values[-1]
        values.append((sub(mul(c, x), mul(s, y)), add(mul(s, x), mul(c, y))))
    for j, (x, y) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0), (0, -1))):
        u, v = values[32*j]
        assert encloses(u, whole(x)) and encloses(v, whole(y))
    for u, v in values:
        assert encloses(add(square(u), square(v)), ONE)
    return values


E0 = root(whole(3))


def advance(a, c, d, B):
    # One column of the transfer matrix numerator, updated on the left.
    # [[1, E+d], [d-E, 4B-3-E^2]]. E^2 = 3 + 2 sqrt(3) h + h^2.
    upper = plus(a, linear(c, add(E0, d)))
    lower = minus(scale(c, sub(times(B, 4), whole(6))),
                  linear(a, sub(E0, d)))
    lower = minus(lower, [ZERO]+linear(c, times(E0, 2)))
    return upper, lower


def coefficients(table, spin, turn_back):
    a, b, c, d = [ONE], [ZERO], [ZERO], [ONE]
    denominator = ONE
    # Endpoints j=0 and 128 are already in the identical leads.
    for j in range(1, 128):
        u, v = table[min(j, 128-j) if turn_back else j]
        B = sub(whole(2), u)
        assert B[0] > 0
        phase = v if spin == 1 else neg(v)
        a, c = advance(a, c, phase, B)
        b, d = advance(b, d, phase, B)
        denominator = mul(denominator, B)
    # Determinant of the exact numerator is denominator^2.
    assert contains_zero(sub(sub(mul(a[0], d[0]), mul(b[0], c[0])),
                             square(denominator)))

    # The right-moving lead vector is (1,z), z=(X+iY)/u with
    # u=E-spin, v=E+spin, X=(4-E^2)/2, Y^2=uv-X^2 and Y>0.
    # Write L=u*c+v*b, K=u*(d-a)-2X*b, J=u*L+X*K.
    # Then |beta|^2=(J^2+Y^2 K^2)/(4 u^2 Y^2 denominator^2).
    u0, v0 = sub(E0, whole(spin)), add(E0, whole(spin))

    def twice_x(f):
        return minus(f, [ZERO]+linear(f, times(E0, 2)))

    L = plus(linear(c, u0), linear(b, v0))
    K = minus(linear(minus(d, a), u0), twice_x(b))
    J = plus(linear(L, u0), [half(y) for y in twice_x(K)])
    return J, K, denominator, spin


def probabilities(poly, h):
    J, K, den, spin = poly
    E = add(E0, h)
    u = sub(E, whole(spin))
    X = half(sub(whole(4), square(E)))
    yy = sub(sub(square(E), ONE), square(X))
    assert u[0] > 0 and yy[0] > 0 and den[0] > 0
    top = add(square(evaluate(J, h)), mul(yy, square(evaluate(K, h))))
    bottom = times(mul(mul(square(u), yy), square(den)), 4)
    assert top[0] >= 0 and bottom[0] > 0
    # Reflection is top/(top+bottom), transmission its complement.
    lo = (top[0]*UNIT)//(top[0]+bottom[1])
    hi = -((-top[1]*UNIT)//(top[1]+bottom[0]))
    return (lo, hi), (UNIT-hi, UNIT-lo)


def certify(poly, turn_back):
    # Cover the entire closed interval with a dyadic superset.
    radius = (UNIT+49)//50
    pending = [(-radius, radius, 0)]
    leaves = 0
    covered = 0
    target = 101 if turn_back else 10**14
    while pending:
        a, b, depth = pending.pop()
        r, t = probabilities(poly, (a, b))
        err = r if turn_back else t
        if err[1]*target < UNIT:
            leaves += 1
            covered += b-a
        else:
            if depth >= 20:
                raise RuntimeError("The proposed bound could not be certified.")
            mid = (a+b)//2
            pending.extend(((a, mid, depth+1), (mid, b, depth+1)))
    assert covered == 2*radius
    return leaves


def decimal_bracket(p, digits):
    factor = 10**digits
    lo, hi = (p[0]*factor)//UNIT, -((-p[1]*factor)//UNIT)
    assert 0 <= lo < hi <= factor and hi-lo == 1
    return f"[{lo}, {hi}] / 10^{digits}"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    table = phases()
    print("128 edges, exterior phase -pi/2, E0=sqrt(3), cos(k0)=3/4")
    print("Stationary errors. Full turn uses T, reversal uses R.")
    for back in (False, True):
        for sector in (1, -1):
            p = coefficients(table, sector, back)
            R, T = probabilities(p, ZERO)
            error = R if back else T
            bracket = decimal_bracket(error, 14 if back else 28)
            count = certify(p, back)
            print("reversal" if back else "full turn", "s=%+d" % sector,
                  "at E0", bracket, "band subintervals", count)
    print("Certified on |E-sqrt(3)| <= 1/50 in both sectors")
    print("T(full turn) < 10^-14, R(reversal) < 1/101")
