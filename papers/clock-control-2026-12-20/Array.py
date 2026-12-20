"""Three-mode pulse test in Array.md. Run python -B Array.py.

Exact Gaussian rationals. Modes are ordered central, plus, minus.
"""
from fractions import Fraction as Q
from math import prod


def z(a, b=0):
    return Q(a), Q(b)


zero, one, eye = z(0), z(1), z(0, 1)


def add(*terms):
    return tuple(sum(x) for x in zip(*terms))


def mul(*terms):
    a, b = one
    for x, y in terms:
        a, b = a*x - b*y, a*y + b*x
    return a, b


def bar(w):
    return w[0], -w[1]


def div(v, w):
    return mul(v, bar(w), z(1 / sum(t*t for t in w)))


def sub(v, w):
    return add(v, mul(z(-1), w))


def size(v):
    return sum(map(abs, v))


def unit(q):
    a = z(1, q/2)
    return div(bar(a), a)


def pulse(delta, sign):
    # sign is 0, 1, -1 for k2 = 0, pi/2, -pi/2 respectively.
    # d2/d1 = sign. J23 = -2 and J13 = -sign J23 for the bare pulse.
    c = 1 + sign**2
    phase = {0: eye, 1: z(-1), -1: one}[sign]
    a = add(z(4), mul(z(2*c*delta), phase))
    b = z(-8 + 2*c*(1 - 2*delta))
    assert 4*mul(a, bar(a))[0] > b[0]**2
    assert div(bar(a), a) == (unit(delta) if sign == 0 else one)
    f = [zero, div(z(-4*c), a)]
    for _ in range(10):
        f.append(div(sub(zero, add(mul(b, f[-1]), mul(bar(a), f[-2]))), a))
    # Reconstruct the two complementary electric entries, including drive.
    for n in range(len(f)-1):
        past = f[n-1] if n else zero
        p0f = add(mul(z(-1+2*delta), f[n]),
                  mul(z(-delta), phase, f[n+1]),
                  mul(z(-delta), bar(phase), past))
        j = z(-2) if n == 0 else zero
        e23 = sub(mul(z(-1), j), p0f)
        e13 = mul(z(-sign), e23)
        lhs = mul(z(4), add(f[n+1], mul(z(-2), f[n]), past))
        assert lhs == add(mul(z(-2), e23), mul(z(2*sign), e13))
    return f


def stamp(gain, u, v, sign):
    return mul(gain, *([eye]*((u + sign*v) % 4)))


def records(delta, start, double):
    """Two simultaneous taps with jitter, or one filtered tap with drift."""
    jitter = [(z(2, 1), 1, -1), (z(1, -1), -2, 3), (z(-1, 2), 0, 0)]
    result = []
    for sign in (0, 1, -1):
        f = pulse(delta, sign)
        # The fixed two-tap filter is different on each mode.
        h = [add(f[n], mul(z(Q(1, 3), Q(sign, 5)), f[n-1]))
             for n in range(1, len(f))]
        x = h[start:start+4]
        if double:
            # The older sample is buffered before the frame changes.
            frames = []
            for n, (g, u, v) in enumerate(jitter):
                factor = stamp(g, u, v, sign)
                frames.append((mul(factor, x[n+1]), mul(factor, x[n])))
        else:
            drift = stamp(z(Q(4, 5), Q(3, 5)), 1, 2, sign)
            y = [mul(v, *([drift]*n)) for n, v in enumerate(x)]
            frames = list(zip(y, y[1:]))
        result.append(frames)
    return result


def det(x, y):
    return sub(mul(x[0], y[1]), mul(x[1], y[0]))


def products(data, eta=Q(0)):
    """Cross products and absolute error bounds, in the complex 1-norm."""
    rows = []
    for frames in data:
        row = []
        for x, y in zip(frames, frames[1:]):
            err = eta*sum(size(t) for t in x+y) + 2*eta**2
            row.append((det(x, y), err))
        rows.append(row)
    if any(size(d) <= e for row in rows for d, e in row):
        return None

    def side(n):
        factors = [rows[0][n]]*2 + [r[1-n] for r in rows[1:]]
        v = mul(*(d for d, e in factors))
        err = prod(size(d)+e for d, e in factors) - prod(size(d) for d, e in factors)
        return v, err
    return side(1), side(0)


def accepts(pair, delta):
    (l, el), (r, er) = pair
    j = mul(unit(delta), unit(delta))
    return size(sub(l, mul(j, r))) <= el + size(j)*er


def test():
    count = 0
    for d in map(Q, ("-1/16", "-1/24", "0", "1/24", "1/16")):
        for double in (False, True):
            for n in range(8):
                measurements = records(d, n, double)
                exact = products(measurements)
                assert accepts(exact, d)
                assert accepts(exact, Q(0)) == (d == 0)
                count += 1
    print(count, "exact trials with three modes and two timing protocols.")

    d = -Q(1, 24)
    j = mul(unit(d), unit(d))
    gap = sub(j, one)
    assert mul(gap, bar(gap))[0] == Q(192, 2305)**2
    print("At delta = -1/24 the distance to the null on the unit circle is 192/2305.")

    eta = Q(1, 10**6)
    for d0 in (d, Q(0)):
        data = records(d0, 0, True)
        noisy = [[(add(a, z(eta)), sub(b, z(0, eta))) for a, b in seq]
                 for seq in data]
        pair = products(noisy, eta)
        assert pair and accepts(pair, d0)
        assert not accepts(pair, Q(0) if d0 else d)
        assert products(noisy, Q(100)) is None
    print("Error bounds separate two perturbed trials. Large uncertainty is inconclusive.")

    data = records(Q(0), 0, True)
    # One mode alone acquires a phase jump at the final frame.
    data[0][2] = tuple(mul(unit(d), v) for v in data[0][2])
    assert accepts(products(data), d) and not accepts(products(data), Q(0))
    # Loss of an independent channel must never count as agreement.
    data[0] = [(x, x) for x, y in data[0]]
    assert products(data) is None
    print("Mode-specific jitter fakes a shift. A rank-one channel yields no verdict.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    test()
