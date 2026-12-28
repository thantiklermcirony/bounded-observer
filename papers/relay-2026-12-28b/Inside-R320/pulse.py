"""R320 finite, rectangular pulses in the free Maxwell equations, with no band filter."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

from math import comb, sqrt, pi, cos, sin
import numpy as np


def check(x, y, tol=1.e-12):
    np.testing.assert_allclose(x, y, rtol=0, atol=tol)


def blocks(d, L, P, half):
    f = np.sqrt(2)*np.cos(2*pi*np.arange(L)/L)
    n = 1+P*f
    total = np.zeros((d, d))
    first = np.zeros_like(total)
    second = np.zeros_like(total)
    w = np.zeros((L, d, d))
    for m in range(2*d+1):
        if (m-d) % 2 != int(half):
            continue
        def choose(a, b):
            return comb(a, b) if 0 <= b <= a else 0
        v = np.array([sum((-1)**i*choose(m, i)*choose(2*d-m, j-i)
                          for i in range(j+1))/sqrt(comb(2*d, j))
                      for j in range(d)])
        q = np.outer(v, v)*(comb(2*d, m)/2**(2*d-1))
        offset = (m-d)/2
        total += q
        first += offset*q
        second += offset**2*q
        w += np.roll(n, -int(offset+int(half)/2))[:, None, None]*q
    check(total, np.eye(d))
    if d >= 2:
        check((second-first @ first)[:, 0], 0.)
        check(first[1, 0], -sqrt(d/8))
    return w, first


def generate(v, h):
    """State order p3, b1, b2. One column per input. Only y has been Fourier reduced."""
    def step(state):
        p, r, s = state
        ev, br, bs = v @ p, v @ r, h @ s
        # C = (-2,-D) and -C^* = (2,D^*), D is the forward layer difference.
        return np.stack((2*br+np.roll(bs, 1, axis=0)-bs,
                         -2*ev, ev-np.roll(ev, -1, axis=0)))
    return step


def series(state, step, t, rect=False):
    """Apply exp(tF) or its mean on [0,t]. No eigenvectors are used."""
    out = state.copy()
    term = state
    for j in range(1, 19):
        term = (t/(j+int(rect)))*step(term)
        out += term
    return out


def probes(L, d, full):
    count = 2*L if full else 1
    r = np.zeros((3, L, d, count))
    if full:
        r[0, :, 0, :L] = np.eye(L)
        r[1, :, 0, L:] = np.eye(L)
        r[2] = (np.roll(r[1], -1, axis=0)-r[1])/2
    else:
        r[0, :, 0, 0] = 1/sqrt(L)
    return r


def response(v, h, full=True):
    L, d = v.shape[:2]
    r = probes(L, d, full)
    step = generate(v, h)
    for _ in range(2):
        r = series(r, step, .002, rect=True)
    def read(t):
        a = series(r, step, t)
        check(2*a[2], np.roll(a[1], -1, axis=0)-a[1])
        if full:
            return a[:2, :, 0, :].reshape(2*L, 2*L)
        mask = np.sqrt(2./L)*np.sin(2*pi*np.arange(L)/L)
        return a[0, :, 0, 0].sum()/sqrt(L), float(mask @ a[1, :, 0, 0])
    if not full:
        return read(.08)
    return np.array([read(0.), read(.04), read(.08)])


def summary(y):
    y0, y1, y2 = y
    L = len(y0)//2
    z = np.zeros(2*L)
    z[:L] = 1/sqrt(L)
    a1 = np.linalg.solve(y0.T, y1.T).T
    a2 = np.linalg.solve(y0.T, y2.T).T
    defect = a2-a1 @ a1
    return float(z @ y2 @ z), float(z @ defect @ z), np.max(np.abs(defect))


def mixture(d, L, P):
    """One common displacement per trial. Average the maps before any inversion."""
    def w(x):
        return (1+sqrt(2)*P*np.cos(2*pi*(np.arange(L)+x)/L))[:, None, None]
    total, noise = 0., 0.
    for n in range(1, 2*d, 2):
        x = (n-d)/2
        scalar = response(w(x), w(x+.5))
        assert summary(scalar)[2] < 3.e-14
        p = comb(2*d, n)/2**(2*d-1)
        total += p*scalar
        _, odd = response(w(x), w(x+.5), full=False)
        leading = 2*P*sin(2*pi*x/L)*.082
        assert abs(odd-leading) < .15*abs(leading)+1.e-13
        noise += p*odd**2
    return total, noise


def run(d, L, P):
    k = 2*pi/L
    v, d0 = blocks(d, L, P, False)
    h, d1 = blocks(d, L, P, True)
    check(d0, d1)
    loss = 2*comb(2*d, d)/4**d*sin(k/2)**(2*d)
    kept = cos(k/4)**(2*d)+sin(k/4)**(2*d)
    cov = np.mean(np.sum(v[:, 1:, 0]**2, axis=1))
    check(cov, P**2*(1-kept**2-loss*(d % 2 == 0)))
    if d >= 2:
        assert k*d <= 1 and cov >= (23/24)**2*P**2*k**2*d/8
    y = response(v, h)
    ff, df, _ = summary(y)
    fs, ds, err = summary(response(v[:, :1, :1], h[:, :1, :1]))
    check(err, 0., 3.e-14)
    check([ff, 0.], response(v, h, full=False))
    if d == 1:
        check(ff, fs)
        check(df, 0.)
        print("d=1 scalar control, all closure residuals below 3e-14")
        return
    scale = P**2*k**2*d/8
    second = .082**2+.002**2/6
    r1 = (fs-ff)/(scale*second)
    r2 = -df/(scale*.04**2)
    assert 1 < r1 < 3 and 2 < r2 < 6
    rival, variance = mixture(d, L, P)
    variance /= scale*.082**2
    assert variance > 2.5
    _, dr, _ = summary(rival)
    gap = np.max(np.abs(rival-y))
    assert abs(dr-df) < .10*abs(df)
    assert gap < 6*(k*d/2)**(2*d) + 1.e-13
    gap_text = f"{gap:.3e}" if gap > 1.e-13 else "   <1e-13"
    print(f"{d:2} {L:4} {P: .2f}   {loss:10.3e}   {fs-ff:10.3e}   {-df:10.3e}"
          f"  {r1:.6f}  {r2:.6f}   {gap_text}   {dr/df:.6f}  {variance:.6f}")


if __name__ == "__main__":
    run(1, 16, .25)
    print(" d    L    P     static coeff  pulse diff    map diff    pulse/a2  map/a2    shift gap   ratio     odd var")
    for d in (2, 3, 4, 6):
        for L in (8*d, 16*d):
            run(d, L, .25)
    run(4, 32, -.30)
    print("All checks passed. Ratios include the indicated squared time scales.")
