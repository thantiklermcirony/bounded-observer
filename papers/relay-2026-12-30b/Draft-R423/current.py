"""Synthetic R423 single-particle transport checks. NumPy and Python 3.11."""
from math import e, log, pi, sqrt
import numpy as np

H = 1 / 8
DRIVES = (-1/8, -1/32, 0.0, 1/32, 1/8, 7/8, 1.0, 9/8)


def constants():
    # Upper bounds after multiplying the analytic error by sqrt(tau).
    t = 10_000
    continuum = (8.5 + (35 + 2*log(t)) / sqrt(t)) / pi
    atom = sqrt(8) + 1 / (4*sqrt(t))
    assert continuum + atom + .01 < 6
    assert 2*e*(11/8) < 8
    loss = 6 / sqrt(15_000_000)
    low = 2*sqrt(2)/3 - loss*pi/H
    high = 8/53 + loss*pi/H
    assert .75 * low > 2/3 and high < .2
    print("Uniform bound checks")
    print("  scaled error upper %.6f < 6" % (continuum+atom+.01))
    print("  safe low %.6f and high %.6f in units h U/pi" % (.75*low, high))


def crossing(d, tau, count):
    # Trapezoidal Fourier integrals on the cut, plus the isolated pole.
    size = 1 << max(15, (4*count).bit_length())
    k = 2*pi*np.arange(size)/size
    b = 2*H*np.sin(k)
    trans = np.ones(size) if d == 0 else 1j*b / (d + 1j*b)
    cut = np.fft.ifft(trans * np.exp(-2j*H*tau*np.cos(k)))[1:count+1]
    if d != 0:
        root = sqrt(d*d + 4*H*H)
        w = np.sign(d) * 2*H/(root + abs(d))
        cut += abs(d)/root * np.exp(-1j*np.sign(d)*root*tau) * w**np.arange(1, count+1)
    current = np.mean(np.maximum(-b, 0)*abs(trans)**2)
    return cut, current


def direct(d, tau):
    # Full finite matrix, every launch column. Taylor degree 36 at tau <= 1.
    m = 100
    term = np.eye(2*m+1, m+1, dtype=complex)
    total = term.copy()
    for j in range(1, 37):
        nxt = np.zeros_like(term)
        nxt[1:] = H*term[:-1]
        nxt[:-1] += H*term[1:]
        nxt[m] += d*term[m]
        term = (-1j*tau/j)*nxt
        total += term
    assert (e*11/(8*37))**37 < 1e-30
    return total[m+1:]


def finite_check():
    for d in DRIVES:
        for tau in (0.75, 1.0):
            actual = direct(d, tau)
            kernel, _ = crossing(d, tau, 200)
            row, col = np.indices(actual.shape)
            expected = kernel[100 + row - col]
            assert np.max(abs(actual-expected)) < 1e-12
            assert abs(np.sum(abs(actual)**2)-np.sum(abs(expected)**2)) < 1e-12
    print("Direct 201-site check, all left-to-right entries")
    print("  8 settings x 2 times, kernel and mean discrepancies below 1e-12")


def large_check():
    print("Cut and pole calculation, units h U/pi")
    print("  U     low minimum   high maximum   max |mean/tau - current|")
    for u in (32, 128, 512, 2048):
        low_min, high_max, worst = 1e9, 0, 0
        for d in DRIVES:
            for tau in (.75*u, .875*u, u):
                n = int(8*tau)
                k, current = crossing(d, tau, n)
                value = np.sum(np.arange(1,n+1) * abs(k)**2)
                worst = max(worst, abs(value/tau - current))
                if abs(d) <= 1/8:
                    low_min = min(low_min, value*pi/(u*H))
                else:
                    high_max = max(high_max, value*pi/(u*H))
        print("%5d     %.6f       %.6f            %.8f" %
              (u, low_min, high_max, worst))
    assert low_min > 2/3 and high_max < 1/5 and worst < .001


if __name__ == "__main__":
    constants()
    finite_check()
    large_check()
