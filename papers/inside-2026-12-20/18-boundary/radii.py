"""Offline rational checks for the two-radius test. No experiment is loaded."""
from fractions import Fraction as F
import json
from math import comb, cos, factorial, sin
from pathlib import Path
import sys


R1, R2 = F(1), F(29, 5)
WIDTH, NOISE = F(1, 1000), F(1, 10000)
N = 32
ERR = F(6)**(2*N) / factorial(2*N+1)
assert ERR < F(1, 10**40)


def moment(k):
    """Mean y**(2k) with radial density (15/2)y²(1−y²)."""
    return F(15, (2*k+3)*(2*k+5))


def projected(k):
    """Mean |y cos(theta)| y**(2k), averaging over a uniform direction."""
    return F(15, 2*(2*k+4)*(2*k+6))


# Coefficients of 1 + 5u(1-u)(u² - 14u/15 + 7/39).
a, b = F(14, 15), F(7, 39)
ALT = (F(1), 5*b, -5*(a+b), 5*(1+a), F(-5))
BALL = (F(1),)


def average(poly, k=0, law=moment):
    return sum(c * law(k+i) for i, c in enumerate(poly))


def decreasing():
    """Bound -d[(1-u) ALT(u)]/du by Bernstein coefficients on each half."""
    p = ALT + (F(0),)
    d = [(i+1)*(p[i]-p[i+1]) for i in range(5)]
    co = [sum(d[k] * F(comb(i, k), comb(4, k)) for k in range(i+1))
          for i in range(5)]
    left, right = [], []
    while co:
        left.append(co[0])
        right.append(co[-1])
        co = [(s+t)/2 for s, t in zip(co, co[1:])]
    assert min(left + right) == F(4, 39)
    return [[str(x) for x in side] for side in (left, right[::-1])]


def evaluate(z, poly):
    """Sinc through degree 62, with absolute remainder at most ERR."""
    assert 0 <= z <= 6
    return sum((-1)**k * average(poly, k) * z**(2*k) / factorial(2*k+1)
               for k in range(N))


def trig(z):
    if z == 0:
        return 1.0
    z = float(z)
    return 15*((3-z*z)*sin(z)-3*z*cos(z)) / z**5


def tabulate(value, error=ERR):
    """Decimal enclosures. Only the final endpoints are rounded."""
    places = 12
    scale = 10**places
    def show(i):
        return f"{'-' if i < 0 else ''}{abs(i)//scale}.{abs(i)%scale:0{places}d}"
    lo = (value-error)*scale
    hi = (value+error)*scale
    return [show(lo.numerator // lo.denominator),
            show(-((-hi.numerator) // hi.denominator))]


def run():
    checks = decreasing()
    assert ALT[0] == sum(ALT) == 1
    assert [average(ALT, i) for i in range(2)] == [1, F(3, 7)]
    assert average(ALT, 2) > moment(2)
    lipschitz = [average(p, law=projected) for p in (BALL, ALT)]
    assert lipschitz == [F(5, 16), F(1363, 4368)]
    assert trig(0) == evaluate(0, BALL) == 1
    packet = [(1-WIDTH, F(3, 4)), (1+WIDTH, F(1, 4))]
    radii = [R1, R2]
    values = {}
    for r in [F(1)] + [freq for freq, _ in packet]:
        for p in (BALL, ALT):
            values[r, p] = [evaluate(r*R, p) for R in radii]
        for R, val in zip(radii, values[r, BALL]):
            assert abs(float(val)-trig(r*R)) < 1e-12
    def det(B, Y):
        return B[1]*Y[0]-B[0]*Y[1]
    base = values[1, BALL]
    results = {}
    for name, p, lip in zip(("ball", "alternative"), (BALL, ALT), lipschitz):
        single = values[1, p]
        central = det(base, single)
        # Each determinant uses two products of factors bounded by one.
        assert all(abs(f) < 1 for f in single)
        assert (central == 0 if name == "ball" else central + 6*ERR < F(-45, 10000))
        margins = [abs(y)-lip*R*WIDTH-NOISE for y, R in zip(single, radii)]
        assert min(margins) - ERR > F(25, 100000)
        assert single[0] > 0 and (single[1] > 0) == (name == "alternative")
        mixed = [sum(w*values[r, p][i] for r, w in packet) for i in range(2)]
        naive = det(base, mixed)
        cross = sum(w * det(values[r, BALL], values[r, p]) for r, w in packet)
        assert naive + 6*ERR < 0
        if name == "ball":
            assert cross == 0
        else:
            assert cross + 6*ERR < F(-45, 10000)
        results[name] = dict(
            projected_absolute_moment=str(lip),
            single=[tabulate(f) for f in single],
            single_residual=tabulate(central, 6*ERR),
            guaranteed_sign_margins=[tabulate(f) for f in margins],
            two_line=[tabulate(f) for f in mixed],
            two_line_naive_residual=tabulate(naive, 6*ERR),
            two_line_cross_residual=tabulate(cross, 6*ERR),
        )
    return dict(radii=[str(R) for R in radii], central_r="1", half_width=str(WIDTH),
                normalized_error=str(NOISE),
                lines=[[str(freq), str(weight)] for freq, weight in packet],
                bernstein=checks, moments=[str(average(ALT, i)) for i in range(3)],
                tests=results)


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use python -B radii.py [--record] with assertions enabled.")
    data = run()
    path = Path(__file__).with_suffix(".json")
    if sys.argv[1:]:
        path.write_bytes((json.dumps(data, indent=2)+"\n").encode())
    else:
        assert json.loads(path.read_bytes()) == data
    print("radii: verified ball and alternative, single frequency and unresolved pair")
