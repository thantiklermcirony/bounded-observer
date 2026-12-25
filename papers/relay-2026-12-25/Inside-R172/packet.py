"""Numerical checks for Packet.md. Python 3 and NumPy. No files, network or randomness."""
from fractions import Fraction
from math import comb, pi, sqrt

import numpy as np


def bounds():
    # lambda = I = 1, L = 6, U = (1-r^2)_+^4 and zero velocity
    eps, shots, b = 2.0**-48, 2**192, 24
    assert (8 / sqrt(7)) * (6 / 7)**3 < 2  # max radial derivative
    d = 2 * (8 * b)**4
    d1 = 2*(32*pi*(8*b)**4 + 6**3*(b**3/2)**4*eps**7)
    energy = sqrt(4*pi/3)*(3 + 2*b**3)
    dg = 8*(8*b)**3*energy
    dh = 18*(8*b)**4
    sob = sqrt(6*26*pi*pi/6)/(2*pi)**2
    fluct = sob*(dg*eps**7.5*shots + dh*6**1.5*d*eps**16*shots**2/2)
    phase = d1 * eps**9 * shots**2 / (2*6**3) + fluct
    reserve = 6**3 * (2 * pi)**2 / 2
    work = 2*pi*d1*eps**9 + 6**3*d*d*eps**16*shots
    assert b**2 * eps**2 * (1 + eps) < 1 and phase < pi / 4
    print("Bounds for eps = 2^-48, N = 2^192, lambda = I = 1, B = 24")
    print(f"Clock phase <= {phase:.6g}, reserve/(N eps^3) = {reserve/(shots*eps**3):.6g}")
    print(f"Work bound/eps^3 = {work/eps**3:.6g}")
    gap = (sqrt(10) + 2 * sqrt(13)) / 3 - 2 - sqrt(2)
    assert gap > 0
    floor = .995**3 * gap / sqrt(1/10+8/13)
    print(f"Derivative competitor, gap at unit load = {gap:.8f}, plateau floor = {floor:.8f}")
    assert floor > .05
    coeff = np.array([-1., 4., 4.])/9
    worst_case = 2/(3*sqrt(3))
    assert abs(np.linalg.norm(coeff-a.ravel()) - worst_case) < 1e-14
    loads = np.geomspace(1e-4, 1e6, 201)
    def h(x):
        return x*x/(1+np.hypot(1, x))
    assert np.all(h(coeff[:, None]*loads).sum(axis=0) <= h(loads))
    print(f"All-amplitudes energy budget, sharp worst-case relative error = {worst_case:.8f}")


def generator(x):
    return (np.roll(x, 1, axis=0) - np.roll(x, -1, axis=0)) / sqrt(3)


def rotation(x, c, s):
    mean = x.mean(axis=0)
    return mean + (x - mean) * c + generator(x) * s


a = np.array([-1., 2., 2.])[:, None] / 3
e1 = np.array([1., 0., 0.])[:, None]
integral4 = 4 * pi * float(sum(Fraction((-1)**j * comb(16, j), 2*j + 3) for j in range(17)))
prediction = ((a-a**3)/4).ravel()
shell = pi/2 * float(sum(Fraction((-1)**j * comb(16, j), 2*j + 5) for j in range(17)))


def impulse_limit():
    # integral over time of (1-K)/s^3, midpoint quadrature
    s = (np.arange(65536) + .5) / 65536
    z = np.clip(2*s - .5, 0, 1)
    angle = pi*z - np.sin(2*pi*z)/2
    return shell/(8*pi)*(16/27 + 2*np.mean(16/27*np.sin(1.5*angle)**2/s**3))


def odd_data(r):
    return r * np.maximum(1-r*r, 0)**4


def radial(end, resolution):
    """Solve one shot with odd radial 1D waves, dt = dr, zero outer data outside cone."""
    eps = 1 / end
    h = 1 / resolution
    r = h * np.arange(1, (end + 2)*resolution + 1)

    def free(t):
        return (odd_data(r+t) + odd_data(r-t)) / 2

    # y holds r times the two signal corrections divided by eps^4
    # and r times the clock deviation divided by eps^6.
    y = np.zeros((7, len(r)))
    prev = y.copy()
    max_eta = 0.
    impulse = 0.
    for j in range(end * resolution + 1):
        t = j*h
        linear = free(t)
        p = (e1*linear + eps**4*y[:3])/r
        q = (a*linear + eps**4*y[3:6])/r
        eta = eps**6*y[6]/r
        max_eta = max(max_eta, np.max(np.abs(eta)))
        z = np.clip(2*eps*t + eta/pi - .5, 0, 1)
        angle = pi*z - np.sin(2*pi*z)/2
        g = 1 - np.cos(2*pi*z)
        c, s = np.cos(angle), np.sin(angle)
        x = rotation(p, c, s)
        cube = x**3
        torque = -g*np.sum(cube*generator(x), axis=0)
        impulse += (4*pi*h*h/eps) * (torque @ (r*r))
        following = -h*h*r*np.vstack((rotation(cube, c, -s), q**3, -torque))
        if j == 0:
            following *= .5
        else:
            following -= prev
            following[:, 1:] += y[:, :-1]
            following[:, :-1] += y[:, 1:]
        if j < end*resolution:
            prev, y = y, following

    def residual(arr):
        return rotation(arr[:3], -1, 0) - arr[3:6]

    assert max_eta < pi / 4
    diff = np.diff(residual(y), prepend=0, axis=1)
    vel = residual((following-prev)/(2*h))
    kinetic = vel @ ((free(end+h) - free(end-h))/(2*h))
    spatial = diff @ np.diff(free(end), prepend=0)
    return (4*pi/integral4)*(h*kinetic + spatial/h), max_eta, impulse


if __name__ == "__main__":
    bounds()
    assert np.allclose(rotation(e1, -1, 0), a)
    assert abs(a.ravel() @ prediction - 4/27) < 1e-14
    print("Single shot, signed projection divided by eps^7 and integral of U^4")
    print("1/eps  1/h    port 1     port 2     port 3     max |eta|    impulse/eps^9")
    for end in (8, 16, 32):
        for resolution in (32, 64):
            proj, eta, impulse = radial(end, resolution)
            print(f"{end:5d}{resolution:5d} " + " ".join(f"{p:10.6f}" for p in proj) + f"    {eta:8.3g}   {impulse:.8g}")
            assert np.max(np.abs(proj - prediction)) < .005
    print("Limit      " + " ".join(f"{p:10.6f}" for p in prediction) + f"               {impulse_limit():.8g}")
    assert abs(impulse/impulse_limit() - 1) < .01
