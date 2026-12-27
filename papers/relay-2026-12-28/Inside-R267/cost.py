"""Independent parity trials from a single site. No clock label."""

from math import ceil, cos, log, pi, sqrt

import numpy as np

from counts import walk, measurements


def direct(c, p, chi, horizon):
    """Propagate both launch columns in position space and test scalar parity."""
    U = walk(c, p, chi)
    state = np.eye(2, dtype=complex)[None, :, :]
    values = []
    for t in range(1, horizon+1):
        out = np.zeros((2*t+1, 2, 2), complex)
        for shift, block in U.items():
            out[1+shift:2*t+shift] += block @ state
        state = out
        # The site index in this array is x+t. Odd indices violate parity.
        odd = state[1::2].reshape(-1, 2)
        event = odd.conj().T @ odd
        prob = np.trace(event).real/2
        np.testing.assert_allclose(event, prob*np.eye(2), atol=2e-13, rtol=0)
        assert abs(np.sum(abs(state)**2)/2-1.) < 3e-13
        values.append(prob)
    return np.array(values)


def mesh(horizon):
    # The original parity integrand has Fourier degree at most twice the time.
    n = max(128, 1 << (2*horizon).bit_length())
    return 2*pi*np.arange(n)/n


def paired(c, p, chi, horizon, all_times=False):
    k = mesh(horizon)
    u = sqrt(1-p)*c*np.sin(k)
    split = sqrt(p*(1-c*c))*cos(chi)
    wp, wm = np.arcsin(u+split), np.arcsin(u-split)
    delta = .5*(wp-wm)
    other = .5*(wp+wm-pi)
    a = (p-np.sin(delta)**2)/(np.cos(wp)*np.cos(wm))
    assert np.min(a) >= -2e-14 and np.max(a) <= 1+2e-14

    def prob(t):
        return np.mean((1-a)*np.sin(t*delta)**2+a*np.sin(t*other)**2)

    if all_times:
        return np.array([prob(t) for t in range(1, horizon+1)])
    return prob(horizon)


def response(c, z, n=4096):
    k = 2*pi*np.arange(n)/n
    return np.mean(np.sin(z*sqrt(1-c*c)/np.sqrt(1-(c*np.sin(k))**2))**2)


def tests():
    count = 0
    for c in (.3, .6, .9):
        for p in (.001, .03):
            for chi in (0., pi/6, pi/2, 2*pi/3):
                values = direct(c, p, chi, 40)
                other = paired(c, p, chi, 40, all_times=True)
                np.testing.assert_allclose(values, other, atol=2e-13, rtol=0)
                local = measurements(walk(c, p, chi))[2]
                pred = 2*p*(1-p)*(1+(1-c*c)*cos(2*chi))
                np.testing.assert_allclose([local, values[1]], pred, atol=1e-14, rtol=0)
                if chi == pi/2:
                    assert max(values) <= p/sqrt(1-c*c)
                count += len(values)
    print(count, "direct site comparisons, including launch independence")


def short():
    c, alpha = .6, 1.44
    s = sqrt(1-c*c)
    # Balance the two errors at target 1/3 in the sublinear limit.
    x = log(2.)/s
    print("c=0.6, alpha=1.44, L=T^2. n=ceil(log(2)/(s*T^2*p))")
    print("    T         L         n     bright/(T^2*p)   dark/p    err_B    err_D")
    for t in (8, 32, 128, 512, 2048):
        L = t*t
        p = alpha/(L*L)
        b = paired(c, p, 0., t)
        d = paired(c, p, pi/2, t)
        n = ceil(x/(t*t*p))
        # Guess bright on any wrong parity. Otherwise use a randomized guess.
        quiet = np.exp(n*np.log1p(-b))
        guess = quiet/(1.+quiet)
        err_b = (1-guess)*quiet
        err_d = 1-(1-guess)*np.exp(n*np.log1p(-d))
        print(f"{t:5d} {L:9d} {n:9d} {b/(t*t*p):18.8f} {d/p:9.6f}"
              f" {err_b:8.6f} {err_d:8.6f}")
    assert abs(b/(t*t*p)-s) < 1e-6 and abs(d/p-1/(2*s)) < .03
    assert max(abs(err_b-1/3), abs(err_d-1/3)) < 1e-6
    print(f"limits{'':28s}{s:.8f} {1/(2*s):9.6f} {1/3:8.6f} {1/3:8.6f}")


def long():
    c, alpha = .6, 16.
    print("c=0.6, alpha=16, T=L. Choose t maximizing bright probability.")
    print("   T   best t   bright(T)  bright(t)   Phi(t*sqrt(p))  max dark")
    for T in (32, 128, 512, 1024):
        p = alpha/(T*T)
        b = paired(c, p, 0., T, all_times=True)
        d = paired(c, p, pi/2, T, all_times=True)
        t = np.argmax(b)+1
        pred = response(c, t*sqrt(p))
        assert abs(pred-response(c, t*sqrt(p), 2048)) < 1e-13
        assert max(d) <= p/sqrt(1-c*c)
        print(f"{T:4d} {t:8d} {b[-1]:11.7f} {b[t-1]:10.7f}"
              f" {pred:16.7f} {max(d):11.8f}")
    assert abs(b[t-1]-pred) < 3e-5
    assert abs(b[-1]-response(c, sqrt(alpha))) < 3e-5
    print(f"Phi(4) = {response(c, sqrt(alpha)):.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    tests()
    short()
    long()
