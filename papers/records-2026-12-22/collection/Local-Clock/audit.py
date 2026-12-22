"""Independent ordered-Weyl and local-outcome audit for chapter 21.

Python 3.10+, NumPy. Run python -B audit.py in this directory.
Only the wave amplitudes are imported. The scalar witness formula is
never used for the numerical predictions. The incoming rational bounds
are explicitly stated hypotheses of the final statistical calculation.
"""
from fractions import Fraction as Q
from math import factorial, pi, sqrt
from pathlib import Path

import numpy as np

from arrival import terms


def equal(a, b, tol=2e-12):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def dyad(a, b):
    return np.outer(a, b.conj())


def proj(a):
    return dyad(a, a)


def quad(a):
    return a+a.conj().T, -1j*(a-a.conj().T)


def pt(a):
    return a.reshape(2, 3, 2, 3).transpose(2, 1, 0, 3).reshape(6, 6)


R = np.eye(2, dtype=complex)
C = np.eye(3, dtype=complex)
X, Y = quad(dyad(R[0], R[1]))
Z = proj(R[0])-proj(R[1])
v = np.array([0, 0, 1, -1, 1j, 0])/sqrt(3)
O = pt(proj(v))


def vacuum(word):
    """Evaluate <0|W(x1)...W(xk)|0> in order as a central phase and a norm."""
    total = np.zeros_like(word[0])
    phase = 0.0
    for component in word:
        phase -= np.vdot(component, total).imag
        total += component
    return np.exp(1j*phase-np.vdot(total, total).real/2)


def state(words):
    # rho[i,j] = <field_j|field_i>/number of equiprobable branches
    rho = np.array([[vacuum([-x for x in reversed(col)] + row)
                     for col in words] for row in words])/len(words)
    equal(rho, rho.conj().T)
    equal(rho.trace(), 1)
    assert np.linalg.eigvalsh(rho)[0] > -1e-11
    return rho


def experiment(data, dt, dx):
    n, a, g = data
    def moved(w, t):
        return w*np.exp(-1j*np.r_[n*(t-dx), n*(t+dx)])
    b, c = moved(g, dt), 2*moved(a, dt)
    rho = state([[u, s*a] for s in (1, -1) for u in (0*a, b, c)])
    relay = {}
    for s in (1, -1):
        msg = s*pi*a
        meter = state([[msg], [moved(g, 0)/2, msg]])
        relay[s] = np.trace(meter@(-Y)).real
    equal(relay[1], -relay[-1])
    return rho, 2*np.vdot(b, a).imag, relay


def original():
    sites = [(0, 2), (1, 0), (1, 1)]
    phase = [1, -1, 1j]
    out = []
    for i, (u, k) in enumerate(sites):
        out.append((1/3, proj(R[u]), proj(C[k])))
        for j, (w, l) in enumerate(sites[:i]):
            a = dyad(R[w], R[u])  # source transpose
            b = phase[i]*np.conj(phase[j])*dyad(C[k], C[l])
            bx, by = quad(b)
            if u == w:
                out.append((1/3, a, bx))
            else:
                ax, ay = quad(a)
                out.extend([(1/6, ax, bx), (1/6, -ay, by)])
    return out


def compressed():
    t = C[2]
    h = (-C[0]+1j*C[1])/sqrt(2)
    xc, yc = quad(dyad(t, h))
    return [(1/3, R, proj(t)/2+proj(h)),
            (1/3, Z, proj(t)/2-proj(h)),
            (sqrt(2)/6, X, xc), (sqrt(2)/6, Y, yc)]


def verify(settings):
    for weight, a, b in settings:
        assert weight > 0
        for m in (a, b):
            equal(m, m.conj().T)
            assert np.linalg.norm(m, 2) <= 1+1e-14
    equal(sum(w*np.kron(a, b) for w, a, b in settings), O)
    return sum(w for w, a, b in settings)


def dual():
    # Compress the clock to [t,h] and extract real Pauli coefficients.
    cols = np.stack([C[2], (-C[0]+1j*C[1])/sqrt(2)], axis=1)
    iso = np.kron(R, cols)
    reduced = iso.conj().T@O@iso
    pauli = (R, X, Y, Z)
    coeff = np.array([[np.trace(np.kron(a, b)@reduced)/4 for b in pauli]
                      for a in pauli])
    equal(coeff.imag, np.zeros((4, 4)))
    equal(coeff.trace()-coeff[0, 3]-coeff[3, 0], LAMBDA)
    assert np.linalg.matrix_rank(coeff) == 4
    print("Restricted Pauli coefficients have rank 4, dual bound %.9f" % LAMBDA)


def bit(rho, relay, settings, flips=(0., 0.), sym=True):
    """Sum positive joint probabilities, including all send and receive signs."""
    norm = sum(w for w, _, _ in settings)
    possible = (1, -1)
    orientation = possible if sym else (1,)
    yes = 0.
    mass = 0.
    for w, a, b in settings:
        for s in possible:
            for l in possible:
                effect = np.kron((R+s*a)/2, (C+l*b)/2)
                local = np.trace(rho@effect).real
                assert local >= -1e-12
                for t in orientation:
                    for r in possible:
                        raw = (1+r*relay[t*s])/2
                        err = flips[0 if r == 1 else 1]
                        for z, p in ((r, 1-err), (-r, err)):
                            prob = w/norm*local*raw*p/len(orientation)
                            mass += prob
                            if t*z*l == -1:
                                yes += prob
    equal(mass, 1)
    return yes


def check(data, dt, dx, old, new):
    rho, angle, relay = experiment(data, dt, dx)
    q = np.vdot(v, pt(rho)@v).real
    equal(q, np.trace(O@rho))
    raw = bit(rho, relay, old, sym=False)
    four = bit(rho, relay, new)
    noisy = bit(rho, relay, new, (.3, 0.))
    equal(raw, .5-relay[1]*q/4)
    equal(four, .5-relay[1]*q/(2*LAMBDA))
    equal(noisy, .5+.7*(four-.5))
    return (q, angle, raw, four, noisy, np.linalg.eigvalsh(pt(rho))[0])


def exact():
    # Imported inequalities from bounds.py for total mismatch <= 1/50.
    lam = Q(11381, 10000)
    assert (3*lam-2)**2 > 2
    contrast = Q(87, 100)
    neg = Q(4, 100)
    for attenuation, slack, margin, n in [(Q(1), Q(0), Q("0.0075"), 48000),
                                           (Q("0.70"), Q(0), Q("0.0053"), 95000),
                                           (Q("0.70"), Q(".001"), Q("0.0048"), 116000)]:
        gain = neg*contrast*attenuation/(2*lam)
        assert gain >= 2*margin+slack
        k = 2*n*margin**2
        assert sum(k**j/factorial(j) for j in range(24)) > 200
        print("retained fraction", attenuation, "contrast slack", slack,
              "gain x 1e6 >", int(10**6*(gain-slack/2)),
              "threshold", Q(1, 2)+slack/2+margin, "N", n, "each error < 1/200")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use plain Python with assertions enabled.")
    old = original()
    new = compressed()
    LAMBDA = (2+sqrt(2))/3
    equal(verify(old), 2)
    equal(verify(new), LAMBDA)
    print("8 and 4 local products reproduce O. Weight sums 2 and %.9f" % LAMBDA)
    dual()
    data = terms(400)
    rows = [list(map(float, line.split())) for line in
            Path(__file__).with_name("arrival.txt").read_text(encoding="utf8").splitlines()
            if len(line.split()) == 4 and line.split()[0][0] in "-0123456789"]
    assert len(rows) == 16
    for dt, q, alpha, prob in rows:
        equal(check(data, dt, 0., old, new)[:3], (q, alpha, prob), 5.1e-10)
    print("Ordered Weyl Gram matrices and local bit agree with 16 rounded arrival rows")
    print("Massless check dt dx q omega original four noisy minPT")
    for dt, dx in [(0., 0.), (-.02, 0.), (.02, 0.), (0., .02), (.01, -.01), (-1.8, 0.)]:
        result = check(data, dt, dx, old, new)
        equal(result, check(terms(800), dt, dx, old, new), 1e-10)
        print("%+.2f %+.2f" % (dt, dx), *("%.9f" % x for x in result))
    rho0 = np.kron(proj(R[1]), proj(C[2]))
    _, _, relay = experiment(data, 0., 0.)
    naive = bit(rho0, relay, new, (.3, 0.), False)
    sym = bit(rho0, relay, new, (.3, 0.), True)
    equal(naive, .5+.05/LAMBDA)
    equal(sym, .5)
    print("Separable control, asymmetric flips 30%%,0%%, plain %.9f masked %.9f" % (naive, sym))
    print("Rational margins assuming q <= -0.04, relay >= 0.87")
    exact()
