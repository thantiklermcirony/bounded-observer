"""Daniel John Murray · Bounded Observer R401 · 30 December 2026

Finite checks for Mirror.md. Python 3.10+, NumPy, SciPy. No file I/O.
Sites run from the most to the least significant bit.
"""
from itertools import combinations
from math import comb, pi, sqrt

import numpy as np
from scipy.linalg import expm


def check(a, b):
    np.testing.assert_allclose(a, b, atol=3e-11, rtol=0)


def mirror(n, g=1, c=0):
    j = np.arange(1, n)
    off = np.diag(g * np.sqrt(j * (n-j)), 1)
    return off + off.T + c * np.eye(n)


def spins(h):
    """Construct H by exchanging adjacent unequal spins, without minors."""
    n = len(h)
    d = 1 << n
    big = np.zeros((d, d))
    for col in range(d):
        for j in range(n):
            bit = 1 << (n-1-j)
            if col & bit:
                big[col, col] += h[j, j]
            if j and bool(col & bit) != bool(col & (2*bit)):
                big[col ^ (3*bit), col] = h[j-1, j]
    return big


def flip(i, m):
    return int(format(i, f"0{m}b")[::-1], 2)


def sign(i):
    return (-1)**i.bit_count()


def phase(i, gamma):
    q = i.bit_count()
    return gamma**q * (-1)**comb(q, 2)


def transmission(h, m, t):
    """Both parity reads, also the complete projection onto Bob's algebra."""
    n = len(h)
    b = 1 << m
    a = 1 << (n-m)
    p = np.array([sign(i) for i in range(b)])
    left = np.repeat(p, a)
    w = expm(-1j*t*spins(h))
    evolved = (w * left) @ w.conj().T
    bob = np.trace(evolved.reshape(a, b, a, b), axis1=0, axis2=2) / a
    u = expm(-1j*t*h)
    ret = abs(np.linalg.det(u[:m, :m]))**2
    cross = abs(np.linalg.det(u[-m:, :m]))**2
    check(np.dot(np.diag(evolved), left) / (a*b), ret)
    check(bob, np.diag(p * cross))
    return ret, cross


def grid(n, m):
    """Two finite samplings. Check minimal annihilators of positive spectra."""
    g, c = 0.8, 0.23
    h = mirror(n, g, c)
    t0 = pi / (2*g)
    s = m*(n-m)
    L = 2*s + 1
    check(expm(-1j*t0*h), np.exp(-1j*t0*c)*(-1j)**(n-1)*np.eye(n)[::-1])
    for step in (t0/L, sqrt(2)*t0/L):
        times = step * np.arange(L+1)
        y = np.array([abs(np.linalg.det(expm(-1j*t*h)[:m, :m]))**2
                      for t in times])
        check(y, np.cos(g*times)**(2*s))
        gram = y[abs(np.subtract.outer(np.arange(L+1), np.arange(L+1)))]
        poly = np.poly(np.exp(2j*g*step*np.arange(-s, s+1)))[::-1]
        check(gram @ (poly / np.linalg.norm(poly)), 0)
    # An arbitrarily high frequency alias passes the entire first grid.
    t = t0 / L
    k = 1 + 2*L
    check(np.cos(g*k*t)**(2*s), np.cos(g*t)**(2*s))
    assert abs(np.cos(g*k*t*sqrt(2))**(2*s)-np.cos(g*t*sqrt(2))**(2*s)) > 0.01
    # L equally spaced samples integrate all harmonics through order s.
    cross = [abs(np.linalg.det(expm(-1j*j*2*t*h)[-m:, :m]))**2 for j in range(L)]
    check(np.mean(cross), comb(2*s, s) / 4**s)
    return s


def odd_gaps():
    """Reconstruct a mirror with extra frequencies by endpoint Lanczos."""
    levels = [0, 1, 4, 7, 8]
    m, n = 2, len(levels)
    v = np.array(levels, float)
    w = 1 / abs(np.prod(v[:, None]-v[None, :]+np.eye(n), axis=1))
    prev, x = np.zeros(n), np.sqrt(w / sum(w))
    h = np.zeros((n, n))
    for i in range(n):
        z = x*v - prev
        h[i, i] = x @ z
        z -= h[i, i]*x
        if i+1 < n:
            b = h[i+1, i] = h[i, i+1] = np.linalg.norm(z)
            prev, x = b*x, z/b
    check(np.linalg.eigvalsh(h), v)
    check(expm(-1j*pi*h), np.eye(n)[::-1])
    energies = {sum(x) for x in combinations(levels, m)}
    f = len({x-y for x in energies for y in energies if x > y})
    d = m*(n-m)
    assert f > d
    # Coefficients from spectral minors. Check the true order at T = pi.
    _, vec = np.linalg.eigh(h)
    ids = list(combinations(range(n), m))
    p = np.array([np.linalg.det(vec[:m, j])**2 for j in ids])
    assert np.min(p) > 0
    e = np.array([sum(levels[k] for k in j) for j in ids])
    moments = [p @ ((-1.)**e*(e/max(e))**r) for r in range(d+1)]
    check(moments[:d], 0)
    assert abs(moments[d]) > 1e-6
    print(f"Extra-frequency mirror  N={n} m={m}  s={d}  frequencies={f}")


def pilot():
    """Check all columns, including relative phases of coherent inputs."""
    n, m, c = 7, 3, 0.23
    d, b = 1 << n, 1 << m
    e = d // (b*b)
    t = pi/2
    gamma = np.exp(-1j*t*c)*(-1j)**(n-1)
    w = expm(-1j*t*spins(mirror(n, c=c)))
    expected = np.zeros_like(w)
    for i in range(d):
        expected[flip(i, n), i] = phase(i, gamma)
    check(w, expected)
    # Alice changes between X and Y preparation, Bob between full and
    # phase-only correction. Keep track of all coherent amplitudes first.
    x_basis = np.array([[sign(i & j) for i in range(b)] for j in range(b)]) / sqrt(b)
    y_basis = (1j**np.array([j.bit_count() for j in range(b)]))[:, None]*x_basis
    for pairs_only in (False, True):
        read = np.zeros((b, b), complex)
        for j in range(b):
            val = gamma**j.bit_count() if pairs_only else phase(j, gamma)
            read[flip(j, m), j] = val.conjugate()
        launch = np.kron(y_basis if pairs_only else x_basis, np.eye(e*b))
        received = np.kron(np.eye(b*e), x_basis.T @ read) @ w @ launch
        target = np.zeros_like(received)
        for col in range(d):
            x, rest = divmod(col, e*b)
            row = flip(rest, n-m)*b
            if pairs_only:
                target[row+x, col] = target[row+b-1-x, col] = 0.5
            else:
                y = x if sign(rest) > 0 else b-1-x
                target[row+y, col] = phase(rest, gamma)
        check(abs(received)**2 if pairs_only else received, target)
    print(f"Pilot and pair-only decoders  N={n} m={m}  columns={d} each  payload={2*m-1} bits")


def main():
    for n, m in ((2, 1), (4, 2), (6, 2), (7, 3)):
        s = grid(n, m)
        for t in (0.41, pi/2-0.1, pi/2):
            ret, cross = transmission(mirror(n, c=0.23), m, t)
            check(ret, np.cos(t)**(2*s))
            check(cross, np.sin(t)**(2*s))
        avg = 0.5*(1 + comb(2*s, s) / 4**s)
        print(f"Mirror  N={n} m={m}  s={s}  distinct ideal sample times={4*s+3}  mean success={avg:.6f}")
    h = np.diag([0.2, -0.5, 1., 0., 0.1])
    off = np.diag([0.3, -1., 0.8, 1.3], 1)
    transmission(h + off + off.T, 2, 0.83)
    odd_gaps()
    h = np.diag([sqrt(3)/2, .5], 1)
    h += h.T.copy()
    ret, cross = transmission(h, 1, np.arccos(-1/3))
    check(ret, 0)
    check(cross, 1/3)
    print("Shallow zero  N=3 m=1  s=1  frequencies=2  cross=1/3")
    pilot()
    # A weakly appended site hides in noisy local data.
    h = np.pad(mirror(6), (0, 1))
    h[-1, -2] = h[-2, -1] = 1e-4
    dev = 0
    for t in np.linspace(0, pi, 17):
        u = expm(-1j*t*h)
        dev = max(dev, abs(abs(np.linalg.det(u[:2, :2]))**2-np.cos(t)**16))
    at_end = abs(expm(-1j*pi*h/2)[-1, 0])
    assert dev < 1e-7 and at_end < 2e-4
    print(f"Weak seventh site  max return deviation={dev:.3g}  final amplitude={at_end:.3g}")
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
