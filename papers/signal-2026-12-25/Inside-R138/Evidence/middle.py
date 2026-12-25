"""Offline replay of two PSI PiM1 timing contrasts. Optional argument: the arXiv PDF."""
import hashlib
import math
from pathlib import Path
import re
import sys
import zlib

M = 105.6583755  # muon rest energy, MeV
C = 299792458  # m/s
EPS = 0.003

# Cline et al., arXiv:2109.09508. Vector coordinates in the original graphics.
# Fig 17. Triangle centres at -60,+60 mm and first/last vertices of the
# straight G4 lines. Each row gives x_low,x_high,y_low_min,y_low_max,
# y_high_min,y_high_max, G4 x1,y1,x2,y2, and y units per 100 ps.
FIG17 = {
    "mu": (62.0382, 248.639, 99.8275, 105.511, 45.8495, 51.533,
           62.9712, 106.629, 247.706, 43.8919, 13.54575),
    "pi": (345.503, 532.104, 120.115, 125.799, 31.4641, 37.1476,
           346.436, 121.765, 531.17, 34.708, 12.1199),
}
# Fig 16. x, triangle bottom/top, vertical error bar bottom/top.
# Keep both repeats at the highest setting.
FIG16 = ((64.6299, 44.205, 52.7302, 30.4563, 66.479),
         (246.047, 100.855, 109.38, 93.4757, 116.759),
         (246.047, 96.6604, 105.186, 91.2741, 110.572))


def verify_source(pdf):
    """Check coordinates against the pinned PDF without a PDF reader."""
    digest = "c8812f8df4fcd435529b17ecd420663576d91876189c45d10d52384e93ec2fbc"
    if hashlib.sha256(pdf).hexdigest() != digest:
        raise ValueError("Different PDF revision or encoding")
    figures = []
    for x in re.finditer(rb"(?<!end)stream\r?\n(.*?)endstream", pdf, re.S):
        try:
            text = zlib.decompress(x[1]).decode("latin-1")
        except zlib.error:
            continue
        if "64.6299 52.7302 l h f" in text or "62.0382 105.511 l h f" in text:
            figures.append(text)
    f16, f17 = figures
    for x, a, b, c, d in FIG16:
        assert f"{x} {b} l h f" in f16
        assert f"{x} {a} m {x} {c} l" in f16
        assert f"{x} {b} m {x} {d} l" in f16
    for name, (x, y, a, b, c, d, x1, y1, x2, y2, _) in FIG17.items():
        assert f"{x1} {y1} m" in f17 and f"{x2} {y2} l S" in f17
        for u, v, w in ((x, a, b), (y, c, d)):
            if name == "mu":
                assert f"{v} l {u} {w} l h f" in f17
            else:
                assert re.search(re.escape(f"{u} {v} m ") + r"[\d.]+ " +
                                 re.escape(f"{w} l "), f17)


def speed(p):
    return p / math.hypot(p, M)


def shape(p):
    y = 2*p/M - 3
    return y * max(0, 1-y*y)**2


def delay(p, length=22, eps=EPS):
    """Extra ps on a fixed trajectory of given rigidity, p in MeV/c."""
    u = speed(p)
    return length * 1e12 / C * (1/(u-12*eps*shape(p)) - 1/u)


def scan(p=160, length=22, dispersion=7, eps=EPS):
    # 6 cm / (cm per percentage point) / 100.
    r = 0.06 / dispersion
    return delay(p*(1+r), length, eps) - delay(p*(1-r), length, eps)


def clock_deviation(eps):
    z = 1.25
    y = 2*z - 3
    h = math.hypot(1, z) + eps*(1-y*y)**3
    u = speed(z*M) - 12*eps*shape(z*M)
    return 100*(1-z*(h-z*u)/u)


def contrast_floor(lo, hi, frac):
    """Lower bound in ps per unit epsilon, 0 <= epsilon <= 0.003.
    All lengths >=20 m and local momenta within frac of the indicated settings.
    """
    a, b = lo*(1+frac), hi*(1-frac)
    assert lo*(1-frac) > (3-1/math.sqrt(5))*M/2
    assert a < 1.5*M < b
    assert hi*(1+frac) < (3+1/math.sqrt(5))*M/2
    # shape increases on both intervals. For each sign, bound u0*u_eps above.
    low = -shape(a)/(speed(a)*(speed(a)+12*EPS))
    high = shape(b)/speed(hi*(1+frac))**2
    return 20e12 / C * 12 * (low+high)


def main():
    print("Fig 17. +60 minus -60 mm, ps. Linear G4 slope at the data separation.")
    for name, (x, y, a, b, c, d, x1, y1, x2, y2, scale) in FIG17.items():
        data = (c+d-a-b)/2*100/scale
        g4 = (y2-y1)*(y-x)/(x2-x1)*100/scale
        print(f"{name} data {data:.2f}   G4 {g4:.2f}   data-G4 {data-g4:+.2f}")
        if name == "mu":
            residual = data-g4
            assert 69 < residual < 70
            print(f"mu G4 plus nominal deformation {g4+scan():.2f}"
                  f"   remaining {residual-scan():+.2f}")
    print("Extra muon contrast in ps. Columns (m, cm/percent) = (20,7.5) (22,7) (24,6.5)")
    for p in (150, 155, 160, 165, 170):
        print(p, *(f"{scan(p,L,D):8.2f}" for L,D in ((20,7.5),(22,7),(24,6.5))))
    print("Fig 16. Conditional reading as magnet settings and timing residuals.")
    rows = []
    for x, a, b, c, d in FIG16:
        p = round(154 + (x-56.1176)*2/21.2806, 2)
        t = ((a+b)/2-85.0154)*20/16.4484
        err = (d-c)/2*20/16.4484
        print(f"{p:.2f} MeV/c   residual {t:+.2f} ps   plotted half-bar {err:.2f} ps")
        rows.append((p, t, err))
    lo, hi = rows[0][0], rows[1][0]
    assert (lo, hi) == (154.8, 171.85)
    largest = max(abs(t-rows[0][1]) for _, t, _ in rows[1:])
    bars = rows[0][2]+max(r[2] for r in rows[1:])
    assert largest <= 69 and bars <= 37
    print(f"Largest absolute contrast {largest:.2f} ps   largest sum of half-bars {bars:.2f} ps")
    print(f"Nominal shift {delay(hi)-delay(lo):.2f} ps   Q deficit {clock_deviation(EPS):.4f}%")
    for frac in (0.015, 0.020):
        k = contrast_floor(lo, hi, frac)
        lower = k*EPS
        eps_bound = (69 + 2*37 + 200)/k
        assert lower > 69 + 2*37 + 200
        print(f"+/-{frac:.1%} support   shift floor {lower:.2f} ps"
              f"   nuisance floor after 2 half-bars per end {lower-69-2*37:.2f} ps")
        print(f"  200 ps nuisance budget   epsilon ceiling {eps_bound:.8f}"
              f"   Q deficit ceiling {clock_deviation(eps_bound):.4f}%")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify_source(Path(sys.argv[1]).read_bytes())
    main()
