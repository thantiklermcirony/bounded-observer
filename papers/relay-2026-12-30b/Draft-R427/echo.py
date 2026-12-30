"""Finite tests of the active echo, hidden supports and sharp timing bounds."""
from itertools import product
from functools import reduce
import math
import numpy as np

rng = np.random.default_rng(427)
eye, x, y, z = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
paulis = [eye, x, y, z]


def kron(ops):
    return reduce(np.kron, ops)


def table(n):
    labels = list(product(range(4), repeat=n))
    masks = np.array([sum(1 << i for i, j in enumerate(l) if j) for l in labels])
    return np.array([kron(paulis[c] for c in l) for l in labels]), masks


def weights(u, ps, ms, r):
    d = len(ps[0])
    coeff = np.einsum("aij,ibjc->abc", ps.conj(), u.reshape(d, r, d, r))/d
    return np.bincount(ms, weights=(abs(coeff)**2).sum(axis=(1, 2))/r, minlength=d)


def norm(a):
    return (np.vdot(a, a).real / len(a))**0.5


def herm(d):
    a = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    return (a+a.conj().T)/(2*np.sqrt(d))


def spectral(h):
    vals, v = np.linalg.eigh(h)
    return lambda t: (v*np.exp(1j*t*vals)) @ v.conj().T, float(np.ptp(vals))


def zero_part(a, d, r):
    return np.trace(a.reshape(d, r, d, r), axis1=0, axis2=2)/d


def check(n, r, scale):
    d = 2**n
    ps, ms = table(n)
    k = herm(d)
    lift = np.kron(k, np.eye(r))
    h = lift + np.kron(np.eye(d), herm(r)) + scale*herm(d*r)
    uh, wh = spectral(h)
    uk, wk = spectral(k)
    b = wh+wk
    bs = wh+2*np.linalg.norm(k-np.eye(d)*np.trace(k)/d, ord=2)
    miss = weights(h-lift, ps, ms, r)[1:]
    e = miss.sum()
    direct = norm(h-lift-np.kron(np.eye(d), zero_part(h-lift, d, r)))**2
    assert abs(e-direct) < 1e-12
    def echo(t, symmetric=False):
        part = np.kron(uk(-t/(2 if symmetric else 1)), np.eye(r))
        u = part @ uh(t)
        return u @ part if symmetric else u
    for a in [0.02, 0.1, 0.3, 1, 2, 6.15]:
        t = a/b
        u = echo(t)
        p = weights(u, ps, ms, r)
        sym = weights(echo(t, True), ps, ms, r)
        er = p[1:].sum()
        assert abs(er+norm(zero_part(u, d, r))**2-1) < 5e-12
        assert abs(er-sym[1:].sum()) < 1e-12
        assert t*t*np.sinc(a/(2*np.pi))**2*e - 1e-14 <= er <= t*t*e + 1e-14
        if scale:
            tv = 0.5*abs(sym[1:]/er-miss/e).sum()
            assert tv <= 0.5*(bs*t)**2+1e-9
            assert abs(sym[1:]/t**2-miss).sum() <= 0.5*(bs*t)**2*e+1e-12
        if a == 1:
            all_p = np.array([np.kron(w, np.eye(r)) for w in ps])
            costs = np.array([norm(w @ u-u @ w)**2/2 for w in all_p])
            for T in range(d):
                subset = costs[(ms & T) == ms]
                assert abs(subset.mean()-p[(np.arange(d) & T) != 0].sum()) < 1e-12
    nodes, wts = np.polynomial.legendre.leggauss(48)
    for m in [0.7, 2*np.pi, 23]:
        T = m/b
        mean = sum(w * weights(echo((1+a)*T/2), ps, ms, r)[1:].sum()/2 for a,w in zip(nodes,wts))
        assert 2*(1-np.sinc(m/np.pi))*e/b**2-1e-13 <= mean <= T**2*e/3+1e-13


def hidden(n):
    d = 1 << n
    ps, ms = table(n)
    full = d-1
    flip = kron([x]*n)
    support = []
    for sign in [1, -1]:
        a = np.zeros(d)
        a[0], a[-1] = 1, sign
        a -= a.mean()
        h = np.kron(np.diag(a), z)
        support.append(weights(h, ps, ms, 2)[full])
    assert abs(sum(support)-(2/d)**2) < 1e-13 and min(support) < 1e-15
    for t in np.linspace(0, 2*np.pi, 33):
        results = []
        for sign in [1, -1]:
            a = np.zeros(d)
            a[0], a[-1] = 1, sign
            results.append(np.cos(t*(a[:, None]-a[None, :])))
        diff = results[0]-results[1]
        assert np.max(abs(ps[ms != full]*diff)) < 1e-13
        assert abs((diff*flip).sum()/d - 4*np.sin(t)**2/d) < 1e-13


def saturation():
    # H=0.7Z, K=-0.3Z. Sum of diameters B=2 and e=1.
    uh, wh = spectral(.7*z)
    uk, wk = spectral(-.3*z)
    assert abs(wh+wk-2) < 1e-12
    for t in np.linspace(0.01, np.pi, 101):
        err = 1-abs(np.trace(uk(-t)@uh(t))/2)**2
        assert abs(err-t*t*np.sinc(t/np.pi)**2) < 1e-12
    nodes, weights1 = np.polynomial.legendre.leggauss(64)
    for T in (1, np.pi, 10):
        mean = sum(w*(1-abs(np.trace(uk(-t) @ uh(t))/2)**2)/2
                   for t,w in zip((1+nodes)*T/2, weights1))
        assert abs(mean-(1-np.sinc(2*T/np.pi))/2) < 1e-12


if __name__ == "__main__":
    for case in product((1, 2, 3), (1, 2, 3), (0, 1e-4, 0.2, 1.0)):
        check(*case)
    print("36 generated systems, 216 lag bounds, 108 uniform wait integrals by quadrature")
    print("Support sums, all subset twirls, and symmetric failure bounds passed")
    saturation()
    print("Sharp commuting example checked at 101 lags including a false pass at pi")
    for sites in range(2, 6):
        hidden(sites)
    print("Proper-support blindness and full probe separation for 2 to 5 qubits, 33 times each")
    trials = 100000
    u = .002 + math.sqrt(math.log(200)/(2*trials))
    assert math.floor(trials*u)+1 == 715
    print(f"Prospective example only. Error allowance {u:.9f}, reject at 715 of 100000")
    print("Synthetic inputs. No device measurements.")
