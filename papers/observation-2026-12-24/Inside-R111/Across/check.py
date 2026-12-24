"""Rational enclosures for the finite plateau experiment. Standard library."""
from fractions import Fraction as F
from math import isqrt

DEN = 10**10
N = 2000                   # T-step is 1/N
SAMPLES = (235, 238, 245, 254, 259, 270)    # thousandths of model coordinate time


def root(a, b):
    """Enclose square roots of the positive interval [a,b]."""
    assert 0 < a <= b

    def lower(x):
        return isqrt(x.numerator * DEN**2 // x.denominator)

    return F(lower(a), DEN), F(lower(b)+1, DEN)


def lengths(t):
    """Compute rational bounds on L^2 via a positive exponential series."""
    u = F(3, 20)*(t*t-9) + (t-3)/32
    assert 0 <= u < 1
    term = total = F(1)
    for j in range(1, 8):
        term *= u/j
        total += term
    # After term eight, the ratios are below 1/9.
    a = 4*t/3
    return a*total, a*(total + 2*term*u/8)


def fmt(x, up=False):
    a = x*10**7
    n = a.numerator // a.denominator if not up else -((-a.numerator) // a.denominator)
    return f"{n // 10**7}.{n % 10**7:07d}"


def show(x):
    return "[" + fmt(x[0]) + ", " + fmt(x[1], True) + "]"


def run():
    etas = (0, 1, 10, 12)
    data = {"tau": [], **{eta: [] for eta in etas}}
    for j in range(541):
        t = 3 + F(j, N)
        a, b = lengths(t)
        data["tau"].append(root(a, b))
        for eta in etas:
            data[eta].append(root(a/t-eta/(t*t*a), b/t-eta/(t*t*b)))
    assert data[0][-1][1] < F(4, 3)
    assert data["tau"][-1][1] < F(12, 5)
    print("step 1/2000   upper endpoint L and c0",
          show(data["tau"][-1]), show(data[0][-1]))

    def bound(key, j):
        # L and c_eta increase, so left and right sums enclose the integral.
        n = 2*j
        row = data[key]
        return (sum(lo for lo, hi in row[:n])/N,
                sum(hi for lo, hi in row[1:n+1])/N)

    for j in SAMPLES:
        print(f"T=3.{j}")
        for key in data:
            print(f"  {'tau' if key == 'tau' else 'rho'+str(key):5s}", show(bound(key, j)))
    dmin, dmax, w = F(2895, 10000), F(2905, 10000), F(6, 1000)
    assert bound("tau", 245)[1] < F(".532") < F(".550") < bound("tau", 254)[0]
    assert bound(1, 245)[0] > F(".29785") > dmax+w
    assert bound(10, 254)[1] < F(".28811") < dmin
    assert bound(12, 270)[0] > dmax+w
    assert bound(0, 238)[0] > dmax and bound("tau", 238)[1] < F(".515")
    assert bound(12, 259)[1] < dmin and bound("tau", 259)[0] > F(".563")
    print("Ideal front proper-time gap greater than 0.048")

    # Bounds for V, Duhamel remainder, and the inverse derivative.
    bp = F(3, 20)*F("3.27") + F(1, 64)
    g = 1 + 4*bp
    assert bp < F(".51") and g < F("3.1")
    dlog = F(".51") + F("3.1")/6
    ddlog = F(".15") + F(".6")/6 + 2*F("3.1")**2/9
    vmax = ddlog/2 + dlog**2/4
    assert vmax < F(3, 2)
    k = F(3, 2)*F(".36")**2/2
    assert k < F(".1") and (1-k/(1-k))*F(3, 8) > F(1, 3)
    print("V absolute upper bound", fmt(vmax, True), "  k upper bound", fmt(k, True))
    assert bound(0, 235)[1] < dmin
    # The sensitivity integrand decreases. Take its lower right sum.
    sensitivity = sum(data[0][j][0] / (2*(3+F(j, N))*data["tau"][j][1]**4)
                      for j in range(1, 471))/N
    assert sensitivity > F(".00215") and 3*F(".00215")**2 > F(1, 270)**2
    print("Sensitivity integral lower bound", fmt(sensitivity))
    assert F("3.27")*4/3 < F("2.1")**2
    assert 270*(F(".001")+F("2.1")*F(".0005")) < F(".56")

    def fraction(s):
        return s**4*(35-84*s+70*s**2-20*s**3)

    assert fraction(F(0)) == 0 and fraction(F(1)) == 1
    assert F(".15") < F(1, 6) < F(1, 3)-F(".15")
    assert fraction(F(".39")) < F(".282") and fraction(F(".52")) > F(".53")
    assert F("1/6") - F(".01") == F("5/9")*F(".282")
    assert F("1/6") + F(".01") == F("1/3")*F(".53")
    shift = F(".0005") + w*F(".065")
    assert shift == F(".00089")
    assert 270*(F(".001")+F("2.1")*shift) < F(".78")
    print("Ideal onset inverse error below 0.56 in eta units")
    print("Finite amplitude crossing inverse error below 0.78 in eta units")
    print("PASS")


if __name__ == "__main__":
    run()
