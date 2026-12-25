"""Offline replay of a sensitivity calculation on published ALIVE comparisons.

No raw laser frequencies are synthesized. See README.md for assumptions.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 40
PPM = D("1e-6")
# Kraemer et al., Metrologia 55 (2018), 268, Tables 1 and 2.
# Nominal eV gain, HVA100 and PT20 deviations, statistical width,
# one-sided alignment term. Last four columns in ppm.
ROWS = (
    ("5000", "-0.6", "6.4", "1.6", "0.5"),
    ("10000", "-2.9", "5.1", "2.4", "1.0"),
    ("15000", "1.8", "6.5", "0.4", "2.4"),
    ("19000", "0.7", "5.3", "1.8", "2.9"),
)
M_ATOM = D("39.962590865")
M_ELECTRON = D("0.0005485799090441")
REST_MHZ = D("761905012.599") - D("411042129.7763930")
# Sensitivity assumptions. The intervals cover either mass convention.
M_LO = D("37.1e9")
M_HI = D("37.3e9")
X_LO = D(13000)
X_HI = D(15000)
SCAN = D(1000)
TOL = 40 * PPM


def gain(x, mass):
    """rho for a head-on light beam, writing x as a frequency coordinate."""
    t = x / mass
    return 1 + t + (t * (2 + t)).sqrt()


def secant(x, d, mass):
    """Slope of x*rho(x) over [x, x+d]."""
    return ((x + d) * gain(x + d, mass) - x * gain(x, mass)) / d


def check_algebra():
    for m in [M_LO, M_HI]:
        for x in [D(0), X_LO, X_HI, D(35000)]:
            r = gain(x, m)
            assert abs(m * (r-1)**2 / (2*r) - x) < D("1e-28")
            beta = (r*r - 1) / (r*r + 1)
            assert abs(m * beta**2 / 2 - m * (1 - (1+x/m)**(-2)) / 2) < D("1e-27")


def replay():
    print("Probe line from Table 1 (MHz)", REST_MHZ)
    mass_shift = M_ELECTRON / M_ATOM / PPM
    print(f"One electron / neutral mass (ppm, binding neglected) {mass_shift:.4f}")
    print("Table 2. Last four columns in ppm, alignment is one-sided")
    print("  kV    HVA100    PT20   stat   alignment")
    for row in ROWS:
        v, hva, pt, stat, align = map(D, row)
        print(f"{v/1000:4.0f}   {hva:7.1f}  {pt:6.1f}  {stat:5.1f}     +{align:.1f}")
        # Verify that the chosen stress width is wider than this simple
        # sum of scales. This is not a probability calculation.
        scale = max(abs(hva), abs(pt)) + stat + align + 5 + D("0.58") + D("0.15")
        assert (scale + mass_shift * D("1.21")) * PPM < TOL

    print("\nSensitivity boxes only. All results in ppm except kV.")
    print("  kV   margin t  G-1 floor     G-1, reference box       allowed a-1        N miss <=")
    boxes = []
    for row in ROWS:
        v = D(row[0])
        low = v * D("0.99") * (1-TOL) - SCAN
        high = v * D("1.01") * (1+TOL) + SCAN
        assert low > 0
        t = TOL * v * D("1.01") / low
        floor = gain(low, M_HI) - 1
        assert floor > t
        g_lo = secant(X_LO, low, M_HI)
        g_hi = secant(X_HI, high, M_LO)
        a_lo, a_hi = (1-t)/g_hi, (1+t)/g_lo
        n_gap = 1 - (1+(X_HI+high)/M_LO)**(-3)
        assert 1 + floor <= g_lo <= g_hi
        assert n_gap < t and a_lo < a_hi < 1
        print(f"{v/1000:4.0f}   {t/PPM:7.2f}    {floor/PPM:8.2f}   "
              f"[{(g_lo-1)/PPM:7.2f}, {(g_hi-1)/PPM:7.2f}]  "
              f"[{(a_lo-1)/PPM:8.2f}, {(a_hi-1)/PPM:8.2f}]  {n_gap/PPM:5.2f}")
        boxes.append((a_lo, a_hi))
    gap = boxes[0][0] - boxes[-1][1]
    assert gap > 0
    print(f"\n5 vs 19 kV scale intervals: gap {gap/PPM:.2f} ppm.")
    print("All four rows reject the unscaled Galilean combination in these boxes.")
    print("The same comparison does not resolve the energy change alone.")


if __name__ == "__main__":
    check_algebra()
    replay()
