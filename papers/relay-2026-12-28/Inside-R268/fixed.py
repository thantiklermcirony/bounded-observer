"""Fixed free walk. Site, Fourier, asymptotic and spectral checks with NumPy."""

from math import asin, cos, pi, sqrt

import numpy as np


def blocks(c, p, chi):
    s = sqrt(1-c*c)
    coin = np.array([[c, s], [s, -c]])
    z = np.exp(1j*chi)
    stay = 1j*sqrt(p)*np.array([[0., z], [z.conjugate(), 0.]])
    return [sqrt(1-p)*np.diag([0., 1.]) @ coin, stay @ coin,
            sqrt(1-p)*np.diag([1., 0.]) @ coin]


def sites(params, t):
    M = blocks(*params)
    state = np.eye(2, dtype=complex)[None, :, :]
    for _ in range(t):
        n = len(state)
        stepped = np.zeros((n+2, 2, 2), complex)
        for j, mat in enumerate(M):
            stepped[j:j+n] += mat @ state
        state = stepped
    return np.sum(abs(state)**2, axis=(1, 2))/2


def fourier(params, t):
    # Forward exponent +ikx. A power-of-two circle larger than the support.
    n = 1 << (2*t).bit_length()
    z = np.exp(2j*pi*np.arange(n)/n)[:, None, None]
    left, stay, right = blocks(*params)
    U = z.conjugate()*left + stay + z*right
    state = np.fft.fft(np.linalg.matrix_power(U, t), axis=0)/n
    prob = np.sum(abs(state[np.arange(-t, t+1)])**2, axis=(1, 2))/2
    assert abs(prob.sum()-1.) < 4e-12
    return prob


def theory(c, p, chi):
    a = c*sqrt(1-p)
    d = 0. if chi == pi/2 else sqrt(p*(1-c*c))*cos(chi)
    assert 0 <= d < 1-a
    hp, hm = asin(a+d), asin(a-d)
    b, z = np.sin((hp+hm)/2), cos((hp-hm)/2)
    assert 0 < b < z <= 1.
    cp, cm = cos(hp), cos(hm)
    r = (p-(1-z*z))/(z*z-b*b)
    assert -1e-14 <= r <= 1+1e-14
    G = pi-hp-hm
    curvature = a*(1/cp+1/cm)
    lines = [(G, pi/4, r/sqrt(curvature))]
    if d:
        F = hp-hm
        h0 = 2*a*a*d/(1-d*d)**1.5
        h1 = a*(1/cp-1/cm)
        lines = [(2*asin(d), pi/4, (1-p)/((1-d*d)*sqrt(h0))),
                 (F, -pi/4, (1-r)/sqrt(h1))] + lines
    bias = 0. if d else 1-p/sqrt(1-a*a)
    v2 = 1-sqrt(1-b*b)
    signed = 0. if d else v2-p*a*a/(2*sqrt(1-a*a))
    return a, d, b, z, bias, v2, signed, np.array(lines)


def series(a, d, p, N):
    # The parity integrand is a Laurent polynomial of degree <= 2t.
    k = 2*pi*np.arange(2*N+2)/(2*N+2)
    hp, hm = np.arcsin(a*np.sin(k)+d), np.arcsin(a*np.sin(k)-d)
    F, G = hp-hm, hp+hm-pi
    r = (p-np.sin(F/2)**2)/(np.cos(hp)*np.cos(hm))
    weights = np.concatenate((1-r, r))
    y = np.cos(np.concatenate((F, G)))
    x = np.ones_like(y)
    double = 2*y
    values = np.empty(N)
    for j in range(N):
        values[j] = np.sum(weights*y)/len(k)
        x, y = y, double*y-x
    return values


def run(name, params, N=2048):
    c, p, chi = params
    a, d, b, z, bias, v2, signed, lines = theory(*params)
    exact = series(a, d, p, N)
    freqs, phases, amplitudes = lines.T
    t = np.arange(1, N+1)
    design = np.cos(np.outer(t, freqs)+phases)
    leading = bias+np.sqrt(2/(pi*t))*(design @ amplitudes)
    print(f"{name}    a={a:.6f} d={d:.6f} p={p:.6f} b={b:.6f} z={z:.6f}")
    print("   t     parity   expansion   error*t^1.5       E[v^2]     E[bit*v^2]")
    for time in (16, 128, 512, N):
        prob = fourier(params, time)
        if time == 16:
            np.testing.assert_allclose(sites(params, time), prob, rtol=0, atol=1e-13)
        bit = (-1.)**np.arange(len(prob))
        speed2 = (np.arange(-time, time+1)/time)**2
        m, u, w = prob @ bit, prob @ speed2, prob @ (bit*speed2)
        assert abs(m-exact[time-1]) < 5e-11
        val = leading[time-1]
        print(f"{time:4d} {m:11.7f} {val:11.7f} {(m-val)*time**1.5:13.7f}"
              f" {u:13.7f} {w:14.7f}")
    print(f"limit{bias:11.7f}{'':25s} {v2:13.7f} {signed:14.7f}")
    assert abs(u-v2) < 1.e-5 and abs(w-signed) < .02
    tail = slice(N//2, None)
    assert max(abs(exact[tail]-leading[tail])*t[tail]**1.5) < 10.
    # Estimate the amplitudes at the predicted frequencies, including zeros.
    signal = (exact[tail]-bias)*np.sqrt(pi*t[tail]/2)
    fitted = np.linalg.lstsq(design[tail], signal, rcond=None)[0]
    print("Line amplitudes, predicted", *(f"{v:11.7f}" for v in amplitudes))
    print("At known frequencies, fit ", *(f"{v:11.7f}" for v in fitted))
    np.testing.assert_allclose(amplitudes, fitted, atol=3e-4, rtol=0)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run("zero return", (.6, .36, pi/2))
    run("interior", (.6, .36, pi/3))
    run("outer line absent", (.6, .36, 0.))
    run("middle line absent", (.8, .64, 0.))
    print("PASS  site, Fourier, moment and line checks")
