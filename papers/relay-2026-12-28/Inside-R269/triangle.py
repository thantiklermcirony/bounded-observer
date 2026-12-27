"""Three boxes from a finite cosine grid. Synthetic R269 check with NumPy."""

from math import acosh, cos, cosh, pi, sqrt

import numpy as np


C = 0.95
R = 0.9
TAU = 2 / R
WIDTH = 0.002
DELTA = 0.076
N = 112
BOXES = ((0.10, 0.19, 0.28), (0.735, 0.7975, 0.865), (0.925, 1.0, 1.075))
ALPHA = cosh(N * acosh(1 / cos(DELTA / 2))) ** -2


def geometry_checks():
    # Inflate for the gate width, including the unseen shift of velocity.
    drift = R * WIDTH / (1 - WIDTH)
    assert 4 * WIDTH + 5 * drift < 0.02
    low, mid, high = [(a - 0.02, b + 0.02) for a, _, b in BOXES]
    assert low[1] < mid[0] and mid[1] < high[0]
    bound = (high[1] - mid[0])**2 - (mid[0] - low[1])**2
    assert bound < 0
    for box in BOXES:
        lo, mid, hi = pi * np.sqrt(np.array(box) / 2)
        assert min(mid - lo, hi - mid, mid, pi - mid) > DELTA
    print(f"Gate r in [{R:.6f}, {R+drift:.6f}], shift at most {4*WIDTH+5*drift:.6f}")
    print(f"Inflated triangle determinant upper bound {bound:.6f}")


def grid(nr, ny):
    # r=u-v. The angle y removes the two inverse square-root edges.
    x, w = np.polynomial.legendre.leggauss(nr)
    dr = 0.5 * R * WIDTH / (1 - WIDTH)
    r = R + dr * (1 + x[:, None])
    y = pi * (np.arange(ny) + 0.5) / ny
    u = r/2 + (C-r/2) * np.cos(y)
    v = u - r
    measure = (dr * w[:, None] * pi/ny * 2*r*(1-C*C) / pi**2
               / ((1+u)*(1-v)*(1-u*u)*(1-v*v)*np.sqrt((C+u)*(C-v))))
    mass = measure.sum()
    t1 = (pi / sqrt(2) * R/r * np.sqrt(1-u*u)).ravel()
    t2 = (pi / sqrt(2) * R/r * np.sqrt(1-v*v)).ravel()
    modes = np.arange(N+1)
    first = np.cos(np.outer(t1, modes))
    second = np.cos(np.outer(t2, modes))
    scans = first.T @ ((measure.ravel() / mass)[:, None] * second)
    assert abs(scans[0, 0]-1) < 1e-12
    return mass, scans


def filters():
    # Q is a trigonometric polynomial of degree N, sampled beyond Nyquist.
    t = 2*pi*np.arange(2*N+1)/(2*N+1)
    z = np.cos(t/2)/cos(DELTA/2)
    a = np.ones_like(z)
    b = z
    for _ in range(1, N):
        a, b = b, 2*z*b-a
    q = ALPHA * b**2
    coeff = np.fft.rfft(q).real / len(t)
    coeff[1:] *= 2
    assert min(coeff) > -1e-12 and abs(sum(coeff)-1) < 1e-11
    centres = pi * np.sqrt(np.array([box[1] for box in BOXES]) / 2)
    return 2*np.cos(np.outer(centres, np.arange(N+1))) * coeff


def slices():
    # Two slices alone admit a nonquadratic common analytic rate.
    def curve(x):
        return 1 - (x + 0.01*np.sin(2*pi*x/0.3))**2

    print("Two-slice periodic impostor, maximum absolute conic residual on a mesh")
    for r in (0.3, 0.6, 0.3 + 0.3*sqrt(2)):
        u = np.linspace(r-C, C, 2001)
        a, b = curve(u), curve(u-r)
        defect = (a-b)**2 + 2*r*r*(a+b-2) + r**4
        peak = np.max(abs(defect))
        print(f"r={r:.9f}   {peak:.8f}")
        if r <= 0.6:
            assert peak < 2e-14
        else:
            assert peak > 0.001


def main():
    geometry_checks()
    mass, scan = grid(8, 512)
    mass2, refined = grid(12, 1024)
    err = np.max(abs(scan-refined))
    assert abs(mass2-mass) < 1e-12 and err < 1e-10
    w = filters()
    peaks = np.diag(w @ refined @ w[::-1].T)
    ceiling = 2*ALPHA*(1+ALPHA)
    margin = (min(peaks)-ceiling)/4
    assert margin > 0.0016
    print(f"Synthetic limiting gate probability per launch {mass:.10f}")
    print(f"{(N+1)**2} normalized settings, max quadrature change {err:.2e}")
    print("Three scores", " ".join(f"{x:.8f}" for x in peaks))
    print(f"No-mass ceiling {ceiling:.8f}")
    print(f"Sufficient uniform absolute scan error 0.0016, computed margin {margin:.8f}")
    slices()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
