"""Read rounded MICROSCOPE segment estimates and test the conditional links.

Python standard library only. Primary numerical inputs, in 1e-15 units, from
P. Touboul et al., Result of the MICROSCOPE weak equivalence principle test,
Class. Quantum Grav. 39, 204009 (2022), CC BY 4.0,
https://creativecommons.org/licenses/by/4.0/
https://doi.org/10.1088/1361-6382/ac84be and https://arxiv.org/pdf/2209.15488
Tables 6, 7, 10 and 11. Selected numerical columns, reordered, spins
marked explicitly. No sensor data, shifted signs or new mission fit.
"""
from fractions import Fraction as F
from math import sqrt

# Segment, spin, ADAM delta_x, corresponding stochastic s, total systematic b
SUEP = """
210   3 -29.2 13.1 1.8
212   3   9.5 11.9 1.0
218   3   6.7  8.1 1.1
234   3   5.9  8.3 1.0
236   3   2.6  6.6 1.2
238   3   5.8  6.4 1.2
252   3 -14.9  7.3 1.1
254   3 -14.1  7.0 1.5
256   3  -5.3  7.4 1.1
326-1 3 -16.3  9.6 1.6
326-2 3 -10.4 13.5 1.6
358   3  15.8 10.9 1.1
402   2  28.4 43.6 7.3
404   3   4.7  6.7 1.0
406   3   5.9 14.9 3.2
438   2 -23.4 24.6 5.5
442   2  -1.5 19.1 7.3
748   2 -23.4 24.6 7.3
750   3  66.9 38.4 7.3
"""
SUREF = """
120-1 2  -4.2 15.9 5.4
120-2 2 -15.1  8.3 5.4
174   2   8.0  4.2 4.0
176   2   1.8  4.5 4.7
294   3  -7.7  2.1 2.0
376-1 2  -4.1  6.5 3.7
376-2 2  -6.4  5.8 3.7
380-1 3   7.4  2.4 0.8
380-2 3   8.9  2.8 0.8
452   2  -4.8  4.1 2.1
454   2  -3.7  2.8 2.7
778-1 2  -8.1  4.7 3.0
778-2 2  -3.2  5.5 3.0
"""


def pool(rows):
    w = sum(1 / s**2 for _, _, _, s, _ in rows)
    mean = sum(x / s**2 for _, _, x, s, _ in rows) / w
    systematic = sum(b / s**2 for _, _, _, s, b in rows) / w
    return float(mean), sqrt(1 / w), float(systematic)


def summaries(name, raw, n):
    rows = [(i, int(j), F(x), F(s), F(b))
            for i, j, x, s, b in (line.split() for line in raw.strip().splitlines())]
    assert len(rows) == len({r[0] for r in rows}) == n
    assert all(j in (2, 3) and s > 0 and b > 0 for _, j, _, s, b in rows)
    for spin in (0, 2, 3):
        use = [r for r in rows if not spin or r[1] == spin]
        x, s, b = pool(use)
        label = f"V{spin}" if spin else "all"
        print(f"{name} {label}  n={len(use):2d}  mean={x:7.3f}  stat={s:6.3f}  sys={b:5.3f}")
        if not spin:
            # Statistical width from eq. (16) is increasing in every s_i.
            # Take the entire nearest-tenth rounding box, independently.
            lo, hi = [pool([(i, j, y, t+e, c) for i, j, y, t, c in rows])[1]
                      for e in (F(-1, 20), F(1, 20))]
            print(f"  stat from rounded inputs spans {lo:.5f} to {hi:.5f}")
            if name == "Ti/Pt":
                assert (round(x, 1), round(s, 1)) == (-1.8, 2.2)
                assert lo <= 2.2 <= hi and abs(b-1.5) < 0.06
            else:
                # The paper's simple weighted summary (not the global fit)
                # quotes a statistical width of 1.1 to one decimal place.
                assert hi < 1.05
                print("  Printed control's weighted stat 1.1 is outside rounding.")
    sessions = {r[0].split("-")[0] for r in rows}
    deleted = [(*pool([r for r in rows if r[0].split("-")[0] != i]), i) for i in sessions]
    low, high = min(deleted), max(deleted)
    worst = max(abs(x)/s for x, s, b, i in deleted)
    print(f"  omit a whole session ({len(deleted)} fits), "
          f"{low[0]:.3f} (omit {low[3]}) to {high[0]:.3f} (omit {high[3]})")
    print(f"  largest absolute deleted mean / remaining stat = {worst:.3f}")
    return worst


def ratio(a, b):
    return 2 * (a-b) / (a+b)


def add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def leg(z0, a, d, phi):
    # (energy, momentum) is also the transport label, in a fixed calibration.
    # Simpson quadrature is exact along these quadratic-potential legs.
    energy, k = a
    return -energy**2*d*(phi(z0)+4*phi(z0+k*d/2)+phi(z0+k*d))/6


def network(x, y, d, z, phi):
    p = add(x, y)
    b, c = z + y[1]*d, z + p[1]*d
    return (leg(z, add(p, y), d, phi) + leg(b, x, d, phi)
            - leg(z, p, d, phi) - leg(z, y, d, phi)
            - leg(b, p, d, phi) - leg(c, y, d, phi))


def model():
    # These constructed rational parameters are not estimates.
    n = 0
    a, b = F(7, 6), F(8, 9)
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = (F(2), F(i, 9)), (F(3), F(j, 9))
            det = x[0]*y[1] - y[0]*x[1]
            for d in [F(1, 9), F(1, 3), F(1)]:
                for K in [F(-1, 8), F(0), F(4, 5)]:
                    def signal(scale):
                        def phi(z):
                            return scale*(4-3*z+K*z*z/2)
                        out = network(x, y, d, F(1, 5), phi)
                        assert out == d**3*det**2*K*scale/6
                        return out
                    A, B = signal(a), signal(b)
                    if A+B:
                        assert ratio(A, B) == ratio(3*a, 3*b)
                        n += 1
    assert n == 276
    print("882 finite route integrals,",
          n, "nonzero comparisons, phase ratio equals acceleration ratio.")

    # A smooth velocity change away from a sampled interval. Only the
    # constant plateaux of the cutoff enter. The transition can be smooth.
    def anomaly(a):
        v = a[1] / a[0]
        if abs(v) <= F(1, 100):
            return 0
        assert abs(v) >= F(1, 50)
        return a[0]**2*v**4

    for s in [F(1, 11), F(1, 9), F(1, 8)]:
        x, y = (F(1), -s), (F(1), s)
        p = add(x, y)
        defect = anomaly(add(p, y)) + anomaly(x) - 2*anomaly(p) - 2*anomaly(y)
        assert defect == -8*s**4/9
    print("Three unsampled velocities reveal the predicted quartic defect.")

    # Ideal ballistic path under constant downward g. hbar = 1.
    def action(T):
        m, g = F(5), F(7)
        def integrand(t):
            z = g*t*(2*T-t)/2
            return m*((g*(T-t))**2/2 - g*z)
        return 2*T*(integrand(0)+4*integrand(T)+integrand(2*T))/6
    for T in [F(1, 5), F(2, 5), F(1)]:
        assert action(T) == -5*7**2*T**3/3 == 8*action(T/2)
    print("Supported reference in uniform gravity: cubic despite zero tidal term.")


def check_pdf(data):
    """Optional source cross-check with the cited journal copy and pdftotext."""
    import hashlib
    import re
    import subprocess
    digest = "79d0157e35096e58ba64b5b9b2a0abffaa7128beb2dcd1ed7e67b7a6a72a66f9"
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Expected the exact journal copy linked in Measured.md.")
    text = subprocess.check_output(
        ["pdftotext", "-layout", "-enc", "UTF-8", "-", "-"], input=data
    ).decode()
    estimates, budgets = {}, {}
    for line in text.splitlines():
        if not re.match(r"^\s*\d{3}", line):
            continue
        fields = line.replace("\N{MINUS SIGN}", "-").split()
        number = fields[0].strip("\N{ASTERISK OPERATOR}")
        spin = "3" if "\N{ASTERISK OPERATOR}" in fields[0] else "2"
        if len(fields) == 15 and "\N{PLUS-MINUS SIGN}" in fields:
            estimates[number] = spin, fields[4], fields[6]
        if len(fields) == 5 and fields[-2].count(".") == fields[-1].count(".") == 1:
            budgets[number] = spin, fields[-2], fields[-1]
    for row in (SUEP+SUREF).strip().splitlines():
        if row:
            key, spin, x, s, b = row.split()
            assert estimates[key] == (spin, x, s), key
            assert budgets[key] == (spin, b, s), key
    print("All 32 segment rows matched the published estimates and budgets.")


if __name__ == "__main__":
    import sys
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit("Use python -B Measured.py [journal.pdf] with assertions enabled.")
    if len(sys.argv) == 2:
        from pathlib import Path
        check_pdf(Path(sys.argv[1]).read_bytes())
    print("Published rounded segment summaries in units 1e-15")
    worst = summaries("Ti/Pt", SUEP, 19)
    assert worst < 1.20
    summaries("Pt/Pt", SUREF, 13)
    print("Separate official Ti/Pt global result: -1.5 +/- 2.3 (stat) +/- 1.5 (sys)")
    band = (-1.5-2*2.3-1.5, -1.5+2*2.3+1.5)
    print(f"Illustrative sensitivity range (two stat plus one sys): [{band[0]:.1f}, {band[1]:.1f}]")
    print("Exact model checks follow. No laboratory phase measurements used.")
    model()
