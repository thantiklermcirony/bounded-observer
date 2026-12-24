"""R78. Consequences of the common-gain hypothesis with exact rational bounds."""
from fractions import Fraction as Q
from math import log, cos, pi
from cmath import phase, exp

if not __debug__:
    raise RuntimeError("Enable assertions")


def cubic(g):
    return g * (1 + g*g)


def arms(g, b, drift=0.0):
    # Independent offsets, amplitudes and a common azimuth zero.
    answer = []
    for sign, offset, amp in [(1, 5, 0.47), (-1, 3, 1.63)]:
        def read(angle):
            return offset - amp*cos(angle - 0.31 - sign*b*(g-drift))
        answer.append(read(pi)-read(0) + 1j*(read(-pi/2)-read(pi/2)))
    z = answer[0]*answer[1].conjugate()
    return z/abs(z)


def residual(d, b, p):
    return d*p*(p*p+4*b*b) - 256*b**3


for k in range(-40, 41):
    if not k:
        continue
    g = Q(k, 20)
    d = 32/cubic(g)
    for b in [Q(1, 3), Q(69, 100)]:
        p = 2*b*g
        assert residual(d, b, p) == 0
        assert abs(arms(g, b)-exp(1j*float(p))) < 2e-14
        assert abs(float(p)) < pi
print("160 exact polynomial checks and simulated two-arm comparisons.")

# Deterministic ranges, no distribution of errors assumed.
dl, dh = Q(1579,100), Q(1621,100)
gl, gh = Q(993,1000), Q(1007,1000)
assert dh*cubic(gl) < 32 < dl*cubic(gh)
bl, bh = Q(690,1000), Q(697,1000)
eps = Q(503,10**6)
lo, hi = 2*bl*gl-eps, 2*bh*gh+eps
assert Q(1369,1000) < lo < hi < Q(1405,1000)
print("Thermal fourth difference in [15.79, 16.21] implies gain in (0.993, 1.007).")
print(f"Conditional observed phase bounds {float(lo):.6f} to {float(hi):.6f} rad.")

# Construct a rival with a different underlying gain and identical effective gains.
b = log(2)
assert 32/cubic(Q(2)*Q(1,2)) == 16
assert abs(arms(2,b,drift=1)-arms(1,b)) < 1e-14
assert lo < phase(arms(1,b)) < hi
assert phase(arms(2,b)) > hi
print("Uncorrected gain 2 fails the phase window. Gain 2 with two hidden controls passes.")
