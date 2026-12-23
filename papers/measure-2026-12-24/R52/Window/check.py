"""R52. Exact rational checks for two continuous parameter boxes."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def corners(ks, ms, D):
    print(" k       m      eta          amplitude    late amplitude")
    for k, m in product(ks, ms):
        eta = (1152*k/(m**2*(1-9*k*k)**3)
               + 9*(1+k*k)**3*(1+F(3, 2)*(9*m/8)**3)/(64*k*k*m))/750000
        amp = k/(1-k*k-m) + (2+F(11, 7)*D)*eta
        late = amp+k/(4*m-1)
        assert F(11, 7)*eta < 1 and amp < D and late < F(".07")
        print(*(f"{float(v):.8g}" for v in (k, m, eta, amp, late)))


def read(D, lo, hi, smin, smax, cmax):
    # s(u)^2 = (1-u/sqrt(1+u^2))/2 decreases.
    assert 0 < lo < hi and 0 < smin < smax < F(".7")
    assert (1-2*smin**2)**2*(1+hi**2) > hi**2
    assert (1-2*smax**2)**2*(1+lo**2) < lo**2
    assert cmax**2 > 1-smin**2
    lower, upper = smin*(1-D**2)-D*cmax, smax+D*cmax
    assert lower > 0 and lower**2 > F(".2") and upper**2 < F(".3")
    print(f"Early p bounds {float(lower**2):.9f} and {float(upper**2):.9f}")


k0, k1 = F(".006"), F(".021")
m0, m1 = F(".42"), F(".54")
D = F(".0482")
assert F(9, 4)**2 > 5 and F(9, 8)*m1 < 1
assert 1-k1**2-m1 > 0 and 1-9*k1**2 > 0 and 4*m0 > 1
print("Calibrated box")
corners((k0, k1), (m0, m1), D)
lo, hi = F(".562"), F(".60")
read(D, lo, hi, F(".492"), F(".5051"), F(".871"))
assert F(".5773")**2 < F(1, 3) < F(".5774")**2
assert F(".5773")-F(".015") > lo and F(".5774")+F(".015") < hi
assert m1/(1-k1*k1-2*k1*hi) < F(".56")
assert 1+F(3, 2)*F(".56")**3 < F("1.3")
z = F(".02")*F("1.3")
assert z/(1-z*k1) < F(".03")
assert F(".07")**2 < F(".0053")
print("Relative b half-width 0.03 k, dimensionless time half-width 0.02 k")

print("Fixed read box")
ks, ms = (F(".0196"), F(".0204")), (F(".4998"), F(".5002"))
D = F(".044")
corners(ks, ms, D)
lo, hi = F(".554"), F(".608")
for k, m, x in product(ks, ms, [F(".512"), F(".5122")]):
    assert lo < (1-k*k-m/x)/(2*k) < hi
read(D, lo, hi, F(".49"), F(".508"), F(".872"))
print("Fixed read interval 0.512 <= x <= 0.5122")
print("Both boxes have late 1-p below 0.0049. Rational checks passed.")
