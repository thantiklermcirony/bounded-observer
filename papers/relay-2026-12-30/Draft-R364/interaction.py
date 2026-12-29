"""R364. Check the sharp curve from four independent calculations. Python 3.11+."""
from fractions import Fraction as F
from math import pi, cos, sin, sqrt, atan2, radians, degrees, exp, isclose

A = "00112233"


def angles(q):
    """u and v are angular errors on a stay and a flip."""
    assert 0 <= q <= pi / 4
    if q == pi / 4:
        return 0., 0.
    x = sin(2*q)
    u = atan2(cos(2*q), sqrt(3+x*x)+2*x)
    return u, pi/2-2*q-u


def envelope(q):
    u, v = angles(q)
    return cos(u)**12*cos(v)**4


def lap(q, phi, stays):
    return cos(max(0., phi-q))**(2*stays)*cos(max(0., pi/2-phi-q))**(16-2*stays)


def move(z, u, v):
    """R on the left bit, increment on the four right phases. No normalization."""
    result = [0.]*8
    for j in range(4):
        angle = u if j < 3 else pi/2-v
        c, s = cos(angle), sin(angle)
        k = (j+1) % 4
        result[k] = c*z[j]-s*z[j+4]
        result[k+4] = s*z[j]+c*z[j+4]
    return result


def joint(z, symbol):
    return [a if s == symbol else 0. for a, s in zip(z, A)]


def history(u, v, start):
    """Actual unnormalized 105-read experiment. Every amplitude is propagated."""
    z = [float(i == start) for i in range(8)]
    for k in range(1, 105):
        z = joint(move(z, u, v), A[(start+k) % 8])
        if k == 8:
            training = sum(x*x for x in z)
    return training, sum(x*x for x in z)/training


def close(a, b):
    assert isclose(a, b, rel_tol=5e-12), (a, b)


def risk(q, tolerant=False):
    m = envelope(q)
    return min(1., 12*m**11 + 11*m**10) if tolerant else m**12


def invert(alpha, tolerant):
    lo, hi = 0., pi/4
    for _ in range(60):
        q = (lo+hi)/2
        if risk(q, tolerant) < alpha:
            lo = q
        else:
            hi = q
    return degrees(lo)


def check():
    for side, stays in [(2, 6), (1, 4)]:
        bits = [int(s) & side for s in A]
        assert sum(i == j for i, j in zip(bits, bits[1:]+bits[:1])) == stays
    for j in range(91):
        q = j*pi/360
        u, v = angles(q)
        phi = u+q
        m = envelope(q)
        assert abs(3*sin(u)*cos(v)-cos(u)*sin(v)) < 2e-14
        close(m, lap(q, phi, 6))
        assert m <= exp(-6*(pi/4-q)**2)+1e-14
        for stays in [4, 6]:
            grid = max(lap(q, i*pi/4096, stays) for i in range(2049))
            assert grid <= m+1e-14
            if stays == 6:
                assert grid > m-3e-6
        # Difference has Gram matrix (2 sin(q/2))^2 I.
        cols = []
        for j0 in range(8):
            z = [float(i == j0) for i in range(8)]
            diff = [a-b for a, b in zip(move(z, u, v), move(z, phi, pi/2-phi))]
            cols.append(diff)
            training, confirmation = history(u, v, j0)
            close(training, m)
            close(confirmation, m**12)
        for i, a in enumerate(cols):
            for k, b in enumerate(cols):
                assert abs(sum(x*y for x, y in zip(a, b))-(i == k)*4*sin(q/2)**2) < 3e-15
    print("91 angle settings, 728 actual training and confirmation tapes, 2 splits on the angle grid.")
    zero = F(3, 4)**6 * F(1, 4)**2
    close(envelope(0), float(zero))
    print("Product tick, sharp per lap:", zero, "twelve laps: %.8g" % float(zero**12))
    print("degrees    lap optimum     exact 12      tolerant upper")
    for degree in [0, 10, 15, 20, 22.5, 25, 30, 35, 40, 45]:
        q = radians(degree)
        print("%6g     %.8f      %.7g     %.7g" % (degree, envelope(q), risk(q), risk(q, True)))
    for alpha in [.05, .01, .001]:
        print("At %.3g, inverse in degrees, exact %.6f and tolerant %.6f" %
              (alpha, invert(alpha, False), invert(alpha, True)))
    # Rational bounds using pi > 3.14 and the first 19 terms of exp(x).
    def upper_exp_minus(x):
        term = total = F(1)
        for n in range(1, 19):
            term *= x/n
            total += term
        return 1/total
    p = F(314, 100)
    exact = upper_exp_minus(72*(p/12)**2)
    tol = 12*upper_exp_minus(66*(p/8)**2)+11*upper_exp_minus(60*(p/8)**2)
    assert exact < F(73, 10000) and tol < F(16, 10000)
    assert F(4, 27)**12 < exact
    assert 12*F(4, 27)**11+11*F(4, 27)**10 < tol
    print("Rational certificate: exact at pi/6 < 0.0073 and tolerant at pi/8 < 0.0016.")


if __name__ == "__main__":
    check()
