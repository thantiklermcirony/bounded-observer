"""R195. Two collider thresholds and rate checks. Python standard library."""
from decimal import Decimal as D, getcontext

getcontext().prec = 60
mass = D("0.00051099895")  # GeV
alpha = 1 / D("137.035999")
hbar_c = D("1.973269804e-16")  # GeV m
electron_cut = D(104)
beam = D("104.5")
photon_cut = D(300)
distance = D("0.78")  # m


def electron(p):
    return (mass**2 + p**2).sqrt()


def speed(k):
    """In the exact one-coefficient Maxwell model, c_e = 1."""
    return ((1 - k) / (1 + k)).sqrt()


def vacuum_threshold(r):
    assert 0 < r < 1
    return mass / (1 - r**2).sqrt()


def pair_threshold(r):
    assert r > 1
    return 2 * mass / (1 - 1 / r**2).sqrt()


# Invert both exact thresholds and compare to leading SME conversions.
x, y = (mass / electron_cut)**2, (2 * mass / photon_cut)**2
upper, lower = x / (2 - x), -y / (2 - y)
slow, fast = speed(upper), speed(lower)
assert abs(vacuum_threshold(slow) - electron_cut) < D("1e-40")
assert abs(pair_threshold(fast) - photon_cut) < D("1e-40")
assert format(x / 2, ".1e") == "1.2e-11"
assert format(-y / 2, ".1e") == "-5.8e-12"
assert abs(upper - x / 2) < D("2e-22") and abs(lower + y / 2) < D("2e-22")
print(f"Leading SME limits   {-y / 2:.9e} .. {x / 2:.9e}")
print(f"Exact Maxwell kappa  {lower:.14e} .. {upper:.14e}")
print(f"Speed ratio r        {slow:.16f} .. {fast:.16f}")

# Compare actual competitor energies, including equality at the two edges.
critical_p = slow * electron_cut
for factor in map(D, ["0.99", "1", "1.01"]):
    p = factor * critical_p
    # Min over k >= 0 occurs at max(0, p - critical_p).
    k = max(D(0), p - critical_p)
    delta = electron(p) - (electron(p - k) + slow * k)
    assert (delta > 0) == (factor > 1)
    assert (p / electron(p) > slow + D("1e-48")) == (factor > 1)
    p = factor * photon_cut / fast
    delta = fast * p - 2 * electron(p / 2)
    if factor == 1:
        assert abs(delta) < D("1e-48")
    else:
        assert (delta > 0) == (factor > 1)
print("Both minimum-energy comparisons passed below, at and above threshold.")

# Rate model from Hohensee et al., arXiv:0904.2031v1, Eqs. (9) and (12).
emission_rate = alpha * mass**2 * (beam - electron_cut)**2 / (2 * beam**3)
length_cm = 100 * hbar_c / emission_rate
assert 94 < length_cm < 96
print(f"LEP estimated 1/e length {length_cm:.4f} cm")


def survival(offset_kev):
    threshold = photon_cut - offset_kev * D("1e-6")
    u = (threshold / photon_cut)**2
    rate = (2 * alpha / 3 * photon_cut * (mass / threshold)**2
            * (1 - u).sqrt() * (2 + u))
    return (-distance * rate / hbar_c).exp()


errors = sum(D(z)**2 for z in ["0.461", "0.129", "0.078", "0.11"]).sqrt()
assert round(errors, 2) == D("0.50")
target = D("0.26")
lo, hi = D(0), D(1)
assert survival(lo) > target > survival(hi)
for _ in range(120):
    mid = (lo + hi) / 2
    if survival(mid) > target:
        lo = mid
    else:
        hi = mid
assert survival(lo) >= target >= survival(hi)
assert D("0.10") < lo < hi < D("0.11")
print(f"D0 quadrature relative error {errors:.6f}")
print(f"D0 survival at 0.1 keV below 300 GeV over 78 cm {survival(D('0.1')):.7f}")
print(f"D0 offset giving survival 0.26 over 78 cm {mid:.7f} keV")
