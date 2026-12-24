"""R105 Sky. Published line summaries, not raw ALMA visibilities.
Requires Python 3.10+ and NumPy. No network, no optimizer.
"""
import csv
from fractions import Fraction as F
from math import hypot, log, sqrt
from pathlib import Path
import numpy as np


# S. Muller et al., https://arxiv.org/pdf/2105.08015 Tables 1, 2, A.1.
# Keep the published velocity and uncertainty integers in m/s.
with Path(__file__).with_name("methanol.csv").open(encoding="ascii") as src:
    rows = list(csv.reader(src))[1:]
visit, day, freq, k, energy, v, fit, cat = zip(*rows)
day, v, fit, cat = [list(map(int, col)) for col in [day, v, fit, cat]]
freq, k, energy = [list(map(F, col)) for col in [freq, k, energy]]
n = len(v)
assert n == 22 and len(set(freq)) == 16
C = 299792458
d = [F(C, 10**6)*a for a in k]  # m/s per ppm in the paper's sign convention
tags = sorted(set(visit))
index = {b: [i for i in range(n) if visit[i] == b] for b in tags}


def regression(catalog=cat, replay=True):
    x = np.column_stack([d, np.ones(n), day, energy,
                         [val/F("1885.82") for val in freq]]).astype(float)
    line = np.array(freq, dtype=float)
    errors = np.array(catalog, dtype=float)
    cov = np.diag(np.square(fit)+np.square(errors))
    shared = np.diag(np.square(fit)) + np.outer(errors, errors)*(line[:, None] == line)
    print("Methanol: ppm, residual-scaled standard error, reduced chi-square")
    for j, matrix, label in [(2,cov,"intercept"), (3,cov,"+ day"),
                             (4,cov,"+ lower energy"), (5,cov,"+ sky frequency"),
                             (4,shared,"day + energy, shared catalog"),
                             (5,shared,"all, shared catalog")]:
        L = np.linalg.cholesky(matrix)
        A = np.linalg.solve(L, x[:, :j])
        b = np.linalg.solve(L, v)
        P = np.linalg.pinv(A)
        coeff = P @ b
        chi = np.sum((b-A@coeff)**2)/(n-j)
        sd = sqrt(chi * (P[0] @ P[0]))
        print(f"{label:31s} {coeff[0]: .5f}  {sd:.5f}  {chi:.3f}")
        if replay and j == 4 and matrix is cov:
            print(f"day and energy slopes: {coeff[2]:.3f} m/s/d, {coeff[3]:.3f} m/s/K")
            assert abs(coeff[0]+.18) < .006 and abs(sd-.12) < .001
            assert 3.45 < chi < 3.5


# Three same-visit differences cancel two slopes. One-based CSV data rows.
LOW = [(8,10),(13,14),(17,20)]
HIGH = [(7,9),(7,10),(16,20)]
FAIL = [(7,8),(8,10),(13,14)]


def contrast(pairs, catalog=cat):
    for i,j in pairs:
        assert visit[i-1] == visit[j-1]
    def diff(col):
        return [col[i-1]-col[j-1] for i,j in pairs]
    def cross(a,b):
        return [a[i]*b[j]-a[j]*b[i] for i,j in [(1,2),(2,0),(0,1)]]
    weights = cross(diff(energy),diff(freq))
    def dot(col):
        return sum(a*b for a,b in zip(weights,diff(col)))
    if dot(d) < 0:
        weights = [-a for a in weights]
    assert dot(energy) == dot(freq) == 0 and dot(d)>0
    budget = sum(abs(a)*(fit[i-1]+fit[j-1]+catalog[i-1]+catalog[j-1])
                 for a,(i,j) in zip(weights,pairs))
    return dot(v), dot(d), budget, 2*sum(map(abs,weights)), weights, diff


def edge(pairs, sign, scale=3, extra=0, catalog=cat):
    observed, slope, width, cost, _, _ = contrast(pairs, catalog)
    return (observed + sign*(scale*width + extra*cost))/slope


def witness(pairs, sign, extra=0, catalog=cat):
    """Exact simultaneous fit. The active contrasts fix two slopes.
    Repeated catalog shifts must be identical in the two B4 visits.
    """
    ppm = edge(pairs, sign, extra=extra, catalog=catalog)
    _, _, _, _, weights, diff = contrast(pairs, catalog)
    rhs = []
    for pos,(i,j) in enumerate(pairs):
        radius = 3*(fit[i-1]+fit[j-1]+catalog[i-1]+catalog[j-1])+2*extra
        rhs.append(diff(v)[pos]-ppm*diff(d)[pos]
                   +sign*(1 if weights[pos]>0 else -1)*radius)
    a,b = diff(energy),diff(freq)
    det = a[0]*b[1]-a[1]*b[0]
    g = (rhs[0]*b[1]-rhs[1]*b[0])/det
    h = (rhs[1]*a[0]-rhs[0]*a[1])/det
    r = [v[i]-d[i]*ppm-g*energy[i]-h*freq[i] for i in range(n)]
    # Intersect the allowed offsets for each visit.
    q = [3*(fit[i]+catalog[i])+extra for i in range(n)]
    lower = {t:max(r[i]-q[i] for i in index[t]) for t in tags}
    upper = {t:min(r[i]+q[i] for i in index[t]) for t in tags}
    assert all(lower[t] <= upper[t] for t in tags)
    # Shared laboratory errors cancel in the between-visit differences.
    for i in range(6):
        assert freq[i] == freq[i+6]
    delta = max(lower["B4a"]-upper["B4b"],
                max(r[i]-r[i+6]-3*(fit[i]+fit[i+6])-2*extra for i in range(6)))
    offset = lower.copy()
    offset["B4b"] = max(lower["B4b"],lower["B4a"]-delta)
    offset["B4a"] = offset["B4b"]+delta
    assert all(lower[t] <= offset[t] <= upper[t] for t in tags)
    # Pick one admissible catalog error per line, then check every residual.
    lab = {}
    for i in range(n):
        x = freq[i]
        lab[x] = max(lab.get(x,-3*catalog[i]),r[i]-offset[visit[i]]-3*fit[i]-extra)
    for i in range(n):
        assert abs(lab[freq[i]]) <= 3*catalog[i]
        assert abs(r[i]-offset[visit[i]]-lab[freq[i]]) <= 3*fit[i]+extra
    return ppm


def bounded():
    print("\nExact box checks on the printed numbers (endpoints rounded for display)")
    low2, high2 = edge(LOW,-1,2), edge(FAIL,1,2)
    assert low2 > high2
    print(f"2x boxes fail: need m >= {float(low2):.6f} and <= {float(high2):.6f} ppm")
    lo,hi = witness(LOW,-1),witness(HIGH,1)
    print(f"3x boxes with shared catalog: [{float(lo):.9f}, {float(hi):.9f}] ppm")
    assert -2 < lo < -1 and 1 < hi < 2
    for pairs,sign in [(LOW,-1),(HIGH,1)]:
        observed,slope,width,cost,_,_ = contrast(pairs)
        m = 2*sign
        extra = (abs(observed-m*slope)-3*width)/cost
        assert extra > 0 and witness(pairs,sign,extra) == m
        print(f"minimum additional allowance at m={m:+d} ppm: {float(extra):.6f} m/s per row")


def calibration_check():
    # Table A.1 rest-frequency uncertainties in kHz, reordered to Table 2.
    # Compare c * sigma_z and c * sigma_z/(1+z) at the nominal redshift.
    khz = [12,11,11,10,50,50]*2 + [11,13,12,11,11,11,10,11,12,12]
    frac = [F(C*u, 1000)/r for u,r in zip(khz,freq)]
    assert len(frac) == n
    assert [round(value*F("1.88582")) for value in frac] == cat
    print("\nVelocity convention sensitivity, using Table A.1 rest frequencies")
    print(f"First line: tabulated {cat[0]} m/s, fractional {float(frac[0]):.5f} m/s")
    regression(frac, replay=False)
    lo = witness([(8,10),(13,14),(16,20)], -1, catalog=frac)
    hi = witness([(7,8),(13,14),(15,20)], 1, catalog=frac)
    assert -1 < lo < 0 < hi < 1
    print(f"3x fractional boxes with shared catalog: [{float(lo):.9f}, {float(hi):.9f}] ppm")


def radiation():
    # Kotani et al. arXiv:2509.20760 section 4, Fixsen arXiv:0911.1955.
    z1, tc, uc, t0, u0 = 1.88582, 5.13, .06, 2.72548, .00057
    ratio = tc/(t0*z1)
    rel = hypot(uc/tc, u0/t0)
    print("\nHCN and microwave background, fixed spectroscopic redshift")
    print(f"expected {t0*z1:.6f} K, ratio {ratio:.6f} +/- {ratio*rel:.6f}")
    print(f"effective beta {-log(ratio)/log(z1):.6f} +/- {rel/log(z1):.6f}")
    # Exact invariance under a common frequency and temperature scale shift.
    for gain in (F(1,2),F(1),F(3,2)):
        transfer = 1/(gain*F("1.88582"))
        thermal = gain*F("5.13")/F("2.72548")
        assert 1/(gain*transfer) == F("1.88582")
        assert thermal/gain == F("5.13")/F("2.72548")
        assert thermal*transfer == F("5.13")/F("2.72548")/F("1.88582")
    # Filzinger et al. arXiv:2301.03433 eqs 4,10. Lange et al. arXiv:2010.06620 p4.
    scale = -6.95*1.65e-10
    amplitude,unc = scale*(-2.4e-9),abs(scale)*3.0e-9
    print("\nLocal Yb+ E3/E2 annual cosine, using the published fit")
    print(f"ratio amplitude {amplitude:.4e} +/- {unc:.4e}")
    print(f"differential log triple at cosine maximum and half-year steps: "
          f"{-4*amplitude:.4e} +/- {4*unc:.4e}")


def sensitivity():
    print("\nIllustrative second standard, fixed comoving receiver, negligible load")
    # Worst-case independent logarithmic errors of equal size on each channel.
    for response in (0., 1.1, 2.):
        threshold = log(2)*abs(response-1)/(24*(abs(response)+1))
        print(f"response {response:.1f}: require individual log error < {threshold:.8f}")
        p, gain = -.45, .07
        a, b = p+gain,p+response*gain
        assert abs((response*a-b)/(response-1)-p)<1.e-14


def phase_count():
    # Rational synthetic samples. x weights are absorbed into g.
    cube_roots = [4, 3, 2, 1, 2, 3, 4]
    print("\nSynthetic cycle / frequency comparison (fixed receiver factor absorbed)")
    for gains in ([1]*7, [2, 9, 1000, 1, 13, 51, 3]):
        z = [a*g for a,g in zip(cube_roots,gains)]
        count = [a**3*g for a,g in zip(cube_roots,gains)]
        assert all(F(c,r) == a*a for c,r,a in zip(count,z,cube_roots))
        bins = [range(2),range(2,5),range(5,7)]
        readings = []
        for group in bins:
            value = F(sum(count[i] for i in group),sum(z[i] for i in group))
            local = [cube_roots[i]**2 for i in group]
            assert min(local) <= value <= max(local)
            readings.append(value)
        assert readings[0] > readings[1] < readings[2]
        print("window values", "  ".join(f"{float(x):.6f}" for x in readings))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    regression()
    bounded()
    calibration_check()
    radiation()
    sensitivity()
    phase_count()
    print("PASS")

