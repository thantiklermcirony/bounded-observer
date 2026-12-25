"""Offline replay. With a local copy of Goetz et al.'s PDF, also check vector coordinates."""

import hashlib
import math
from pathlib import Path
import re
import sys
import zlib


# Rogers et al. Tables 1 and 5. Responsivities in microvolts/watt.
# Power, thermal, force, relative expanded uncertainty of the comparison (%).
BEAM = ((0.5, 740.2, 740.9, 1.46),
        (1.0, 739.9, 744.3, 1.36),
        (1.5, 741.7, 745.9, 1.34),
        (2.0, 749.3, 754.6, 1.32))

# Goetz et al., Fig 6. PDF ordinates in points.
# Bottom, height, black, blue (first point of curve for H1y), red.
MIRRORS = {
    "H1x": (639.126, 93.853, 681.497, 686.145, 690.608),
    "H1y": (639.126, 93.853, 676.973, 696.906, 685.288),
    "H2x": (521.091, 93.852, 561.262, 575.875, 567.008),
    "H2y": (521.091, 93.852, 556.797, 579.726, 567.621),
}


def verify_source(file):
    """Match a specific publisher PDF. This is not a general PDF reader."""
    pdf = Path(file).read_bytes()
    assert hashlib.sha256(pdf).hexdigest() == (
        "c151401471f29b6d97e61531b9e4415dede960eae73a4f750d337a1f82a6b320")
    for match in re.finditer(rb"(?<!end)stream\r?\n(.*?)endstream", pdf, re.S):
        try:
            obj = zlib.decompress(match[1]).decode("latin-1")
        except zlib.error:
            continue
        if obj.count("(0.85)") != 4 or obj.count("[4.4022 4.4022 ]0 d") != 4:
            continue
        panels = obj.split("1 1 1 rg\r")[1:]
        assert len(panels) == 4
        for (name, expected), panel in zip(MIRRORS.items(), panels):
            bottom, height = map(float, panel.split()[:4][1::2])
            lines = panel.split("[4.4022 4.4022 ]0 d")[1].split("BT")[0]
            labels = re.search(r"\[\((H[12])\).*?\(([xy])-", panel)
            assert labels and "".join(labels.groups()) == name
            assert "0 0.27843 0.72549 RG" in lines and "0.83922 0.12941 0 RG" in lines
            y = tuple(map(float, re.findall(r"\r[\d.]+ ([\d.]+) m\r", lines)))
            assert (bottom, height, *y) == expected
            assert (lines.count(" l\r") > 3) == (name == "H1y")
        return
    raise AssertionError("Fig. 6 stream missing")


def beam():
    print("Rogers et al. Ratio of thermal to force responsivities")
    print("kW   q_eff     inverted comparison limits (k=2 widths)")
    for power, thermal, force, width_pct in BEAM:
        # Tabulated widths on the fractional discrepancy, used as additive widths.
        r = force / thermal
        w = width_pct / 100
        lo, hi = 1 / (r + w), 1 / (r - w)
        assert lo < 1 < hi
        print(f"{power:3.1f}  {1/r:.6f}  [{lo:.6f}, {hi:.6f}]")


def recoil():
    print("\nGoetz et al. Fig. 6 normalized coefficients, then frequency / pressure")
    print("arm   fringe    pressure  frequency   ratio      ratio^2")
    ratios = []
    for arm, (bottom, height, *ys) in MIRRORS.items():
        black, blue, red = [0.85 + 0.30 * (y - bottom) / height for y in ys]
        if arm == "H1y":
            print("H1y   excluded (curved single-beam response)")
            continue
        assert abs((black + blue + red) / 3 - 1) < 0.0002
        q = red / blue
        ratios.append(q)
        print(f"{arm}   {black:.5f}   {blue:.5f}   {red:.5f}     {q:.5f}    {q*q:.5f}")
    print(f"Spread max/min - 1 = {max(ratios)/min(ratios) - 1:.3%}")


def photons():
    # Migdall et al. Table 2, (correlated - conventional)/correlated, percent.
    data = [(-0.55, 1.6), (0.76, 1.5), (3.13, 1.6), (-0.83, 2.2)]
    a = sum(x for x, _ in data) / 400
    da = sum(y for _, y in data) / 400  # No 1/sqrt(4) reduction
    # Polyakov and Migdall, Eq. 4, Fig. 4 and Sec. 5. Dimensionless.
    b = db = 0.0014

    def short(x):
        return 1 / (1 - x)

    def long(x):
        return (2 - x) / (2 + x)

    print("\nTwo separate pair-count / substitution comparisons")
    print(f"633.2 nm difference {a:.6f}, mean width {da:.5f}, f_short {short(a):.6f}")
    print(f"~702 nm difference {b:.5f}, reported width {db:.5f}, f_long {long(b):.6f}")
    nominal = 702 / 633.2
    print(f"Nominal frequency ratio {nominal:.6f}")
    for k in (0, 1, 2):
        lo = short(a - k * da) / long(b - k * db)
        hi = short(a + k * da) / long(b + k * db)
        print(f"{k} width(s)  f ratio [{lo:.6f}, {hi:.6f}]  "
              f"energy ratio [{nominal*lo:.6f}, {nominal*hi:.6f}]")
        if k:
            assert lo < 1 < hi


def counterexample():
    # A multiplicative response change away from all calibration bands.
    def g(wavelength):
        x = (wavelength - 500) / 10
        return 1.0 if abs(x) >= 1 else 1 + 0.10 * (1 - x*x)**2

    for wavelength in (633.2, 702, 1047, 1058, 1068):
        assert g(wavelength) == 1
    for wavelength in (500, 750, 1125):
        energy, cp = 1.7, 1.8  # arbitrary units
        assert math.isclose(cp * g(wavelength) / (energy * g(wavelength)), cp / energy)
    ratio = 1.5
    plus = ratio * g(500) / g(750)
    minus = g(1125) / g(750) / ratio
    assert math.isclose(plus * minus, 1.1)
    print("\nIllustration only. Standard baseline with both E and p rescaled")
    print(f"Frequency product 1, energy gains {plus:.6f}, {minus:.6f}, product {plus*minus:.6f}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify_source(sys.argv[1])
    beam()
    recoil()
    photons()
    counterexample()
