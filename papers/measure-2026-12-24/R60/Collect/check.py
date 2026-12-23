"""Exact bounds for the two retarded samples and smooth local pointer array.

No external modules. A polynomial temporal window is smoothed by a
nonnegative mollifier with unit integral. Convolution contracts both norms.
No discretization of the PDE or vacuum state enters these inequalities.
"""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def integral(power, n):
    # integral of u**power (1-u**2)**n on [-1,1]
    assert power % 2 == 0
    return sum(Q(2*(-1)**i*comb(n, i), power+1+2*i) for i in range(n+1))


def atan_pair(x):
    low = sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(10))
    return low, low+x**21/21


def show(x):
    return f"{float(x):.9g}"


pi_floor = Q("3.14")
assert pi_floor < 16*atan_pair(Q(1, 5))[0]-4*atan_pair(Q(1, 239))[1]
half = Q(3, 8)
mollifier = Q(1, 50)
radius = Q(1, 32)
assert Q("1.2")-1-radius > Q(1, 8)
assert Q("1.5")-Q("1.3") > Q(1, 8)
eps = half + mollifier + Q(1, 16) + radius
assert eps < Q(1, 2)
assert 3+eps < 4
print("Maximum coordinate error in retarded arms", eps,
      "and margin", Q(1, 2)-eps)
for center, target, reflected in [(Q(15, 16), 2, 0), (Q(47, 16), 4, -2)]:
    assert center+Q(1, 16)+1 == target
    assert 1-center-Q(1, 16) == reflected
    print("Sample center", center, "retarded branches", target, reflected)
assert 2*(Q(1, 2)+radius)**2 + (Q(7, 2)+radius)**2 < 4**2

normal = integral(0, 2)
assert normal == Q(16, 15)
J = 2*integral(0, 4)/(half*normal**2)
D = 2*16*integral(2, 2)/(half**3*normal**2)
assert J == Q(80, 21) and D == Q(5120, 63)
noise = Q("1.41")
assert J*D < (4*pi_floor*noise)**2
print("Squared L2 bounds j", J, "j'", D)
print("Probe variance coefficient <", noise)

# Sum over the doubled Neumann spectrum by infinity-norm shells.
trace = 1+Q(26, 16)+26*(Q(1, 64)+Q(1, 5*32))
assert trace < Q("3.2")
energy = trace*D/(8*pi_floor)
assert energy < Q("10.4") and trace/4 < Q("0.8")
print("Point variance multiplier <=", trace)
print("Controller initial energy / eta <", show(Q("0.8")))
print("Final added wave energy / eta <", show(Q("10.4")))

eta, mu = Q("1e-8"), Q("0.000854")
g = 4
variance = Q("2.4")**2/2 + (noise+Q(1, 2))/g**2
z_min = Q("4.93")
assert mu**2 > z_min**2 * eta*variance
# Mills bound. Lower-bound exp(z_min**2/2) by its positive series.
term = total = Q(1)
for i in range(1, 55):
    term *= z_min**2/(2*i)
    total += term
tail = Q("4.3e-7")
assert 2*pi_floor*(z_min*total*tail)**2 > 1
print("g = 4, total variance / eta <", variance,
      "z >", show(z_min), "error <", show(tail))
