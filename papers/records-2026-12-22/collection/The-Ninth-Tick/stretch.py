"""Checks for Stretch.md. Standard library only. No files or observational fits."""
from fractions import Fraction as Q
from math import degrees, exp, expm1, log, log1p, pi, sin, sqrt


# Each model returns u=mu/r, du/dz, L=ln T, L', L'', ln B and (ln B)'.
# z=L except in Schwarzschild, where z=mu/r. The spatial chart is isotropic.
def model(tag, z):
    if tag == "Schwarzschild":
        b = 2*log1p(z/2)
        return (z, 1, 3*log1p(z/2)-log1p(-z/2), 3/(2+z)+1/(2-z),
                -3/(2+z)**2+1/(2-z)**2, b, 2/(2+z))
    if tag.startswith("equal"):
        b, bp = z/2, .5
    elif tag.startswith("affine"):
        b, bp = log1p(expm1(z)/2), 1/(1+exp(-z))
    else:
        raise ValueError(tag)
    if tag == "equal-flux":
        u, up = z/2, .5
    elif tag == "affine-flux":
        u, up = (z-expm1(-z))/4, (1+exp(-z))/4
    else:
        # Kepler closure u = B(1-A^2)/2.
        u = -exp(b)*expm1(2*(b-z))/2
        up = bp*u + (1-bp)*exp(3*b-2*z)
    return u, up, z, 1, 0, b, bp


def invariants(tag, z):
    u, up, L, lp, _, b, bp = model(tag, z)
    A, B = exp(b-L), exp(b)
    H = 1/(1-u*bp/up)
    flux = A*B*(lp-bp)/up
    orbital = A*H*flux
    w = H*u*(lp-bp)/up
    assert abs(orbital-A*A*w*B/u) < 1.e-12
    if tag.startswith("equal"):
        assert abs(H-1-w) < 1.e-12
    if tag.endswith("flux") or tag == "Schwarzschild":
        assert abs(flux-1) < 1.e-12
    if tag.endswith("Kepler") or tag == "Schwarzschild":
        assert abs(orbital-1) < 1.e-12 and abs(A*A-1+2*u/B) < 1.e-12
    return flux, orbital


def radial(tag, y):
    # y=mu/(r T). Solve for the weak branch of the radial coordinate.
    z = y if tag == "Schwarzschild" else 2*y
    for _ in range(4):
        u, up, L, lp, _, _, _ = model(tag, z)
        z -= (u-y*exp(L))/(up-y*exp(L)*lp)
    u, up, L, lp, _, _, _ = model(tag, z)
    assert abs(u*exp(-L)-y) < 1.e-17
    v = u*lp/up
    return v/(1-v)


def bend(tag, x, n=512):
    # x=mu/impact parameter. Exact ray integral by composite Simpson.
    step = pi/(2*n)
    total = radial(tag, x)
    for i in range(1, n):
        total += (4 if i % 2 else 2)*radial(tag, x*sin(i*step))
    return 2*step*total/3


def coefficient(tag, x):
    return (bend(tag, x)-4*x)/(pi*x*x)


def light_circle(tag, lo, hi):
    def slope(z):
        u, up, _, lp, _, _, _ = model(tag, z)
        return u*lp/up
    assert slope(lo) < 1 < slope(hi)
    for _ in range(60):
        mid = (lo+hi)/2
        if slope(mid) < 1:
            lo = mid
        else:
            hi = mid
    z = (lo+hi)/2
    u, up, L, lp, _, b, _ = model(tag, z)
    h = .00001
    second = u/up * (slope(z+h)-slope(z-h))/(2*h)
    return exp(L)/u, sqrt(second), exp(L)


def weak(tag):
    # Exact q and tau from closed expressions at zero.
    q = {"equal": Q(0), "affine": Q(1, 8), "Schwarzschild": Q(-1, 32)}[tag.split("-")[0]]
    tau = {"equal": Q(0), "affine": Q(1), "Schwarzschild": Q(-1, 4)}[tag.split("-")[0]]
    beta = 1 + 4*q - tau/2
    assert beta == 1 and (4+tau)+2*beta == 6+8*q
    if tag != "Schwarzschild":
        beta_linear = 1 + 4*q - Q(-2, 2)
        assert beta_linear == (2 if q == 0 else Q(5, 2))
    # Independent nonlinear quadrature instead of substituting the expansion.
    est = 2*coefficient(tag, .00005)-coefficient(tag, .0001)
    assert abs(est-float(4+tau)) < 3.e-6
    return est


def main():
    for tag in ("equal-flux", "equal-Kepler", "affine-flux", "affine-Kepler", "Schwarzschild"):
        for z in (.001, .02, .15, .4, .6):
            flux, orbital = invariants(tag, z)
        if tag != "Schwarzschild":
            assert max(abs(flux-1), abs(orbital-1)) > .001
        else:
            assert abs(flux-orbital) < 1.e-12
        print(f"{tag:18s} quadratic bend / pi = {weak(tag):.9f}")
    circles = [("equal-flux", 2*exp(1), 1, exp(1)),
               ("equal-Kepler", 3*sqrt(3), sqrt(3)/2, 3),
               ("Schwarzschild", 3*sqrt(3), 1, 12*sqrt(3)-18)]
    for tag, b, rate, wait in circles:
        observed = light_circle(tag, .01, .75 if tag == "Schwarzschild" else 1.25)
        assert max(abs(a-c) for a, c in zip(observed, (b, rate, wait))) < 1.e-8
        print(f"{tag:18s} b/mu={b:.8f}, instability ratio={rate:.8f}, T={wait:.8f}")
    for tag in ("affine-flux", "affine-Kepler"):
        u, up, L, lp, _, b, _ = model(tag, log(2))
        assert u*lp/up < 1
        print(f"{tag:18s} T=2 endpoint R/mu={exp(b)/u:.8f}, optical slope={u*lp/up:.8f}")
    mu, radius = 1.32712440041279419e20/299792458**2, 6.957e8
    gap = degrees(pi*(mu/radius)**2/4)*3600*1.e6
    print(f"Nominal second-order gaps (microarcsec) {gap:.8f} and {5*gap:.8f}")
    assert .72 < gap < .74 and 3.6 < 5*gap < 3.7


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimisation.")
    main()
