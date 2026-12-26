"""R217. Thin Fourier layer of the fast field for a known synthetic source.

The source is Gaussian in the contracted coordinates with its centre
shifted to p=-1. It tests the multiplier in Halo.md, not the existence of
a nonlinear minimizing state. All displayed mass and lab-charge columns
are divided by a=h^2. Requires NumPy.
"""
from math import sqrt
import numpy as np
from numpy.polynomial.legendre import leggauss


def evaluate(h, count):
    """Integrate in transverse radius R and longitudinal frequency zeta."""
    nodes, weights = leggauss(count)
    radial = (4.5 * (nodes + 1))[:, None]
    # d^2 eta = 2*pi*R dR. Above R=9 the squared source has exp(-81) tails.
    wr = (4.5 * weights)[:, None] * (2 * np.pi * radial)
    r2 = radial**2
    b = sqrt(1 - h*h)
    totals = np.zeros(4)
    for inner in (True, False):
        if inner:
            # |zeta| <= 8, equivalently |p| <= 8h.
            t = 4*(nodes + 1)
            wt = 4*weights
        else:
            # Complement, mapped to a finite interval.
            x = (nodes + 1)/2
            scale = sqrt(8/h) if h else 8
            t = 8 + scale*x/(1-x)
            wt = scale*weights/(2*(1-x)**2)
        zeta = np.concatenate((-t, t))[None, :]
        weight = wr * np.concatenate((wt, wt))[None, :]
        p = h*zeta
        A = 1 + (p+b)**2 + r2
        D = 2 - h*h + 2*b*p + (3+h*h)*zeta**2 + 4*r2
        denom = A*D-1
        assert np.min(denom)>0
        fast = np.exp(-0.5*((p+1)**2 + r2))/denom
        K = (2+r2)*(2+3*zeta**2+4*r2)-1
        limit = np.exp(-0.5*(1+r2))/K
        mass = np.sum(weight * fast**2)
        totals[0] += mass
        if inner:
            totals[1] = mass
        totals[2] += np.sum(weight*(h-b*zeta)*fast**2)
        totals[3] += np.sum(weight*(1+zeta**2+r2)*(fast-limit)**2)
    totals[1] /= totals[0]
    totals[3] = sqrt(totals[3])
    if h==0:
        # Closed longitudinal integral of (C + D*zeta^2)^(-2).
        C = (2+r2)*(2+4*r2)-1
        D = 3*(2+r2)
        reduced = np.sum(wr*np.exp(-1-r2)*np.pi/(2*C**1.5*np.sqrt(D)))
        assert abs(reduced-totals[0])<1e-10
    return totals


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    print("Synthetic Gaussian source. Rotating rate omega=h. No nonlinear PDE fit.")
    print("h           M_v/a     |p|<=8h share       Q_v/a      H1 error v/h")
    values = []
    for h in (1/4, 1/8, 1/16, 1/32, 1/64, 1/128, 1/256, 1/512, 0.):
        coarse = evaluate(h, 96)
        row = evaluate(h, 192)
        assert np.max(abs(row-coarse)) < 2e-8
        if h==0:
            # Exact limit integrand is even. Avoid a signed zero in the log.
            assert abs(row[2])<1e-13 and row[3]<1e-13
            row[2:] = 0.
        print(f"{h:9.7f}",*(f"{x:13.8f}" for x in row))
        values.append(row)
    values = np.array(values)
    assert np.all(values[:,0] > 0) and np.all(values[:,1] > .99)
    assert np.all(np.diff(values[:,3])<0)
    assert abs(values[-2,0]/values[-1,0]-1) < 1e-4
    assert abs(values[-2,2]) < 1e-3
    print("96/192 nodes per coordinate agree within 2e-8 on all four columns.")
    print("Limiting mass agrees with analytic longitudinal integration within 1e-10.")
    print("h=0 evaluates the limiting multiplier. Grid agreement is a numerical check.")


if __name__ == "__main__":
    main()
