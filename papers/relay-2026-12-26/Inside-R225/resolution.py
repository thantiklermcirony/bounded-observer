"""R225 Resolution.md. Synthetic checks with NumPy, no file writes.

Quadrature diagnostics are not rigorous error certificates.
"""
from itertools import combinations
from math import atan, cos, exp, log, pi, sin, sqrt
import numpy as np


def finite():
    # Example of the extent required by (3). The chosen point is on the
    # unit product shell. Y is the sum of all coordinates.
    a, b, C = 1., .25, 1.  # |t|+|u| <= |r|/2 keeps the angular patch mixed.
    d = (2*atan(b)/pi)*min(1., a, b*b/4)
    h = d/100000
    peak = 2*(16*h)**1.5/(3*sqrt(3*d))
    assert peak < 3*h/32 and 512*h < d
    y = np.array([h/100, h/100, 100/h, 100/h])
    omega, k, y0 = y[0]+y[1], y[0]-y[1], y.sum()
    s = min(1., y0)
    assert abs(y.prod()-1) < 1e-12
    assert omega/(s*h)+(k/(s*h))**2 < 1/16
    fraction = .01
    factor = 1+8*sqrt(2)*(C+3)
    T = 32*(log(factor/fraction)+1)/(s*h)
    L = s*T
    assert h*L > 8*log(16)
    bound = factor*exp(-h*L/32)
    assert bound < fraction
    # Check the two interpolation contributions before rounding constants.
    m = int((3*h*L/4)/(2*log(16)))
    analytic = (16.**m*exp(-3*h*L/4)
                + 2*sqrt(2)*(C+3)*exp(3*h*L/32)*4.**(-m))
    assert analytic*exp(h*L/16) <= bound
    print(f"Envelope a=C=1 and b=1/4: h={h:.7g}, Y0={y0:.7g},"
          f" |r| through {128*T:.7g}, allowed window mass <= {bound:.7g}")


def low_power(nodes, weights):
    # In dimension three use a smooth angular cap about n0=(1,1,1)/sqrt(3).
    # e=(1,1,-1)/sqrt(3) is mixed in sign. The radial density is Gamma(q,1).
    # Integrating radius exactly gives the factor (1-i R e.n)^(-q).
    q = 1.5
    c = cos(.18)
    z = c+(1-c)*(nodes+1)/2
    w = weights*np.exp(-(1-c)/(z-c))
    w /= w.sum()
    az = np.arange(128)*2*pi/128
    dots = z[:, None]/3+sqrt(8/9)*np.sqrt(1-z*z)[:, None]*np.cos(az)
    assert np.min(dots) > .1
    predicted = sin(pi*q/2)*(w @ np.mean(dots**(-q), axis=1))
    scaled = []
    for radius in (1.e3, 1.e5, 1.e7):
        val = w @ np.mean((1/radius-1j*dots)**(-q), axis=1)
        scaled.append(val.imag)
    assert abs(scaled[-1]-predicted) < .00001
    print("R^1.5 Im W on a mixed ray: "
          + ", ".join(f"{v:.7f}" for v in scaled)
          + f" towards {predicted:.7f}")


def pair(x, y, angle, nodes, weights, m=.8):
    # Logarithmic variable, truncated to [-6,6].
    t = np.exp(6*nodes+1j*angle)
    phase = -(1-1j*x)*t-(1-1j*y)*m*m/t
    return 6*(weights @ np.exp(phase))


def gapped(nodes, weights):
    point = [1.5, .6, -1., 2.1]
    norm = pair(0., 0., 0., nodes, weights).real
    forward = 1.
    for x, y in combinations(point, 2):
        value = pair(x, y, 0., nodes, weights)
        if x*y < 0:
            rotated = pair(x, y, np.sign(x)*pi/4, nodes, weights)
            assert abs(value-rotated) < 1.e-11
        forward *= value/norm
    assert abs(forward.imag) > 1.e-4
    print(f"Positive gapped continuum: normalized Im W={forward.imag:.9f}")


def shell(nodes, weights):
    # Fix two spectator frequencies to one. Their positive common damping
    # cancels from the normalized conditional transform.
    for p in (1, 3, 7):
        def value(x, y, angle):
            scale = 5/p
            u = scale*nodes+1j*angle
            phase = -4*np.cosh(p*u)+1j*(x*np.exp(u)+y*np.exp(-u))
            return scale*(weights @ np.exp(phase))
        norm = value(0., 0., 0.).real
        real_line = value(.97, -1.4, 0.)/norm
        deformed = value(.97, -1.4, pi/(4*p))/norm
        assert abs(real_line-deformed) < 1.e-11
        print(f"Unit shell p={p}, guaranteed exponent={p/(p+1):.3f},"
              f" conditional Im W={deformed.imag:.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    finite()
    rule = np.polynomial.legendre.leggauss(320)
    low_power(*rule)
    gapped(*rule)
    shell(*rule)
    print("Resolution checks passed.")
