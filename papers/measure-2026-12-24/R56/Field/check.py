"""Rational checks for the signed wave momentum and cutoff transfer.

All assertions use integers and fractions. Decimal log lines are for display.
The signal calculation takes the cited R55 finite-mode enclosures as inputs.
"""
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

r, L = F(1, 50), F(1, 5)
b, a = F(47, 2), F(1, 200000)  # sender and receiver strengths
W = F(59, 32000)
assert 4**4 < (432 * 8 * W)**3  # maximum of v^(4/3) / (12(v+2)^2)
assert sum(F((-1)**i * comb(3, i), 2*i + 2) for i in range(4)) == F(1, 8)


def radial_moments():
    """M[2j] majorizes sum |k|^(2j) |S_k|^2 by using pi > 3."""
    c = [(-1)**i * comb(6, i) for i in range(7)]
    mass = sum(F(x, 2*i+3) for i, x in enumerate(c))
    assert mass == F(1024, 45045)
    result = {}
    for j in range(7):
        # Current polynomial is (radial Laplacian)^floor(j/2) of the shape.
        d = [2*i*x for i, x in enumerate(c)] if j % 2 else c
        p = 1 if j % 2 else 3
        norm = sum(F(x*y, 2*i+2*h+p)
                   for i, x in enumerate(d) for h, y in enumerate(d))
        result[2*j] = (L/r)**3 * norm / (12*mass**2 * r**(2*j))
        assert result[2*j] > 0
        if j % 2:
            c = [2*i*(2*i+1)*c[i] for i in range(1, len(c))]
    return result


M = radial_moments()
for j, value in M.items():
    print("M%d upper (exact)" % j, value)

# Entries bound the square roots of the sender and receiver mode sums.
caps = {0: (6729, F(65, 1000)), 2: (2126881, 26), 4: (759973317, 12008)}
for j, (B, A) in caps.items():
    assert (W*b)**4 * M[j+2] * M[j+4] < B**4
    assert (W*a*r**2)**4 * M[j+6] * M[j+8] < A**4
    print("sqrt moment", j, "sender <", B, "receiver <", A)
U, V = 4530*10**9, 578*10**15
assert sum(caps[0]) < 7000
assert sum(caps[2])**2 < U
assert sum(caps[4])**2 < V
mu, skew = 151000, 21400000000
assert (2*a*b*r**2*W**2*M[6])**2 < 3*mu**2
assert (2*a*b*r**2*W**2*M[8])**2 < 3*skew**2
print("Mean norm, contracted skew norm upper", mu, skew)
assert mu**2 + U < 4560*10**9
fourth = mu**4 + 4*mu*skew + F(10, 3)*mu**2*U + V + F(5, 3)*U**2
P2 = 5880*10**9
assert fourth < P2**2
print("Fourth moment upper", fourth)
print("Squared momentum vector norm upper", P2)
reference_mass = 10**24
assert F(P2, 2*reference_mass) == F("2.94e-12") < F("1e-5")
print("Integrated recoil upper at M = 10^24 and duration < 1: 2.94e-12")

for cut, limits, phase, loss in (
        (10**6, (F("8e-20"), F("8e-8"), 80000), F("4e-21"), F("2e-19")),
        (10**10, (F("8e-40"), F("8e-20"), 8), F("4e-49"), F("2e-39"))):
    for j, cap in zip((0, 2, 4), limits):
        tail = W**2*M[12]*(b+a*r**2*cut**2)**2 / cut**(9-j)
        assert tail < cap
        print("Tail", j, "at k >", cut, "(approximation to upper bound)", format(float(tail), ".9g"))
    assert 4*b*a*r**2*W**2*M[12] / cut**7 < phase
    assert 2*a**2*r**4*W**2*M[12] / cut**5 < loss


def atan_bounds(x):
    lo = sum((-1)**i * x**(2*i+1) / (2*i+1) for i in range(8))
    return lo, lo+x**17/17


l5, h5 = atan_bounds(F(1, 5))
l239, h239 = atan_bounds(F(1, 239))
pi_lo, pi_hi = 16*l5-4*h239, 16*h5-4*l239
assert 3 < pi_lo < pi_hi < 4 and 1200*pi_hi < 10**6

# R55 Base/Wave/results.txt, with the entire original remainder allowed.
g0, dg = F("37961318.00"), F("0.00741")
d0, dd = F("13369.5615"), F("0.0000696")  # minus the transfer
gt, dt = F("111.3221890")+F("2.14e-8"), F("0.02896801843")+F("4.32e-12")
assert 37961000 < g0-dg and g0+dg+gt < 37962000
assert F("13369.53") < d0-dd-dt and d0+dd+dt < F("13369.60")
delta = F("0.00014")
assert a*b*F("13369.60")-pi_lo/2 < delta
assert pi_hi/2-a*b*F("13369.53") < delta
x = 37962000*a*a
vmin = 1-x+x*x/2-x**3/6
assert 0 < x < 1 and 0 < vmin < 1
success = (1+vmin*(1-delta**2/2))/2
assert success > F("0.99952569")
print("Conditional ideal success lower (exact)", success)
print("Conditional ideal success above 0.99952569 for every radial cutoff >= 1200 pi or no cut.")
