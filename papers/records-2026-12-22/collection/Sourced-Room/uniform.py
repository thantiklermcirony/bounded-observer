"""Uniform proper source on a spherical, K_ij = 0 initial patch.

Run with Python 3.10 or later. Lengths and integrated energies use 8 pi G = 1.
All integrals inside the solver omit the common angular factor 4 pi.
"""

from math import cos, pi, sin, sqrt
from typing import NamedTuple


class State(NamedTuple):
    r: float                 # area radius
    p: float                 # dr/dl
    chi: float               # equal-volume radius
    vol: float               # integral of r^2
    energy: float            # integral of rho r^2
    shift: float             # integral of Bhat^2 r^2 / 2
    shift_flux: float        # independent evaluation via the integrated volume
    mass: float              # integral of rho r^2 p
    p2: float                # integral of p^2


def start(a, w, s, ell):
    """Regular Taylor data through ell^6 in p and ell^7 in r, chi and integrals."""
    rho0 = (3*a*a + w*w)/2
    d = s*s/18
    u = -rho0/6               # p = 1 + u t + v t^2 + b t^3, t = ell^2
    v = u*u/6 - d/10
    z1 = -u/5                 # chi / r = 1 + z1 t + ...
    rho2 = d*(2*u/3 + 6*z1) + 6*a*a*z1*z1
    b = -(82*u*v/15 + rho2 + 2*d*u/3 + rho0*(2*v/5 + u*u/9))/14
    t = ell*ell
    r = ell*(1 + t*(u/3 + t*(v/5 + t*b/7)))
    p = 1 + t*(u + t*(v + t*b))
    vol = ell**3*(1/3 + t*(2*u/15 + t*((2*v/5 + u*u/9)/7
                                     + t*(2*b/7 + 2*u*v/15)/9)))
    chi = ell*(3*vol/ell**3)**(1/3)
    shift = d*ell**5*(1/5 + t*(4*u/3 + 6*z1)/7)
    energy = rho0*vol + shift + 6*a*a*z1*z1*ell**7/7
    p2 = ell*(1 + t*(2*u/3 + t*((u*u + 2*v)/5 + t*(2*b + 2*u*v)/7)))
    return State(r, p, chi, vol, energy, shift, shift, r*(1-p)*(1+p), p2)


def slope(y, a, w, s):
    r, p, chi = y[:3]
    z = chi/r
    rho_b = (s*r*z**3)**2/18
    rho = (a*a*(z**-4 + 2*z*z) + w*w)/2 + rho_b
    return State(p, ((1-p)*(1+p) - r*r*rho)/(2*r), z**-2, r*r,
                 r*r*rho, r*r*rho_b, (s*y.vol/r)**2/2, r*r*rho*p, p*p)


def step(y, h, args):
    def stage(dy, size):
        return State(*(val + size*rate for val, rate in zip(y, dy)))
    k1 = slope(y, *args)
    k2 = slope(stage(k1, h/2), *args)
    k3 = slope(stage(k2, h/2), *args)
    k4 = slope(stage(k3, h), *args)
    return State(*(val + h*(i+2*j+2*k+m)/6
                   for val, i, j, k, m in zip(y, k1, k2, k3, k4)))


def run(args, h, ell=1/64, boundary="turn"):
    """Stop at the first p = 0, ell = 1 or chi = 1, as requested."""
    a, w, s = args
    y = start(a, w, s, ell)
    gap = {"turn": lambda l, u: u.p, "length": lambda l, u: 1-l,
           "volume": lambda l, u: 1-u.chi}[boundary]
    limit = pi/2 * sqrt(6/(3*a*a + w*w))
    while ell < limit + h:
        z = step(y, h, args)
        if gap(ell + h, z) <= 0:
            lo, hi = 0., h
            for _ in range(50):
                mid = (lo + hi)/2
                if gap(ell + mid, step(y, mid, args)) > 0:
                    lo = mid
                else:
                    hi = mid
            return ell + hi, step(y, hi, args)
        if not (0 < z.p < y.p and z.chi/z.r > y.chi/y.r):
            raise ArithmeticError("Lost the increasing branch")
        ell, y = ell + h, z
    raise ArithmeticError("No boundary within the comparison interval")


def residual(ell, y):
    return max(abs(3*y.vol - y.chi**3),
               abs(y.mass - y.r*(1-y.p*y.p)),
               abs(y.energy - (ell + y.p2 - 2*y.r*y.p)),
               abs(y.shift - y.shift_flux))


def distance(first, second):
    l1, y1 = first
    l2, y2 = second
    return max(abs(l1-l2), *(abs(u-v) for u, v in zip(y1, y2)))


def check(condition, msg):
    if not condition:
        raise ArithmeticError(msg)


def report(s):
    args = (1, 1, s)
    print(f"\na = w = 1, s = {s}")
    print("   1/h      ell*          r*           chi*       max change    residual")
    last = None
    for n in (64, 128, 256, 512, 1024):
        ell, y = run(args, 1/n)
        change = distance(last, (ell, y)) if last else 0.
        shown = f"{change:.3g}" if last else "-"
        print(f"{n:6d}  {ell:12.9f}  {y.r:12.9f}  {y.chi:12.9f}"
              f"  {shown:>11s}  {residual(ell, y):10.3g}")
        last = (ell, y)
    check(max(change, residual(ell, y)) < 1e-9, "Grid refinement or integral error")
    seed_change = distance(last, run(args, 1/1024, ell=1/128))
    check(seed_change < 1e-9, "Centre sensitivity")
    check(distance(last, run((1, 1, -s), 1/1024)) == 0, "Sign reversal")
    left, right = (step(y, t, args).p for t in (-.001, .001))
    check(left > 0 > right and abs(y.p) < 1e-13, "Turn crossing")
    print(f"half-start change {seed_change:.3g}, p(ell* +/- .001) {left:.7f}, {right:.7f}")
    print("boundary       ell         r       chi       V         E        E_B"
          "  E/Eflat Rlength Rvolume Raverage")
    for boundary in ("length", "volume", "turn"):
        ell, y = run(args, 1/1024, boundary=boundary)
        check(residual(ell, y) < 1e-9, "Boundary residual")
        check(boundary == "turn" or y.p > 0, "Boundary outside increasing branch")
        flat = 2*y.chi**3/3 + s*s*y.chi**5/90
        check(y.energy > flat, "Equal-volume energy")
        factors = "       -       -       -"
        if s:
            length = 90*y.shift/(s*s*ell**5)
            volume = 90*y.shift/(s*s*y.chi**5)
            average = 30*y.shift/(s*s*y.vol*ell**2)
            check(volume > 1 and average > 1, "Shift energy comparisons")
            factors = f"{length:8.5f}{volume:8.5f}{average:9.5f}"
        print(f"{boundary:8s} {ell:9.6f} {y.r:9.6f} {y.chi:9.6f} {4*pi*y.vol:9.5f}"
              f" {4*pi*y.energy:9.5f} {4*pi*y.shift:9.5f} {y.energy/flat:7.5f} {factors}")


def main():
    # Exact pure-clock hemisphere with unit curvature.
    clock_error = 0.
    for boundary, t in (("length", 1.), ("turn", pi/2)):
        vol = t/2 - sin(2*t)/4
        exact = State(sin(t), cos(t), (3*vol)**(1/3), vol, 3*vol, 0., 0.,
                      sin(t)**3, t-vol)
        clock_error = max(clock_error, distance(run((0, sqrt(6), 0), 1/1024,
                                                   boundary=boundary), (t, exact)))
    check(clock_error < 1e-10, "Exact pure-clock hemisphere")
    print(f"Pure-clock max error at ell = 1 and first turn = {clock_error:.3g}")
    for s in (0, 1, 4, 8):
        report(s)
    print("\nAll numerical checks passed. Error estimates are empirical.")


if __name__ == "__main__":
    main()
