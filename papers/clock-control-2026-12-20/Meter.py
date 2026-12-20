"""Exact checks for Meter.md. Run with python -B Meter.py."""
from fractions import Fraction as F
from itertools import permutations, product


# A pair of rational numbers represents the two measured quadratures.
def z(a, b=0):
    return F(a), F(b)


def add(*terms):
    return tuple(sum(row) for row in zip(*terms))


def mul(x, y):
    a, b = x
    c, d = y
    return z(a*c-b*d, a*d+b*c)


def div(x, y):
    a, b = y
    return mul(x, z(a/(a*a+b*b), -b/(a*a+b*b)))


zero = z(0)
P = [z(4), z(-6), z(4)]
Q = [z(0, -2), z(-4), z(0, 2)]


def coeff(e):
    return [add(p, mul(z(e), q)) for p, q in zip(P, Q)]


def rows(t):
    return [t+[zero], [zero]+t]


def determinant(matrix):
    total = zero
    for order in permutations(range(4)):
        inversions = sum(x > y for j, x in enumerate(order) for y in order[j+1:])
        term = z((-1)**inversions)
        for row, col in zip(matrix, order):
            term = mul(term, row[col])
        total = add(total, term)
    return total


def dot(row, v):
    assert len(row) == len(v)
    return add(*(mul(x, y) for x, y in zip(row, v)))


def pulse(e):
    # C[-1] = C[0] = 0. The source in the selected mode is -4 at tick zero.
    a, b, c = coeff(e)
    v = [zero, div(z(-4), c)]
    for _ in range(12):
        v.append(div(add(mul(a, v[-2]), mul(b, v[-1])), mul(z(-1), c)))
    assert dot([a, b, c], [zero]+v[:2]) == z(-4)
    return v


def observe(taps, v):
    return [add(*(mul(tap, v[n-j]) for j, tap in enumerate(taps) if j <= n))
            for n in range(len(v))]


def infer(window):
    p = [dot(r, window) for r in rows(P)]
    q = [dot(r, window) for r in rows(Q)]
    vals = {div(mul(z(-1), u), v) for u, v in zip(p, q) if v != zero}
    if not vals:
        assert not any(t != zero for t in window)
        return None
    assert len(vals) == 1
    e, = vals
    assert e[1] == 0 and all(dot(r, window) == zero for r in rows(coeff(e[0])))
    return e[0]


def test_windows():
    assert determinant(rows(P)+rows(Q)) == z(144)
    candidates = [F(-1, 16), F(-1, 24), F(0), F(1, 16)]
    for e, f in product(candidates, repeat=2):
        assert determinant(rows(coeff(e))+rows(coeff(f))) == z(144*(e-f)**2)
    triple = [z(3, 4), z(4), z(3, -4)]
    assert dot(P, triple) == dot(Q, triple) == zero
    count = 0
    for e in candidates:
        v = pulse(e)
        # Two taps fit the common triple, with all later reports constrained.
        h0 = div(triple[0], v[1])
        h1 = div(add(triple[1], mul(mul(z(-1), h0), v[2])), v[1])
        assert observe([h0, h1], v)[1:4] == triple
        # A detector matching the equation hides the entire free response.
        assert observe(coeff(e)[::-1], v) == [zero, z(-4)]+[zero]*(len(v)-2)
        for taps in ([z(1)], [h0, h1], [z(0, 2), z(-1, 1), z(2, -1)]):
            for lag in range(4):
                channel = [zero]*lag+taps
                y = observe(channel, v)
                for start in range(len(channel)-1, len(y)-3):
                    assert infer(y[start:start+4]) == e
                    count += 1
    print("Determinant 144. All four laws admit the same three samples.")
    print("Recovered the coefficient in", count, "four-sample windows.")
    print("An annihilating detector leaves only the delayed source.")


def test_spoof():
    e = F(-1, 24)
    shifted = pulse(e)
    assert div(shifted[2], shifted[1]) == z(F(672, 461), F(14, 461))
    g = z(F(2304, 2305), F(48, 2305))
    y = observe([g, mul(g, z(F(-39, 922), F(14, 461)))], pulse(F(0)))
    assert y[1:3] == shifted[1:3] and y[3] != shifted[3]
    assert infer(y[1:5]) == 0 and infer(shifted[1:5]) == e
    print("A two-tap detector mimics both first responses exactly, then fails.")


def test_selection():
    for setting in range(2):
        all_reports = [0, 1]
        kept = [r for r in all_reports if r == setting]
        assert len(kept) == 1 and kept[0] == setting
        assert F(sum(all_reports), len(all_reports)) == F(1, 2)
    print("Equal acceptance, perfect selected dependence, zero unconditional contrast.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    test_windows()
    test_spoof()
    test_selection()
