"""Exact rational replay of the estimates in README.md. Standard library only."""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import factorial


def sci(x):
    x = Q(x)
    with localcontext() as ctx:
        ctx.prec = 30
        return format(Decimal(x.numerator) / Decimal(x.denominator), ".7E")


W = 2**20
P = W**4
L = 9 * W
T = Q(1, 10_000)
z = Q(1, 2 * P)
h = Q(1, 20 * P)
lo, hi = Q("2.8"), Q("2.9")
band = Q(1024, P)
assert lo**2 < 8 - 4 * band < 8 + 4 * band < hi**2
assert 4 * band / (2 * lo) < Q("1e-8")
assert 4 * band / (2 * lo)**2 < Q("1e-8")
assert Q("1.5") * 4 / 2 + Q(1, P * L) < 4 and Q(4, L) < 1
assert 2 * lo * 3 / 4 - Q(4, P * L) > 4
assert lo * 3 / 4 > Q("2.09")
print("W, P, L", W, P, L)
print("Scale centre and radius", sci(z), sci(h))
print("Energy unit T/L and trial read error", sci(T / L), sci(T / (1000 * L)))

# In the matrix extension, sum of generator norms < 1/2 implies transfer < 2.
assert Q("0.4") + Q(90, 4 * P) / Q(".99") + 2 * T < Q("0.5")
assert Q("2.8") / 6 > Q(".45")
assert 16 * Q("2.9") / 2 < 5**2 and 16 * 6 * Q("2.9") < 18**2
assert Q(".45") * (W - 6 - Q(1, 2 * P)) / 2 > Q(".2") * W
assert 5**2 / Q(".2") == 125 and 2 * 5 * 18 / Q(".2") == 900
assert 125 * T / W < 1
ordinary = 900 * P * h * T / W
print("Matrix upper bound on width error, in T/L", ordinary * L / T)

# Moments of beta(s) = 35/32 (1-s^2)^3 for even powers.
def moment(n):
    return Q(35, 16) * sum(Q(c, n + 2 * j + 1) for j, c in enumerate([1, -3, 3, -1]))


assert (moment(0), moment(2), moment(4)) == (1, Q(1, 9), Q(1, 33))
assert max(Q(35, 32), Q(105, 16)) < 7
assert Q("1.26") == lo * P * (z - h)
assert Q("1.595") == hi * P * (z + h)
for v in [Q("1.26"), Q("1.595")]:
    assert v - v**3 / 6 > Q(".9")
r = 4 * T / lo
err = r / (1 - r)
assert err == Q(1, 6999) < Q(".0002")
square = err * (2 + err)
assert square < Q(".0005")
assert square + 1 / (4 * lo * P * L) < Q(".001")
assert (Q(".9") - err)**2 / Q(".501") > Q("1.5")
assert (1 + err)**2 / Q(".499") < Q("2.1")
width = (hi * P * h)**2 * moment(2)
assert width < Q(".0025")
assert Q(".0035") / Q(".499") < Q(".0071")
assert Q("2.1") * T / L < 1
absolute = Q(".0081")
assert absolute / Q("1.5") < Q(".0055")
assert Q("1.5") - absolute > Q("1.49")
assert (Q("2.1") + absolute) * T < Q(".001")
assert absolute * (2 / Q("1.49")**2 + 2 * T**2) < Q(".0074")
print("Scalar bound on width error, in T/L", Q(".0071"))
print("Scalar bound on |T F(reading)-1|", Q(".0074"))

# Sharper direct enclosure at T. Use theta = 2 sqrt(2) in both
# expectations, then account for the phase and other errors in budget.
cosine = sum(Q((-8)**j, factorial(2 * j)) for j in range(11))
cos_err = Q(8**11, factorial(22))
profile = sum(Q(1, factorial(2 * j)) * (-Q(".08"))**j * moment(2 * j)
              for j in range(3))
profile_err = Q(".08")**3 / factorial(6)
assert 0 < profile < 1
d = Q("2.1") * 4 * T / (2 * lo)
assert d < Q(".00016")
budget = err + d + d**3 / (6 * (4 * T / hi)) + (Q("2.1") + Q(".55")) * Q("1e-8")
assert budget < Q(".00037")
certificates = []
for name, factor, fudge, low, high in [
    ("Point", Q(1), Q(0), Q("1.9505"), Q("1.9522")),
    ("Bump ", profile, profile_err, Q("1.9463"), Q("1.9480")),
]:
    centre = 1 - cosine * factor
    total = cos_err + fudge + 2 * Q(".00037")
    assert low < centre - total < centre + total < high
    certificates.append((low, high))
    print(name, "shift bounds, in T/L", sci(low), sci(high))
(pt0, pt1), (b0, b1) = certificates
assert pt0 - b1 == Q(".0025") and pt1 - b0 == Q(".0059")
assert pt0 - b1 > 2 * Q(".001")
print("Point minus bump, energy bounds", sci((pt0 - b1) * T / L), sci((pt1 - b0) * T / L))

# Material cost. All checks refer to the positive finite bump alone.
assert 1 - band / 2 > Q(".99")
factor = T / (2 * P * h)
lever = (z + h) / h
one = factor * 7 * lever
two = factor * 7 * (lever + lever**2)
assert one == Q(".077") and two == Q(".924")
assert one < Q(".99") and 5 * one + two < 4 * Q(".99") and 2 * one + two < 8 * Q(".99")
stress = 64 * P * (1 + band / 2) * h**3 / (4**2 - h**2)
assert stress < Q(".00051") / P**2
print("At z = 4 the nonincreasing pressure bound caps T at", sci(stress))
print("Exact checks passed. No spectra or human observations were supplied.")
