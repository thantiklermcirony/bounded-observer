"""Range-one clock. Direct site evolution and independent spectral checks."""

from math import acos, asin, cos, pi, sin, sqrt

import numpy as np


def blocks(c):
    s = sqrt(1 - c*c)
    return np.array([[c, s], [s, -c]]), np.array([[s, -c], [c, s]])


def step(c, k, h):
    coin, stay = blocks(c)
    shift = np.diag(np.exp(1j * np.array([k, -k])))
    return cos(h) * shift @ coin + 1j * sin(h) * stay


def phase(c, k, h):
    vals = np.linalg.eigvals(step(c, k, h))
    return np.angle(vals[np.argmax(vals.real)])


def slope(f):
    dh = 2e-5
    return (f(dh) - f(-dh)) / (2 * dh)


def spectral_check():
    count = 0
    for c in (.25, .5, .6, .8, .95):
        s = sqrt(1 - c*c)
        for h in (0., .17, -.2):
            assert abs(h) < acos(c)
            for k in np.linspace(-pi, pi, 25):
                U = step(c, k, h)
                np.testing.assert_allclose(U.conj().T @ U, np.eye(2), atol=3e-15)
                assert abs(np.linalg.det(U) + 1) < 3e-15
                assert abs(phase(c, k, h) - asin(c*sin(k)*cos(h) + s*sin(h))) < 1e-13
                v = slope(lambda x: phase(c, k+x, h))
                rate = slope(lambda x: phase(c, k, h+x))
                assert rate > 0 and abs(rate**2 + (v / cos(h))**2 - 1) < 2e-8
                count += 1
    print(f"PASS  unitarity, phase and rate identity at {count} parameter triples")
    print("Same speed v=0.4, two momenta in the positive band")
    print("  c    stay(+k)    stay(-k)    angle(+k)   angle(-k)")
    v = .4
    for c in (.5, .6, .8):
        k = acos(v * sqrt(1-c*c) / (c*sqrt(1-v*v)))
        stay = [slope(lambda h: phase(c, x, h)) for x in (k, -k)]
        angle = [slope(lambda h: phase(cos(acos(c)+h), x, 0.)) for x in (k, -k)]
        np.testing.assert_allclose(stay, sqrt(1-v*v), rtol=0, atol=2e-8)
        np.testing.assert_allclose(angle, np.array([-1, 1])*sqrt(1-(v/c)**2),
                                   rtol=0, atol=2e-8)
        print(f"{c:4.1f}  " + "  ".join(f"{z:10.7f}" for z in stay + angle))
    c, h = .8, .4
    secant = (phase(c, 0, h) - phase(c, 0, -h)) / (2*h)
    velocities = [slope(lambda x: phase(c, x, a)) for a in (-h, h)]
    assert abs(velocities[0] - velocities[1]) < 1e-8
    target = sqrt(1 - velocities[0]**2)
    assert secant < sqrt(1-c*c) < target
    print(f"Finite arms c={c}, h={h}, k=0   secant {secant:.7f}   "
          f"speed-one factor {target:.7f}")


def packet(n, c, T, band):
    # Positive Fourier exponent in the forward transform.
    k = 2*pi*np.fft.fftfreq(n)
    center = pi/4
    width = .8/sqrt(T)
    mask = np.abs(k - center) <= width
    assert mask.sum() >= 10 and 2 * width < pi
    psi = np.zeros((2, n), complex)
    for j in np.flatnonzero(mask):
        eig, cols = np.linalg.eig(step(c, k[j], 0.))
        vec = cols[:, np.argmax(band * eig.real)]
        psi[:, j] = vec * np.exp(-1j * np.angle(vec[0]))
    return np.fft.fft(psi / np.linalg.norm(psi), axis=1, norm="ortho")


def run_arms(psi, c, T, alpha):
    # The first index labels the two interferometer arms, minus then plus.
    coin, stay = blocks(c)
    h = alpha / (2*T)
    arms = np.stack((psi, psi))
    gains = (1j*sin(h)) * np.array([-1, 1])[:, None, None]
    for _ in range(T):
        out = coin @ arms
        out[:, 0] = np.roll(out[:, 0], 1, axis=1)
        out[:, 1] = np.roll(out[:, 1], -1, axis=1)
        arms = cos(h) * out + gains * (stay @ arms)
    np.testing.assert_allclose(np.sum(abs(arms)**2, axis=(1, 2)), 1, rtol=0, atol=2e-12)
    return np.vdot(arms[0], arms[1]), arms


def ramsey_check():
    n, c, alpha = 2048, .8, 1.7
    k = pi/4
    v = c*cos(k)/sqrt(1-c*c*sin(k)**2)
    target = np.exp(1j * alpha * sqrt(1-v*v))
    print(f"Site simulation, ring {n}, c={c}, k=pi/4, alpha={alpha}")
    print(" T      plus X      plus Y     minus Y    even X    even Y    wrong parity")
    for T in (31, 64, 128, 256):
        psi = packet(n, c, T, 1)
        plus, _ = run_arms(psi, c, T, alpha)
        minus, _ = run_arms(packet(n, c, T, -1), c, T, alpha)
        even = psi.copy()
        even[:, 1::2] = 0
        even /= np.linalg.norm(even)
        folded, arms = run_arms(even, c, T, alpha)
        parity = (-1.)**(np.arange(n) + T)
        np.testing.assert_allclose(arms[1], arms[0]*parity, atol=1e-12, rtol=0)
        wrong = np.sum(abs(arms[1, :, parity < 0])**2)
        assert abs(folded - (1 - 2*wrong)) < 2e-12
        assert abs(folded - plus.real) < 2e-12
        assert abs(minus - plus.conjugate()) < 2e-12
        assert abs(plus-target) < 1. / T
        print(f"{T:3d}   {plus.real:10.7f}  {plus.imag:10.7f}  {minus.imag:10.7f}"
              f"  {folded.real:9.6f}  {abs(folded.imag):8.6f}  {wrong:12.7f}")
    print(f"Target  {target.real:.7f}   {target.imag:.7f}     "
          f"wrong parity limit {(1-target.real)/2:.7f}")
    print("PASS  opposite signed phases and fixed-parity control")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    spectral_check()
    ramsey_check()
