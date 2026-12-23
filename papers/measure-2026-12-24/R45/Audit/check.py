"""Test single-field Gibbs responses against direct matrix calculations.

Run python -B check.py with NumPy. Dimensionless examples use the R43 units.
The closed formulas use ordinary floating point and moderate beta, g.
"""
from math import log, pi, tanh

import numpy as np
from numpy import kron
from math import cosh, sinh, sqrt

def response(u, beta, g):
    """Return f and (df/dg)/beta for one central eigenvalue."""
    f, h = 0.0, 0.0
    for sign in (-1, 1):
        v = sign * sqrt(u)
        lam = sqrt(max(0, 0.25 + g*g + g*v))
        f += cosh(beta*lam)
        h += (g + v/2)*(sinh(beta*lam)/lam if lam else beta)
    return f/2, h/2


def polarization(law, beta, g, locked):
    """Law is a list of (u,weight) pairs."""
    f, h = 0.0, 0.0
    for u, w in law:
        ff, hh = response(u, beta, g)
        f += w if locked else w*ff
        h += w*hh/ff if locked else w*hh
    return h/f


def edge(p, beta, g, upper, locked):
    a = 1/(2-p)
    law = [(p/2, a), (1, 1-a)] if upper else [(0, 1-a), (1-p/2, a)]
    return polarization(law, beta, g, locked)


def inverse(m, beta, g, upper, locked):
    lo, hi = 0., 1.
    for _ in range(56):
        p = (lo+hi)/2
        if (edge(p, beta, g, upper, locked) < m) == locked:
            lo = p
        else:
            hi = p
    return (lo+hi)/2


def bound(m, eps, beta, g, locked):
    """Sharp interval consistent with |true polarization - m| <= eps."""
    if not (beta > 0 and g > 0 and (locked or beta*g <= 4) and eps >= 0):
        raise ValueError("invalid calibration")
    extremes = [edge(p, beta, g, False, locked) for p in (0, 1)]
    if m+eps < min(extremes)-1e-13 or m-eps > max(extremes)+1e-13:
        raise ValueError("incompatible polarization")
    if locked:
        return (inverse(m-eps, beta, g, True, locked),
                inverse(m+eps, beta, g, False, locked))
    return (inverse(m+eps, beta, g, False, locked),
            inverse(m-eps, beta, g, True, locked))


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
X1 = kron(X, I)
X2 = kron(I, X)
Z1 = kron(Z, I)
Z2 = kron(I, Z)


def matrices(s, t, beta, g):
    """Independent spectral calculations in the original tensor coordinates."""
    d = len(s)
    unit = np.eye(d)
    x1 = kron(X1, unit)
    base = (kron(Z1, s+t) + kron(Z2, s-t))/4
    h = base + g*x1
    eig, vec = np.linalg.eigh(h)
    a = np.exp(-beta*eig)
    global_state = (vec*(a/a.sum())) @ vec.conj().T
    global_m = -np.trace(x1 @ global_state).real

    # Project onto the center. Lock its prior weights to hidden ranks / d.
    u = 0.5*unit - (s@t+t@s)/4
    values, basis = np.linalg.eigh(u)
    locked_state = np.zeros_like(global_state, dtype=complex)
    for value in np.unique(values.round(9)):
        group = basis[:, values.round(9) == value]
        projector = kron(np.eye(4), group @ group.conj().T)
        block = projector @ global_state @ projector
        locked_state += (group.shape[1]/d) * block / np.trace(block)
    locked_m = -np.trace(x1 @ locked_state).real
    eig_l = np.linalg.eigvalsh(locked_state)
    eig_l = eig_l[eig_l > 0]
    divergence = (eig_l @ np.log(eig_l)
                  + beta * np.trace(locked_state @ h).real + log(a.sum()))

    # R43 asks a dynamical question on separately prepared hidden I/d.
    h43 = base + kron((X1-X2)/(2*np.sqrt(3)), unit)
    eig, vec = np.linalg.eigh(h43)
    evolution = (vec*np.exp(1j*pi*np.sqrt(3)*eig)) @ vec.conj().T
    plus = kron(np.array([[1., 1., 1., 1.]])/2, unit)
    minus = kron(np.array([[1., -1., -1., 1.]])/2, unit)
    flips = np.linalg.norm(minus @ evolution @ plus.T)**2/d
    return global_m, locked_m, divergence, flips


def hidden(values, rng):
    """Build involutions, then mix all hidden coordinates by a common basis."""
    n = len(values)
    c = np.diag([1-2*u for u in values])
    s = kron(np.eye(n), Z)
    t = kron(c, Z) + kron(np.sqrt(np.eye(n)-c@c), X)
    shape = (2*n, 2*n)
    q, _ = np.linalg.qr(rng.normal(size=shape)+1j*rng.normal(size=shape))
    return q @ s @ q.conj().T, q @ t @ q.conj().T


def close(x, y, tol=1e-9):
    if not np.allclose(x, y, atol=tol, rtol=0):
        raise AssertionError((x, y))


def check(s, t, law, beta, g):
    mg, ml, div, p = matrices(s, t, beta, g)
    f = [(response(u, beta, g)[0], w) for u, w in law]
    loss = log(sum(k*w for k, w in f)) - sum(w*log(k) for k, w in f)
    flips = sum(w*4*u*(1-u) for u, w in law)
    expected = [polarization(law, beta, g, locked) for locked in (False, True)]
    close((mg, ml, div, p), (*expected, loss, flips), tol=1e-8)
    low, mid, high = (edge(0, beta, g, False, True),
                      edge(1, beta, g, False, True),
                      edge(0, beta, g, False, False))
    if min(ml-low, mid-ml, mg-mid, high-mg) < -1e-9:
        raise AssertionError("extrema violated")
    for locked, m in [(False, mg), (True, ml)]:
        if not locked and beta*g > 4:
            continue
        lo, hi = bound(m, 0., beta, g, locked)
        if not lo-1e-7 <= p <= hi+1e-7:
            raise AssertionError((lo, p, hi))
    return mg, ml, div, p


def coefficient_check(law, beta):
    """Independent small-field limits for slopes and relative polarization."""
    p = sum(4*u*(1-u)*w for u, w in law)
    a = beta*beta/2-beta*tanh(beta/2)
    reflected = [(1-u, w) for u, w in law]
    for locked in (False, True):
        def slope(g):
            return sum(polarization(v, beta, g, locked)/g for v in (law, reflected))
        close((4*slope(.001)-slope(.002))/3, beta+2*tanh(beta/2), 1e-7)

    def prediction(g):
        diff = polarization(law, beta, g, False) - polarization(law, beta, g, True)
        return 1-2*beta*diff/(a*a*g**3)
    close((4*prediction(.001)-prediction(.002))/3, p, 1e-7)


def main():
    rng = np.random.default_rng(20261223)
    beta, g = 40., .1
    print("beta=40 g=0.1, m=-<X1>, p=R43 double reversal")
    print("case      m_global   m_locked  D(nats)     p")
    for label, s, t, law in [
        ("separate", kron(Z, I), kron(I, Z), [(0., .5), (1., .5)]),
        ("shared", kron(Z, I), kron(X, I), [(.5, 1.)]),
        ("mixed", *hidden([0., .5, .5, 1.], rng), [(0., .25), (.5, .5), (1., .25)]),
    ]:
        mg, ml, div, p = check(s, t, law, beta, g)
        print(f"{label:8}  {mg:.7f}  {ml:.7f}  {div:.7f}  {p:.3f}")
        for locked, m in [(False, mg), (True, ml)]:
            lo, hi = bound(m, .01, beta, g, locked)
            print(f"  {'locked' if locked else 'global'}: m +/- .01 gives p in [{lo:.7f}, {hi:.7f}]")
        coefficient_check(law, 6.)

    count = 0
    for beta, g in [(6., .5), (12., .22), (20., .2), (18., .4)]:
        for _ in range(24):
            values = rng.uniform(-1, 1, int(rng.integers(3, 8)))
            values -= values.mean()
            values = .5 + .48*values/np.max(np.abs(values))
            law = [(x, 1/len(values)) for x in values]
            s, t = hidden(values, rng)
            check(s, t, law, beta, g)
            coefficient_check(law, 6.)
            count += 1
    print(f"PASS: {count} random hidden basis tests, Gibbs matrices, R43 evolution, bounds and slopes")

    for p in np.linspace(0., 1., 25):
        for locked in (False, True):
            for upper in (False, True):
                m = edge(p, 40., .1, upper, locked)
                interval = bound(m, 0., 40., .1, locked)
                close(interval[int(upper != locked)], p)
    print("PASS: 100 extremal-law bound inversions")
    # Same R43 mixture law after u -> 1-u, distinguishable fifth-order response.
    laws = [[(0., 1/3), (.75, 2/3)], [(1., 1/3), (.25, 2/3)]]
    for locked in (False, True):
        ms = [polarization(v, 40., .1, locked) for v in laws]
        if abs(ms[0]-ms[1]) < 1e-5:
            raise AssertionError("reflection missed")
        print(f"Same R43 record law, locked={locked}: {ms[0]:.7f} vs {ms[1]:.7f}")


if __name__ == "__main__":
    main()
