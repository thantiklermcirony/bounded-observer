"""R268. A position test for a fast clock. Standard Python and NumPy only."""

from math import asin, acos, cos, pi, sin, sqrt

import numpy as np


def parameters(c, p, chi):
    s = sqrt(1 - c*c)
    a, d = c * sqrt(1 - p), s * sqrt(p) * cos(chi)
    assert 0 < d and a + d < 1
    m = 2*d / (sqrt((1+d)**2 - a*a) + sqrt((1-d)**2 - a*a))
    return a, d, m


def direct(c, p, chi, L):
    """Spatial propagation of both launch directions, for short controls."""
    s = sqrt(1 - c*c)
    coin = np.array([[c, s], [s, -c]])
    e = np.exp(1j * chi)
    hold = 1j * sqrt(p) * np.array([[0, e], [e.conjugate(), 0]]) @ coin
    state = np.eye(2, dtype=complex)[None, :, :]
    for t in range(L):
        new = np.zeros((2*t+3, 2, 2), dtype=complex)
        new[1:-1] += hold @ state
        shift = sqrt(1-p) * (coin @ state)
        new[2:, 0] += shift[:, 0]
        new[:-2, 1] += shift[:, 1]
        state = new
    return 0.5 * np.sum(abs(state)**2, axis=(1, 2))


def distribution(c, p, chi, L):
    """Exact finite flight up to floating point. FFT length exceeds 2L."""
    n = 1 << (2*L).bit_length()
    k = (2*pi/n) * np.arange(n)
    s = sqrt(1 - c*c)
    a, d, _ = parameters(c, p, chi)
    omega = np.arcsin(a*np.sin(k) + d)
    angle = L*omega
    # U = i sin(omega) I + H, H Hermitian, traceless, H^2 = cos^2(omega) I.
    # For even L the scalar coefficient is cos(L omega), for odd L i sin.
    # Overall phases in each orthogonal matrix component drop out.
    scalar, multiple = np.cos(angle), np.sin(angle)
    if L % 2:
        scalar, multiple = multiple, scalar
    multiple /= np.cos(omega)
    z = a*np.cos(k) - s*sqrt(p)*sin(chi)
    off = s*sqrt(1-p)*np.exp(1j*k) - 1j*c*sqrt(p)*np.exp(1j*chi)
    x = np.arange(-L, L+1)

    def weights(f):
        return abs(np.fft.fft(f)[x] / n)**2

    prob = weights(scalar) + weights(multiple*z)
    upper = weights(multiple*off)
    prob += 0.5 * (upper + upper[::-1])
    assert abs(prob.sum() - 1) < 5e-12
    return x, prob


def phase(m, u, L):
    r = np.sqrt(1 - u*u)
    return 2*L*(np.arcsin(m/r) - u*np.arctan(u*m/np.sqrt(r*r - m*m)))


def checks():
    tests = 0
    for c in (0.3, 0.6, 0.8):
        for p in (0.001, 0.07):
            for chi in (0, pi/3, -pi/4):
                a, d, m = parameters(c, p, chi)
                for L in (2, 7, 22, 31):
                    prob = distribution(c, p, chi, L)[1]
                    np.testing.assert_allclose(prob, direct(c, p, chi, L),
                                               atol=3e-14, rtol=0)
                    tests += 1
                # Independently solve for the positive-sine stationary root.
                for u in (-0.6*c, -0.2*c, 0, 0.2*c, 0.6*c):
                    def action(z):
                        disc = (a*a-u*u)*(1-u*u) + z*z*u*u
                        y = (z + sqrt(disc))/(1-u*u)
                        k = acos(u*sqrt(1-y*y)/a)
                        assert abs(y - a*sin(k) - z) < 1e-13
                        return asin(y) - u*k

                    assert abs(action(d)-action(-d)-phase(m, u, 1)) < 1e-13
    print(tests, "direct spatial probability arrays and 90 stationary phase splits agree")


def experiment(c, p, chi, L):
    x, prob = distribution(c, p, chi, L)
    _, d, m = parameters(c, p, chi)
    h = 2*L*d/sqrt(1-c*c)
    parity = 1 - 2*((x + L) % 2)
    v = x / L
    u = np.clip(v, -c, c)
    B = prob * parity
    simple = np.cos(h*np.sqrt(1-u*u))
    exact = np.cos(phase(m, u, L))
    sign = np.where(exact >= 0, 1, -1)
    # The most favourable bin signs for this distribution, with 12 fixed bins.
    bins = np.searchsorted(np.linspace(-c, c, 13)[1:-1], v)
    coarse = np.sum(abs(np.bincount(bins, weights=B)))
    changes = np.count_nonzero(sign[1:] != sign[:-1])
    stats = (np.sum(B), coarse, np.sum(B*simple), np.sum(B*exact),
             np.sum(B*sign), changes/h)
    print(f"{L:7d} {h:10.2f} {h*p:9.3f}" + "".join(f" {y:9.5f}" for y in stats))
    return stats


def critical(c, lam):
    k = 2*pi*np.arange(8192)/8192
    u = c*np.cos(k)/np.sqrt(1 - (c*np.sin(k))**2)
    f = (1-2*u*u) / (6*np.sqrt(1-u*u))
    return 0.5 * np.mean(np.cos(lam*f))


def detuning(c):
    L = 2**18 - 1
    p = 1/L
    m = parameters(c, p, 0)[2]
    x, prob = distribution(c, p, 0, L)
    u = np.clip(x/L, -c, c)
    signed = prob * (1 - 2*((x + L) % 2))
    k = 2*pi*np.arange(8192)/8192
    r = sqrt(1-c*c)/np.sqrt(1 - (c*np.sin(k))**2)
    print("\nBright p=1/L, L=262143, sign filter with offset z=2L(m_hat-m)")
    print("     z    finite     limit")
    for z in (0, 1, 2, 3, 4):
        match = np.cos(phase(m + z/(2*L), u, L))
        observed = np.sum(signed * np.where(match >= 0, 1, -1))
        predicted = 2/pi * np.mean(np.cos(z*r))
        print(f"{z:6d} {observed:9.5f} {predicted:9.5f}")
        assert abs(observed - predicted) < 0.04


def main():
    checks()
    c = 0.8
    print("Unpolarized point launch, c=0.8. All values are synthetic.")
    print("Simple = parity times cos(h r), exact = parity times cos(Phi).")
    print("Sign = parity times sign(cos(Phi)). Clipped beyond |v|=c.")
    print("Bins = best parity correlation from 12 fixed contiguous bins.")
    print("Flips count changes of the sign mask before multiplying by parity.")
    for label, stay, chi, target in (
            ("p=1/L, chi=0", lambda L: 1/L, 0, 0.5),
            ("p=(15/L)^(2/3), chi=0", lambda L: (15/L)**(2/3), 0, critical(c, 30)),
            ("p=4/sqrt(L), chi=0", lambda L: 4/sqrt(L), 0, 0),
            ("p=2/sqrt(L), chi=pi/3", lambda L: 2/sqrt(L), pi/3, 0)):
        print("\n" + label)
        print("      L          h       h*p    parity      bins    simple     exact"
              "      sign   flips/h")
        for exponent in (12, 14, 16, 18):
            L = 2**exponent - 1
            stats = experiment(c, stay(L), chi, L)
        expected = (0, 0, target, 0.5, 2/pi, 2*(1-sqrt(1-c*c))/pi)
        print("limit                       " + "".join(f"{y:10.5f}" for y in expected))
        assert abs(stats[3] - 0.5) < 0.03
        assert abs(stats[4] - 2/pi) < 0.03
        assert abs(stats[5] - expected[5]) < 0.01
    detuning(c)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
