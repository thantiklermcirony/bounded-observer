"""Small independent numerical checks of Limit.md. Python 3 and NumPy, offline."""
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import math
import numpy as np


def quadrature(order):
    x, w = np.polynomial.legendre.leggauss(order)
    return (1+x)/2, w/2


def lattice(m):
    """2 sqrt(k) K(sqrt(1-k^2))/pi via the arithmetic-geometric mean."""
    k = np.exp(-2*np.arcsinh(m/2))
    a, b = np.ones_like(k), k.copy()
    for _ in range(6):
        a, b = (a+b)/2, np.sqrt(a*b)
    return np.sqrt(k)/a


def integrated(order, cap=0.25):
    """Polar integration in (m, frequency), then compactify the radius."""
    z, weights = quadrature(order)
    r = np.arange(-24, 66)
    p = abs(2*r-1)
    b = np.exp(-((r-0.5-20)/4)**2)
    x0 = math.hypot(1, cap/2)-cap/2
    total = np.zeros(2)
    for x, dx in ((x0*(1-z*z), 2*x0*z), (x0+(1-x0)*z, 1-x0)):
        radius = 1/x-x
        t0 = np.sqrt(np.maximum(0, 1-(cap/radius)**2))
        t = t0[:, None]+(1-t0[:, None])*z
        mass = radius[:, None]*np.sqrt(1-t*t)
        a = x[:, None]**(2*p)*b
        f = a.sum(axis=1)[:, None]+(a@p*2*(1-x*x)/(1+x*x))[:, None]*t*t
        measure = -weights*dx*(1-t0)/(4*(1+x*x))
        total += [measure@(f@weights), measure@((f*lattice(mass))@weights)]
    return total


def root(a, b):
    w2, v = np.linalg.eigh(a)
    w = np.sqrt(w2)
    f = (v.T@b@v)/(w[:, None]+w)
    return (v*w)@v.T, v@f@v.T


def parity(a, b):
    """Symmetric reduction of the true sharp derivative."""
    h = len(a)//2
    positive = a[h:, h:]
    coupling = a[h:, :h][:, ::-1]
    sym = (b[h:, h:]+b[:h, :h][::-1, ::-1])/2
    u, du = root(positive+coupling, sym)
    v, dv = root(positive-coupling, sym)
    l = np.linalg.inv(np.linalg.cholesky(u))
    lam, vec = np.linalg.eigh(l@v@l.T)
    vectors = l.T@vec
    s = np.sinh(np.log(lam)/2)
    phi = np.zeros_like(s)
    mask = s != 0
    phi[mask] = 0.5*s[mask]*np.arcsinh(1/abs(s[mask]))
    change = (np.diag(vectors.T@dv@vectors)/lam
              - np.diag(vectors.T@du@vectors))
    return phi@change


def finite(h, m, r):
    """Single-site input. Compare matrix gradients and independent resolvent sums."""
    i = np.arange(1-h, h+1)
    y = np.maximum(0, i-0.5)
    j = r+h-1
    a = (2+m*m)*np.eye(2*h)-np.eye(2*h, k=1)-np.eye(2*h, k=-1)
    b = np.diag((i == r).astype(float))
    w, dw = root(a, b)
    inv = np.linalg.inv(w)
    x, p = inv/2, w/2
    dx, dp = -inv@dw@inv/2, dw/2
    direct = math.pi*(y@(np.diag(dp)+m*m*np.diag(dx))
                      + np.maximum(i[:-1], 0)@(
                          np.diag(dx)[:-1]+np.diag(dx)[1:]-2*np.diag(dx, 1)))
    # Frequency identity, integrated by rationally mapped Gauss quadrature.
    vals, v = np.linalg.eigh(a)
    z, wt = quadrature(80)
    omega = z/(1-z)
    g = v@(v[j, :, None]/(vals[:, None]+omega**2))
    direct2 = ((2*omega**2*((y-y[j])@(g*g))-g[h-1]*g[h]/2+h*g[-1]**2)
               @(wt/(1-z)**2))
    assert abs(direct-direct2) < 3e-12
    # Independent sharp response with the numerical entropy floor.
    cut = np.s_[h:, h:]
    l = np.linalg.cholesky(p[cut])
    e, v = np.linalg.eigh(l.T@x[cut]@l)
    nu = np.sqrt(np.maximum(e, 0.25+1e-14))
    f = np.log((nu+0.5)/(nu-0.5))/(2*nu)
    q = l@v
    t = x[cut]@q
    clipped = np.sum(((q*f)@q.T)*dx[cut])+np.sum(((t*(f/e))@t.T)*dp[cut])
    sharp = parity(a, b)
    bound = np.linalg.inv(a)[j, j]/4
    assert abs(sharp) <= bound <= 1/(8*m)
    assert abs(clipped-sharp) < 2*bound*1e-7*math.asinh(5e6)+3e-12
    return direct, sharp


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions.")
    for h, m, r in [(3, 0.03, 1), (9, 0.12, -2), (18, 0.25, 15)]:
        print("finite", h, m, r, *finite(h, m, r))
    d, s = finite(72, 0.25, 2)
    assert abs(s/d-lattice(0.25)) < 1e-9
    print("72 per side, sharp/direct", s/d, "infinite lattice", lattice(0.25))
    low = integrated(32)
    high = integrated(64)
    assert np.max(abs(low-high)) < 1e-11
    assert np.max(abs(high-[-0.015079084108, -0.015078038280])) < 1e-11
    assert 1 < high[0]/high[1] < math.hypot(1, 0.25/2)
    print("integrated direct, sharp", *high)
    print("direct / sharp", high[0]/high[1])
    print("max 32 vs 64 difference", np.max(abs(low-high)))
