"""Reproduce Jets.md from published two-dimensional summaries, no pooled fit.
Python 3.10+ and NumPy. Displayed distances use a local Gaussian surrogate.
Run 'python jets.py' in this directory. No network, data files or RNG.
"""
import math
import numpy as np
from numpy.polynomial import Polynomial as Poly


def cov(sx, sy, rho):
    assert sx > 0 and sy > 0 and abs(rho) < 1
    return np.array([[sx*sx, rho*sx*sy], [rho*sx*sy, sy*sy]])


# OPAL, hep-ex/0101044, Tables 2 and 7. ALEPH, EPJ C 27, 1 (2003),
# sections 6.5 (combined rate and angles) and 6.6 (angles only).
# For section 6.6 the correlation is total. Never add the fits to one another.
fits = [
    ("OPAL", 2.25, .37, cov(.08, .04, .90) + cov(.136, .060, .38)),
    ("ALEPH", 2.17, .37, cov(.06, .02, .84) + cov(.09, .07, -.33)),
    ("ALEPH angular QCD", 2.27, .38,
     cov(math.hypot(.09, .08), math.hypot(.05, .07), -.15)),
    ("ALEPH angular QCD + massless gluino", 2.26, .15,
     cov(math.hypot(.08, .07), math.hypot(.06, .06), -.19)),
]


def curve(r):
    return np.array([2., r]) / (1-r*r)


def roots_on_segment(poly):
    return sorted(float(z.real) for z in poly.roots()
                  if abs(z.imag) < 1e-8 and 0 < z.real < .5)


def analyse(label, x, y, s):
    assert np.linalg.eigvalsh(s).min() > 0
    b = np.array([x, y])
    m = np.linalg.inv(s)
    print(label)
    print(f"  (x,y)=({x:.2f},{y:.2f})  Sxx,Sxy,Syy="
          f"{s[0,0]:.6f} {s[0,1]:+.6f} {s[1,1]:.6f}"
          f"  rho={s[0,1]/math.sqrt(s[0,0]*s[1,1]):+.5f}")

    def se(gradient):
        a = np.array(gradient)
        return math.sqrt(a @ s @ a)

    px = 1-2/x
    py = (2*y/x)**2
    ratio = 4*y/x  # (g_+ - g_-)/g_a
    h = x*x - 2*x - 4*y*y
    print(f"  p_x={px:.6f}  p_y={py:.6f}  gap ratio={ratio:.6f}"
          f"  linearized SE={se([-ratio/x, 4/x]):.6f}")
    print(f"  H={h:+.6f}  linearized SE={se([2*x-2, -8*y]):.6f}")

    def score(r):
        d = curve(r) - b
        return d @ m @ d

    # D^2 = L / Q^2. Inspect all stationary values, then find every crossing.
    t = Poly([0., 1.])
    q = 1-t*t
    u, v = 2-x*q, t-y*q
    ell = u*u*m[0, 0] + 2*u*v*m[0, 1] + v*v*m[1, 1]
    candidates = [0., .5] + roots_on_segment(ell.deriv()*q + 4*t*ell)
    r = min(candidates, key=score)
    min_d2 = score(r)
    grid = np.linspace(0, .5, 5001)
    dx, dy = 2/(1-grid**2)-x, grid/(1-grid**2)-y
    direct = m[0, 0]*dx**2 + 2*m[0, 1]*dx*dy + m[1, 1]*dy**2
    assert np.allclose(direct, ell(grid)/q(grid)**2, atol=1e-10)
    assert -1e-10 <= np.min(direct) - min_d2 < 1e-4
    print(f"  best p={r*r:.6f}  best gap ratio={2*r:.6f}  D2_min={min_d2:.6f}")
    for cut in (1., 3.841459):
        roots = roots_on_segment(ell - (min_d2 + cut)*q*q)
        assert all(abs(score(z)-min_d2-cut) < 1e-8 for z in roots)
        ends = [0., *roots, .5]
        bands = [(a*a, b*b) for a, b in zip(ends, ends[1:])
                 if score((a+b)/2) <= min_d2+cut]
        print(f"  delta D2 <= {cut:.6f}    p " +
              " or ".join(f"[{a:.6f},{b:.6f}]" for a, b in bands))
    print("  D2 at n=2,3,4,5,6,infinity  " +
          " ".join(f"{score(1/n):.6f}" for n in [2, 3, 4, 5, 6, math.inf]))

    # Unknown strictly positive multiplier of y in the predicted template.
    # Minimize over the ordinate at fixed r. Test the unconstrained minimizer.
    def free(r):
        a, z = curve(r)
        best_y = y + s[0, 1]/s[0, 0]*(a-x)
        k = best_y/z
        assert k > 0
        d = np.array([a-x, k*z-y])
        proj = (a-x)**2/s[0, 0]
        assert abs(d @ m @ d - proj) < 1e-10
        return proj, k

    def calibrated(n):
        a, z = curve(1/n)
        u, v = a-x, z*t-y
        return m[0, 0]*u*u + 2*m[0, 1]*u*v + m[1, 1]*v*v

    delta = calibrated(4) - calibrated(3)
    assert np.isclose(delta(1.), score(.25)-score(1/3))
    flips = [float(z.real) for z in delta.roots()
             if abs(z.imag) < 1e-8 and z.real > 0]
    assert all(delta(z*.9999)*delta(z*1.0001) < 0 for z in flips)
    print("  common k where n=3 and n=4 tie: " +
          ", ".join(f"{z:.6f}" for z in flips))
    d0, k0 = free(math.sqrt(px))
    assert abs(d0) < 1e-12
    print(f"  free y calibration: D2=0 at p_x, k={k0:.6f}")
    for n in (3, 4):
        dn, kn = free(1/n)
        print(f"    n={n}  D2={dn:.6f}  k={kn:.6f}")
    print()


for n in range(2, 101):
    a, b = curve(1/n)
    assert np.isclose(1-2/a, 1/n**2)
    assert np.isclose((2*b/a)**2, 1/n**2)
    assert np.isclose(4*b/a, 2/n)
    assert np.isclose(a*a-2*a-4*b*b, 0.)
for row in fits:
    analyse(*row)
print("PASS: identities, positive covariance, profiles, bands, calibration. No combination.")
