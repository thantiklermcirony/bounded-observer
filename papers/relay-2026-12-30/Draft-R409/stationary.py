"""Stationary.md. Synthetic checks. Needs the sibling R408 device.py and NumPy."""
from math import pi, sqrt, log, cosh
from pathlib import Path
from runpy import run_path

import numpy as np


def adj(x):
    return x.conj().swapaxes(-1, -2)


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=1e-10)


def model():
    root = Path(__file__).resolve().parent.parent
    choices = [root/"Draft-R408", root/"R408", root/"R408-tolerance",
               root.parent/"outputs"/"Draft-R408"]
    return run_path(str(next(d/"device.py" for d in choices if (d/"device.py").is_file())))


def kernel(x):
    # Uniform mean of 1-cos(x u), u in [0,1].
    return np.where(np.abs(x) < .001,
                    x*x*(1/6-x*x/120+x**4/5040), 1-np.sinc(x/pi))


def calibration(A, gap, weights, h):
    return ((np.abs(A)**2)*weights*kernel(h*gap)).sum(axis=(-2, -1))/2


def paired(rho, a, b):
    # Actual sequential Lüders probability, first a then b (Heisenberg).
    i = np.eye(len(a))
    return sum(np.trace(rho@(i+s*a)@(i-s*b)@(i+s*a)).real/8 for s in (-1, 1))


def unitary(rng, d):
    return np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]


def random_trials(P):
    rng = np.random.default_rng(40922)
    for n in range(60):
        d = 2*(2+n % 4)
        v = unitary(rng, d)
        a = adj(v)@np.kron(P, np.eye(d//2))@v
        e = rng.normal(size=d)*10**rng.uniform(-2, 2)
        gap = e[:, None]-e
        weights = rng.dirichlet(2*np.ones(d))
        sigma = np.diag(weights)
        m = calibration(a, gap, weights, 1.)
        x = unitary(rng, 2*d)[:, 0].reshape(d, 2)
        rho = x@adj(x)
        y = x/np.sqrt(weights[:, None])
        kappa = np.linalg.eigvalsh(adj(y)@y)[-1]
        t = rng.random()
        at = a*np.exp(1j*t*gap)
        z = (at-a)/2
        for j in range(3):
            r = np.trace(sigma@z[j]@z[j]).real
            close(paired(sigma, a[j], at[j]), r)
            close(paired(rho, a[j], at[j]), np.trace(rho@z[j]@z[j]).real)
            assert r <= 3*m[j]+1e-12
            assert abs(np.trace(rho@z[j]))**2 <= (kappa-1)*r+1e-12
            assert abs(np.trace(adj(x)@z[j]@x@P[j].T))**2 <= kappa*r+1e-12
        # Trace the environment, keeping a two-level reference.
        def sr(s):
            w = (v@(np.exp(-1j*s*e)[:, None]*x)).reshape(2, d//2, 2)
            c = w.transpose(0, 2, 1).reshape(4, d//2)
            return c@adj(c)
        start = 7*rng.random()
        dist = abs(np.linalg.eigvalsh(sr(start+t)-sr(start))).sum()/2
        assert dist**2 <= 3*kappa*m.sum()+1e-10
        # The triangular age law covers all origins in [2,3], L=2.
        g = gap
        avg = rho*np.exp(-2.5j*g)*np.sinc(g/pi)*np.sinc(1.5*g/pi)
        for s in (2., 2.37, 3.):
            assert np.linalg.eigvalsh(1.5*d*avg-rho*np.exp(-1j*g*s))[0] >= -1e-10
    print("60 stationary calibrations, projective records, reference bounds and age covers passed.")


def sharp_examples():
    for n in (2, 5, 17):
        p = 1/n
        # One active flag out of n, with signed half-change eigenvalues +/-1.
        z = np.zeros(2*n)
        z[:2] = [-1., 1.]
        close(np.mean(z*z), p)
        close((2*n/2)*p, 1.)
        # Uniform on both active signs, with matching reference labels.
        close(n*p, 1.)
        for lam in (.01, 1., 8.):
            q = np.exp(lam*z)
            q /= q.sum()
            budget = q@np.log(q*len(z))
            close(q@z, (budget+log(1+p*(cosh(lam)-1)))/lam)
    print("Three tracial flag sizes and nine entropy-tilted extremizers passed.")


def age_integrals(A, gap, cal, h):
    # Independent quadrature check against a commutator upper bound.
    nodes, weights = np.polynomial.legendre.leggauss(8)
    m = np.zeros((len(cal), len(A)))
    for node, w in zip(nodes, weights):
        z = A*np.expm1(1j*h*(node+1)*gap/2)/2
        m += w*np.einsum("sij,aji->sa", cal, z@z).real/2
    comm = gap*A
    q = np.einsum("sij,aji->sa", cal, adj(comm)@comm).real
    upper = (q+91**3*h)*h*h/12
    assert np.all(m >= 0.) and np.all(m <= upper+1e-15)
    return m, upper


def r408(device):
    H, J = device["hamiltonian"](return_matrices=True)
    e, v = np.linalg.eigh(H)
    gap = e[:, None]-e
    a, b = 57*pi/60, pi
    T, L = b-a, a
    h = T/8192
    A = adj(v)@np.kron(np.eye(4), np.kron(device["P"], np.eye(5)))@v
    w = adj(v)@J
    launched = w@device["STATES"]@adj(w)
    support = np.isclose(abs(e-30*np.rint(e/30)), .5)
    assert support.sum() == 16
    assert len(np.unique(np.round(e[support], 6))) == 8
    stationary = np.diag(support/16)
    twirl = (w@adj(w)/2)*np.sinc(2*gap)*np.exp(-2j*pi*gap)
    close(twirl, stationary)
    assert np.linalg.eigvalsh(16*stationary-launched).min() >= -1e-10
    rates = calibration(A, gap, support/16, h)
    assert max(rates) < 5e-8
    # Ordinary pure input launch followed by two independent random waits.
    chi = np.exp(-.5j*(a+b)*gap)*np.sinc(L*gap/(2*pi))*np.sinc((T+L)*gap/(2*pi))
    cal = launched*chi
    aged, upper = age_integrals(A, gap, cal, h)
    C = 8*(1+T/L)
    close(C, 160/19)
    for s in np.linspace(a, b, 7):
        assert np.linalg.eigvalsh(C*cal-launched*np.exp(-1j*s*gap)).min() >= -1e-10
    assert upper.max() < 6e-8
    cap1 = .004+91*h+2*sqrt(45*5e-8)
    cap2 = .004+91*h+2*sqrt(4.5*C*6e-8)
    assert max(cap1, cap2) < .009
    print(f"R408 stationary maximum {max(rates):.6g}, enclosed signed error {cap1:.9f}.")
    print(f"R408 aged maximum {aged.max():.6g} by quadrature, commutator cap {upper.max():.6g}.")
    print(f"R408 finite-rank enclosed signed error {cap2:.9f}.")
    h /= 2
    tracial = calibration(A, gap, np.ones(40)/40, h)
    generic = (91*h)**2/12
    cap3 = .004+91*h+2*sqrt(60*7e-8)
    assert max(tracial) <= generic < 7e-8 and cap3 < .009
    print(f"R408 finer-grid ideal rate cap {generic:.6g}, tracial signed error {cap3:.9f}.")
    print("Synthetic models only. No hardware calibration or sampling claim.")


if __name__ == "__main__":
    m = model()
    random_trials(m["P"])
    sharp_examples()
    r408(m)
