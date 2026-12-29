"""Screen.md. Synthetic phase recovery bounds. Python 3.11 and NumPy."""
from fractions import Fraction
from math import comb, sqrt

import numpy as np

from marker import adj, close, helstrom

rng = np.random.default_rng(40608)


def weights(n, p):
    j = np.array([k.bit_count() for k in range(2**n)])
    return j, p**j*(1-p)**(n-j)


def recovery(omega, n, d, p, levels=None):
    j, w = weights(n, p)
    a = 2**n
    close(omega, adj(omega))
    close(np.trace(omega.reshape(a, d, a, d), axis1=1, axis2=3), np.diag(w))
    assert np.linalg.eigvalsh(omega).min() >= -2e-10
    parity = np.repeat(j % 2, d)
    cross = omega[np.ix_(parity == 0, parity == 1)]
    value = .5+np.linalg.svd(cross, compute_uv=False).sum()
    sign = 1-2*parity
    close(value, helstrom(omega, sign[:, None]*omega*sign))
    even = w[j % 2 == 0].sum()
    odd = w[j % 2 != 0].sum()
    assert value <= .5+sqrt(even*odd)+1e-10
    if levels is not None:
        energy = (j[:, None]+np.asarray(levels)).ravel()
        close((energy[:, None]-energy)*omega, 0)
    return value


def many_bound(levels, n, p):
    # Units of Delta. Repeated levels count multiplicities.
    q = p/(1-p)
    total = 0.
    for r in levels:
        for s in levels:
            l = int(r-s)
            if l != r-s or l % 2 == 0 or not (0 < l <= n):
                continue
            total += q**l*sum(comb(n, j)*p**j*(1-p)**(n-j)
                              for j in range(n-l+1))
    assert total <= (len(levels)**2//4)*q+1e-10
    v = min(.5, total)
    return .5+sqrt(v*(1-v))


def stationary(levels, n, p):
    levels = np.asarray(levels)
    d = len(levels)
    j, w = weights(n, p)
    ell = np.unique(levels)
    # Give each word a normalized superposition across distinct record energies.
    portions = rng.uniform(size=(len(w), len(ell)))
    portions = np.sqrt(portions/portions.sum(axis=1, keepdims=True))
    omega = np.zeros((d*len(j), d*len(j)), complex)
    for h in np.unique(j[:, None]+levels):
        # A separate purification space per total-energy shell.
        env = max(comb(n, t) for t in range(n+1) if h-t in ell)
        y = np.zeros((len(j), d, env), complex)
        for i, r in enumerate(ell):
            xs, rs = np.flatnonzero(j == h-r), np.flatnonzero(levels == r)
            if not len(xs):
                continue
            shape = (len(rs)*env, len(xs))
            z = rng.normal(size=shape)+1j*rng.normal(size=shape)
            z = np.linalg.qr(z, mode='reduced')[0].T
            y[xs[:, None], rs] = (z*(np.sqrt(w[xs])*portions[xs, i])[:, None]
                                   ).reshape(len(xs), len(rs), env)
        y = y.reshape(len(j)*d, env)
        omega += y @ adj(y)
    f = recovery(omega, n, d, p, levels)
    assert f <= many_bound(levels, n, p)+1e-10
    if d == 2:
        l = abs(levels[1]-levels[0])
        if l != int(l) or int(l) % 2 == 0 or l > n:
            close(f, .5)
        else:
            u = (p/(1-p))**l
            assert f <= .5+sqrt(u)/(1+u)+1e-10
            assert .5+sqrt(u)/(1+u) <= .5+sqrt(p*(1-p))+1e-10


def leading(a, b, p):
    n, d = a*b, a+b
    _, w = weights(n, p)
    y = np.zeros((2**n, d, a+2**n))
    for i in range(a):
        y[0, i, i] = sqrt(w[0]/a)
        for k in range(b):
            x = 1 << (i*b+k)
            y[x, a+k, i] = sqrt(w[x])
    for x in range(2**n):
        if x.bit_count() >= 2:
            y[x, 0, a+x] = sqrt(w[x])
    y = y.reshape(2**n*d, -1)
    levels = [1]*a+[0]*b
    f = recovery(y @ adj(y), n, d, p, levels)
    close(f, .5+sqrt(a*b*w[0]*w[1]))
    assert f <= many_bound(levels, n, p)+1e-10
    return (f-.5)/sqrt(a*b*p/(1-p))


def three(p):
    j, w = weights(3, p)
    y = (p/(1-p))**2
    s = sqrt(4*y/(1+6*y+y*y))
    c = sqrt(1-s*s)
    bell = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                     [0, 1, 1, 0], [0, 1, -1, 0]])/sqrt(2)
    u = np.zeros((8, 4, 2))
    u[0, :, 0] = u[7, :, 1] = bell[0]
    for i, sign in enumerate((1, -1), 1):
        x = 1 << (i-1)
        u[x] = np.outer(bell[i], [c, sign*s])
        u[7-x] = np.outer(bell[i], [-sign*s, c])
    u[4, :, 0] = u[3, :, 1] = bell[3]
    u = u.reshape(8, 8)
    close(u @ adj(u), np.eye(8))
    # Tensor order: tape, retained qubit, discarded A and B.
    vec = (np.sqrt(w)[:, None]*u).reshape(8, 2, 4)
    f = recovery(vec.reshape(16, 4) @ adj(vec.reshape(16, 4)), 3, 2, p)
    even, odd = w[j % 2 == 0].sum(), w[j % 2 == 1].sum()
    close(f, .5+sqrt(even*odd))
    if p > 0:
        def reduced(parity):
            x = vec[j % 2 == parity].reshape(-1, 4)
            return adj(x) @ x / np.linalg.norm(x)**2
        flag0 = (1+3*y)/(1+6*y+y*y)
        close(reduced(0), reduced(1))
        close(reduced(0), np.kron(np.eye(2)/2, np.diag([flag0, 1-flag0])))
    if 0 < p < .5:
        assert f > .5+sqrt(p*(1-p))
    return f


def exact_flag():
    # The derivation in Screen holds symbolically. Check rational boundary cases.
    for den in range(1, 32):
        for num in range(den+1):
            y = Fraction(num, den)**2
            s2 = 4*y/(1+6*y+y*y)
            assert 0 <= s2 <= Fraction(1, 2)
            assert ((1+2*y*s2)/(1+3*y) == (3-2*s2)/(3+y)
                    == (1+3*y)/(1+6*y+y*y))


def ceiling(n, d, p):
    j, w = weights(n, p)
    even, odd = w[j % 2 == 0].sum(), w[j % 2 == 1].sum()
    u, v = w[0]/even, min(1., (d*d-1)*w[1]/odd)
    full = .5+sqrt(even*odd)
    cap = .5+sqrt(even*odd)*(sqrt(u*v)+sqrt((1-u)*(1-v))) if u > v else full
    return cap, full


if __name__ == '__main__':
    cases = ([0, 0], [0, .5], [0, 1], [0, 2], [0, 3], [0, 5],
             [0, 1, 1], [0, 1, 2], [0, .5, 1, 2.5], [0, 0, 1, 1],
             [0, 1, 2, 3, 4])
    count = 0
    for n in range(1, 6):
        for levels in cases:
            for p in (0., .001, .05, .25, .5):
                stationary(levels, n, p)
                count += 1
    print(f"{count} stationary joint states passed, including degenerate and off-resonance records.")
    for a, b in ((1, 1), (1, 2), (2, 2), (2, 3)):
        ratio = leading(a, b, .0001)
        print(f"Stationary D={a+b}, n={a*b}, p=0.0001, leading coefficient ratio {ratio:.8f}.")
    exact_flag()
    for p in np.linspace(0., .5, 201):
        three(p)
    print("527 rational flag checks and 201 three-carrier encodings passed.")
    print(f"p=0.1, one stationary qubit {0.8:.9f}, one unrestricted qubit {three(.1):.9f}.")
    cap, full = ceiling(4, 2, .1)
    assert cap < full
    print(f"Four carriers, p=0.1, any one qubit at most {cap:.9f}, full target {full:.9f}.")
    print("All states and records are synthetic.")
