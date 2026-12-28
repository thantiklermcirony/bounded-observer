"""R353. Reproduce the transport bounds and the finite Pauli-chain witness.
Python 3.9+, standard library. All threshold comparisons use fractions.
"""
from fractions import Fraction as F
from math import factorial, comb, acos, cos


def product(x, y):
    # Single Pauli multiplication, phase as exponent of i.
    if x == "I":
        return 0, y
    if y == "I":
        return 0, x
    if x == y:
        return 0, "I"
    return (1 if x+y in ("XY", "YZ", "ZX") else 3), next(
        z for z in "XYZ" if z != x and z != y)


def check_strings(d):
    """Verify the reduction by direct Pauli products on each coupling."""
    terms = ["X"+"I"*(d-1)] + [
        "I"*(r-2)+"ZX"+"I"*(d-r) for r in range(2, d+1)]
    strings = ["Y"*d] + ["I"*(j-1)+"Z"+"Y"*(d-j) for j in range(1, d+1)]
    for j, a in enumerate(strings):
        for r, term in enumerate(terms, 1):
            factors = [product(x, y) for x, y in zip(term, a)]
            phase = sum(v for v, _ in factors) % 4
            word = "".join(x for _, x in factors)
            if r == j:
                assert phase == 3 and word == strings[j-1]
            elif r == j+1:
                assert phase == 1 and word == strings[j+1]
            else:
                assert phase % 2 == 0


def step(v, b):
    """Expectation derivative in units J = 1. Signed edge 1 has weight b."""
    out = [F(0)] * len(v)
    for j in range(1, len(v)):
        k = 2 * (b if j == 1 else 1)
        out[j] += k * v[j - 1]
        out[j - 1] -= k * v[j]
    return out


def series(v, b, time, degree):
    terms = [v]
    for k in range(1, degree + 1):
        terms.append([x * time / k for x in step(terms[-1], b)])
    return terms


def evolve(v, b, time, degree):
    return list(map(sum, zip(*series(v, b, time, degree))))


def vector(d, j):
    return [F(i == j) for i in range(d + 1)]


def chain(d, degree=48):
    # Positive and negative signs give the same hit probability.
    e_0, e_d = vector(d, 0), vector(d, d)
    pre = evolve(e_d, 0, F(-1), degree)
    y = evolve(pre, 1, F(1), degree)[d]
    z = evolve(e_0, 1, F(1), degree)[d]
    assert evolve(pre, -1, F(1), degree)[d] == y
    assert evolve(e_0, -1, F(1), degree)[d] == -z
    terms = series(e_0, 1, F(1), d)
    assert all(v[d] == 0 for v in terms[:-1])
    assert terms[-1][d] == F(2**d, factorial(d))
    # Exact truncation bounds from ||B||_2 <= 4, ||exp(B)||_2 = 1.
    assert degree > 2
    r = F(4**(degree + 1), factorial(degree + 1)) / (1 - F(4, degree + 2))
    p = (1 + F(3, 5)*y + F(4, 5)*z) / 2
    error = (F(3, 5)*(2*r + r*r) + F(4, 5)*r) / 2
    assert 0 < p - error < p + error < 1
    return p, error


def tail(n, h, p):
    a, b = p.numerator, p.denominator - p.numerator
    term = comb(n, h) * a**h * b**(n-h)
    total = term
    for j in range(h, n):
        term, rest = divmod(term * (n-j) * a, (j+1) * b)
        assert rest == 0
        total += term
    return F(total, (a+b)**n)


def bound(d):
    delta = F(2**(d-1), factorial(d))
    assert delta < F(2, 5)  # below phi since sin(phi) = 1/sqrt(5)
    return (2 + delta)**2 / 5


def run():
    n, h = 23, 23
    target = F(1, 100)
    for d in range(1, 11):
        check_strings(d)
    print("Direct Pauli commutator checks passed for D=1,...,10.")
    print("R353 | c0 = 3/5, JT = 1, hits required = %d of %d" % (h, n))
    print("Baseline tail with zero leak: %.12f" % float(tail(n, h, F(4, 5))))
    print("D   Delta          angle upper   rational upper   chain p          chain tail")
    for d in range(5, 11):
        delta = F(2**(d-1), factorial(d))
        qa = cos(acos(.6)/2 - float(delta))**2  # display only
        qr = bound(d)
        p, err = chain(d)
        assert p + err < qr
        print("%d   %.9f    %.9f   %.9f      %.12f   %.12f"
              % (d, float(delta), qa, float(qr), float(p), float(tail(n, h, p))))
    p6, err = chain(6)
    q7 = bound(7)
    assert err < F(1, 10**32)
    assert tail(n, h, p6-err) > target > tail(n, h, q7)
    print("Absolute error for exact rational chain p before display < 1e-32")
    print("D=6 witnessed lower tail bound (rounded): %.12f" % float(tail(n, h, p6-err)))
    print("D=7 certified upper tail bound (rounded): %.12f" % float(tail(n, h, q7)))
    print("Exact comparisons passed: D=6 can exceed 1%, D=7 always below 1%.")
    # R352 original eight settings. The reference hit probability is 1/5.
    delta9 = F(2**8, factorial(9))
    p9 = (1 + 2*delta9)**2 / 5
    t9 = tail(2400, 530, p9)
    assert t9 < target
    print("R352 eight settings, D=9, rational upper p (rounded): %.12f" % float(p9))
    print("530+ of 2400 upper tail bound (rounded): %.12f" % float(t9))


if __name__ == "__main__":
    run()
