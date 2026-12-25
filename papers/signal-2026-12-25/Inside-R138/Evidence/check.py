"""Offline calculations from published clock comparisons. Python 3, no packages."""
from itertools import product
from math import hypot, isclose, sqrt


# Bailey et al. (1977), Table 1, positive runs. All times in microseconds.
# Fit, loss, proton background, detector gain, corrected value, total width.
RUNS = ((64.406, .008, .006, .022, 64.442, .069),
        (64.295, .008, .044, .016, 64.363, .108))
# Published summaries. A from the rotation frequency, positive tau from Table 2.
A, DA = 29.327, .004
TAU, DTAU = 64.419, .058
# MuLan stopped positive muons (Webber et al.). Convert ps to microseconds.
REST, DREST = 2196980.3e-6, 2.2e-6

# Chou et al. Fig. 2 as tabulated in Cornelio et al., Table 6.
# rms speed in m/s and moving minus reference fractional shift in 1e-15.
AL = ((.55, -.018), (4.10, -.21), (8.60, -.43), (14.84, -1.54),
      (22.18, -2.92), (29.65, -4.82), (36.22, -7.36))


def muon():
    print("Positive muons. Times in microseconds")
    for fit, loss, bg, gain, corrected, width in RUNS:
        assert isclose(fit + loss + bg + gain, corrected)
        print(f"Run {fit:.3f} + {loss:.3f} + {bg:.3f} + {gain:.3f}"
              f" = {corrected:.3f} ({width:.3f})")
    norm = sum(r[-1]**-2 for r in RUNS)
    avg = sum(r[-2]*r[-1]**-2 for r in RUNS) / norm
    width = norm**-.5
    assert round(avg, 3) == TAU and round(width, 3) == DTAU
    print(f"Inverse-variance replay {avg:.6f} ({width:.6f})")
    q = A * REST / TAU
    dq = q * sqrt((DA/A)**2 + (DREST/REST)**2 + (DTAU/TAU)**2)
    print(f"A * tau_rest {A*REST:.7f}, measured {TAU:.3f}")
    print(f"Q = A * tau_rest / tau_lab {q:.9f}, propagated width {dq:.9f}"
          " (uncorrelated inputs only)")
    print(f"C / A {REST/TAU/A:.10f}")
    print("Sensitivity boxes. u* assumes energy current = c^2 times momentum.")
    for k in (0, 1, 2):
        qs, speeds = [], []
        for i, j, l in product((-k, k), repeat=3):
            a = A + i*DA
            c_rate = (REST + j*DREST) / (TAU + l*DTAU)
            qs.append(a*c_rate)
            speeds.append(sqrt(1-c_rate/a))
        bound = max(abs(1-sqrt(v))/(1+sqrt(v)) for v in qs)
        print(f"{k} width(s): Q [{min(qs):.9f}, {max(qs):.9f}], "
              f"u* [{min(speeds):.9f}, {max(speeds):.9f}], "
              f"log-slope bound {bound:.8f}")
        if k:
            assert min(qs) < 1 < max(qs)


def line(rows):
    n = len(rows)
    x0 = sum(x for x, _ in rows) / n
    y0 = sum(y for _, y in rows) / n
    slope = (sum((x-x0)*(y-y0) for x, y in rows)
             / sum((x-x0)**2 for x, _ in rows))
    return slope, y0 - slope*x0


def aluminium():
    print("\nAluminium clocks. Shifts in 1e-15")
    rows = []
    print("m/s    observed   quadratic   difference")
    for speed, obs in AL:
        theory = -.5e15 * (speed / 299792458)**2
        rows.append((theory, obs))
        print(f"{speed:5.2f}  {obs:8.3f}   {theory:9.5f}   {obs-theory:+9.5f}")
    slope, intercept = line(rows)
    loo = [line(rows[:i]+rows[i+1:])[0] for i in range(len(rows))]
    print(f"Free offset fit: slope {slope:.6f}, intercept {intercept:.6f}")
    print(f"Drop-one slopes [{min(loo):.6f}, {max(loo):.6f}]")
    fastest = max(v for v, _ in AL)
    # For harmonic motion <v^4> = 1.5 <v^2>^2.
    quartic = 3/16 * (fastest/299792458)**4
    print(f"At {fastest} m/s rms, harmonic quartic magnitude {quartic:.6e} fractional")
    print(f"Illustrative 36000-fold multiple {36000*quartic:.6e} fractional")


def test_family():
    print("\nCounterexample. Synthetic positive momenta, no beam data added.")
    print("z         h          u         C          Q          E v / (p c^2)")
    eps = .003
    assert 24*eps < 5**(-1.5) and 2/sqrt(5) + 12*eps < 1
    for z in (.1, 1., 1.25, 1.5, 1.75, 2., sqrt(A*A-1)):
        h = hypot(1, z)
        u = z/h
        t = 2*z - 3
        if abs(t) < 1:
            h += eps * (1-t*t)**3
            u -= eps * 12*t*(1-t*t)**2
        c_rate = h - z*u
        a = z/u
        q = a*c_rate
        current = h*u/z
        assert isclose(current, u*u + c_rate/a)
        assert isclose(h, (z*z + q)/a)
        err = z*u/h - z*z/(1+z*z)
        assert abs(err) <= abs(1-sqrt(q))/(1+sqrt(q)) + 2e-15
        if abs(t) >= 1:
            assert isclose(q, 1) and isclose(current, 1)
        if z == 1.25:
            assert current > 1.01
        print(f"{z:7.4f}   {h:8.5f}   {u:.6f}   {c_rate:.6f}   {q:.6f}   {current:.6f}")


if __name__ == "__main__":
    muon()
    aluminium()
    test_family()
