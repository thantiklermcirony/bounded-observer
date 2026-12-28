"""R346. Audit two local measurement histories on the full signed square.

Run with Python 3.11 and NumPy. Times are Jt/hbar and inverse temperatures
are beta*J. Every probability is per launch, including the first outcome.
No measurement simulator uses the predicted spectral-gap expression.
"""
from functools import reduce
from math import ceil, log, pi, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")

TOL = 3e-11
SEED = 3462026
RNG = np.random.default_rng(SEED)
I = np.eye(16)
PAIRS = ((0, 2), (1, 3))  # LR, TB
TIMES = (pi / (2 * sqrt(2)), pi / 2)
DELTAS = (-4., -1.25, -4/7, 0., 4/7, 1.25, 4.)


def check(x, y):
    assert np.max(np.abs(np.subtract(x, y))) < TOL


def sites(op):
    return [reduce(np.kron, [op if k == j else np.eye(2) for k in range(4)])
            for j in range(4)]


X = sites(np.array([[0, 1], [1, 0]]))
Y = sites(np.array([[0, -1j], [1j, 0]]))
N = sites(np.diag([0., 1.]))
charge = sum(N)
P = [np.diag((charge.diagonal() == k).astype(float)) for k in range(5)]


def hamiltonian(delta):
    h = np.zeros_like(I)
    for i, j, sign in ((0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, -1)):
        h += (sign * (X[i] @ X[j] + Y[i] @ Y[j]) / 2).real
        h += delta * N[i] @ N[j]
    check(h, h.T)
    check(h @ charge, charge @ h)
    return h


def propagate(h, t):
    energies, vectors = np.linalg.eigh(h)
    u = (vectors * np.exp(-1j * t * energies)) @ vectors.T
    check(u.conj().T @ u, I)
    return u


def histories(rho, u):
    # Joint probabilities in order C_LR, F_LR, C_TB, F_TB.
    # The two arms differ only by whether the other site is also read.
    result = []
    for i, j in PAIRS:
        initial, extra, final = N[i], N[j], N[i] @ N[j]
        def prob(m):
            branch = final @ u @ m @ initial
            value = np.trace(branch @ rho @ branch.conj().T)
            check(value.imag, 0)
            assert -TOL <= value.real <= 1 + TOL
            return value.real
        result.extend([prob(I), prob(extra) + prob(I - extra)])
    return np.array(result)


def contrasts(q):
    return q[::2] - q[1::2]


def spectrum(h, k):
    # Diagonalize only within a given number sector to resolve degeneracies.
    basis = I[:, P[k].diagonal() == 1]
    e, v = np.linalg.eigh(basis.T @ h @ basis)
    return e, basis @ v


def gibbs(h, beta, k=None, mu=0.):
    e, v = np.linalg.eigh(h - mu * charge)
    r = (v * np.exp(-beta * e)) @ v.T
    if k is not None:
        r = P[k] @ r @ P[k]
    return r / np.trace(r)


def random_mixture(h, passive, uniform_two=False):
    # Independent sector weights. Randomize populations and rotate inside
    # each degenerate energy subspace, allowing genuine complex coherences.
    weights = RNG.dirichlet(np.ones(5))
    r = np.zeros((16, 16), complex)
    for k, weight in enumerate(weights):
        e, v = spectrum(h, k)
        w = RNG.dirichlet(np.ones(len(e)))
        if passive:
            w = np.sort(w)[::-1]
        if uniform_two and k == 2:
            w[:] = 1 / 6
        cuts = np.flatnonzero(np.diff(e) > 1e-8) + 1
        for ix in np.split(np.arange(len(e)), cuts):
            size = (len(ix), len(ix))
            z = RNG.normal(size=size) + 1j * RNG.normal(size=size)
            rotate, _ = np.linalg.qr(z)
            vectors = v[:, ix] @ rotate
            r += weight * (vectors * w[ix]) @ vectors.conj().T
    return r


def geometry(h, delta):
    # The two rank-two end projectors are obtained by numerical spectral
    # sorting. Resolve each into its x=LR and y=TB channels independently.
    omega = sqrt(4 + delta**2 / 4)
    e, v = spectrum(h, 2)
    check(e, np.repeat([delta/2 - omega, delta, delta/2 + omega], 2))
    ends = [a @ a.T for a in (v[:, :2], v[:, -2:])]
    gap_op = ends[0] - ends[1]
    channels = []
    for i, j in PAIRS:
        x = np.diag(P[2] @ N[i] @ N[j])
        a, b = [pr @ x / np.linalg.norm(pr @ x) for pr in ends]
        channels.append(np.outer(a, a) - np.outer(b, b))
    check(sum(channels), gap_op)
    return omega, channels, gap_op


def audit(rho, h, delta, geometry_data, propagators, passive=False):
    check(rho, rho.conj().T)
    check(rho @ h, h @ rho)
    check(np.trace(rho), 1)
    assert np.linalg.eigvalsh(rho).min() >= -TOL
    omega, channels, gap_op = geometry_data
    gaps = np.array([np.trace(rho @ a).real for a in channels])
    gap = np.trace(rho @ gap_op).real
    check(sum(gaps), gap)
    r = P[2] @ rho @ P[2]
    distance = sum(abs(np.linalg.eigvalsh(r - P[2] * np.trace(r) / 6))) / 2
    if passive:
        assert gaps.min() >= -TOL
        assert 6 * distance / 5 - TOL <= gap <= 2 * distance + TOL
    for t, u in propagators:
        measured = contrasts(histories(rho, u))
        scale = delta * sin(omega * t)**2 / omega**3
        check(measured, scale * gaps)
        check(sum(measured), scale * gap)
        # Direct control for leakage from the three-particle sector.
        check(contrasts(histories(P[3] @ rho @ P[3], u)), 0)
        if passive and abs(scale * gap) > TOL:
            assert sum(measured) * delta > 0
    return gap, distance


def random_checks():
    counts = np.zeros(2, dtype=int)
    for delta in DELTAS:
        h = hamiltonian(delta)
        geom = geometry(h, delta)
        propagators = [(t, propagate(h, t)) for t in TIMES]
        for passive in (False, True):
            for _ in range(32):
                r = random_mixture(h, passive)
                for k in (2, 3):
                    assert np.linalg.norm((P[k] @ r @ P[k]).imag) > 1e-12
                audit(r, h, delta, geom, propagators, passive)
                counts[int(passive)] += 1
        # Test the two temperatures, canonical conditioning, and varying mu.
        for beta in (-2., -.25, 0., .25, 1., 2.):
            for k, mu in ((2, 0.), (None, 0.), (None, delta)):
                r = gibbs(h, beta, k, mu)
                g, _ = audit(r, h, delta, geom, propagators, beta >= 0)
                if beta == 0:
                    check(g, 0)
                else:
                    assert g * beta > 0
                # Reversing both temperature and the sign of the interaction
                # restores every tested history when mu changes sign too.
                opposite = hamiltonian(-delta)
                inv = gibbs(opposite, -beta, k, -mu)
                for t, u in propagators:
                    check(histories(r, u), histories(inv, propagate(opposite, t)))
    print("%d arbitrary stationary mixtures and %d sector-passive mixtures." %
          tuple(counts))
    print("Complex coherences in sectors 2 and 3. Both pair contrasts and sector 3 cancellation passed.")
    print("126 Gibbs checks. Fixed N=2, full, and full with mu=Delta. Both signs of beta and beta=0.")
    print("Joint reversal of Delta, beta and mu preserved every tested probability.")


def charge_coherence():
    # At zero coupling, equal energies occur across different charges.
    # Delta=sqrt(2) also aligns a one-hole level with a one-particle level.
    for delta in (0., sqrt(2), -sqrt(2)):
        h = hamiltonian(delta)
        e, v = np.linalg.eigh(h)
        cuts = np.flatnonzero(np.diff(e) > 1e-8) + 1
        geom = geometry(h, delta)
        prop = [(t, propagate(h, t)) for t in TIMES]
        for _ in range(8):
            r = np.zeros((16, 16), complex)
            for ix in np.split(np.arange(16), cuts):
                z = RNG.normal(size=len(ix)) + 1j * RNG.normal(size=len(ix))
                x = v[:, ix] @ z
                r += np.outer(x, x.conj())
            r /= np.trace(r)
            assert np.linalg.norm(r @ charge - charge @ r) > 1e-8
            audit(r, h, delta, geom, prop)
            diagonal = sum(p @ r @ p for p in P)
            for _, u in prop:
                check(histories(r, u), histories(diagonal, u))
    print("24 cross-charge stationary controls at Delta=0 and +/-sqrt(2). Charge dephasing had no effect.")


def endpoints():
    delta = 4/7
    h = hamiltonian(delta)
    geom = geometry(h, delta)
    prop = [(t, propagate(h, t)) for t in TIMES]
    _, v = spectrum(h, 2)
    for k in range(1, 7):
        r = v[:, :k] @ v[:, :k].T / k
        g, d = audit(r, h, delta, geom, prop, True)
        check(g, [1, 1, 2/3, 1/2, 1/5, 0][k-1])
        check(d, 1 - k/6)
        if k in (1, 5):
            check(g, 6 * d / 5)
    r = P[2] / 6 + (np.outer(v[:, 0], v[:, 0]) - np.outer(v[:, 5], v[:, 5])) / 12
    g, d = audit(r, h, delta, geom, prop, True)
    check(g, 2 * d)
    print("All six ordered uniform prefixes passed. Sharp G/D = 6/5 at k=1,5 and 2 for an endpoint transfer.")


def uniform_control():
    for delta in (4/7, 1.25, 4.):
        h, opposite = hamiltonian(delta), hamiltonian(-delta)
        geom = geometry(h, delta)
        prop = [(t, propagate(h, t)) for t in TIMES]
        other = [propagate(opposite, t) for t in TIMES]
        for _ in range(12):
            r = random_mixture(h, True, uniform_two=True)
            check(audit(r, h, delta, geom, prop, True), (0., 0.))
            check(r @ opposite, opposite @ r)
            for (_, u), v in zip(prop, other):
                check(histories(r, u), histories(r, v))
            # One extra three-outcome history with two successive delays.
            def three(a, b):
                m = N[2] @ b @ (I-N[1]) @ a @ N[0]
                return np.trace(m @ r @ m.conj().T)
            check(three(prop[0][1], prop[1][1]), three(*other))
    print("36 matched uniform N=2 controls. Opposite signs agreed including a three-outcome history.")


def counterexample():
    delta = 4/7
    h = hamiltonian(delta)
    omega, _, gap_op = geometry(h, delta)
    x = np.diag(P[2] @ N[0] @ N[2])
    u = h @ x / 2
    base = gibbs(h, .25, 2)
    rho = base + .1j * (np.outer(x, u) - np.outer(u, x))
    assert np.linalg.eigvalsh(rho).min() >= -TOL
    check(np.trace(rho), 1)
    assert np.linalg.norm(h @ rho - rho @ h) > .1
    # The energy-dephased preparation is unchanged and strictly ordered.
    _, v = spectrum(h, 2)
    for a in np.split(v, 3, axis=1):
        check(a.T @ rho @ a, a.T @ base @ a)
    t = pi / (4 * omega)
    gap = np.trace(rho @ gap_op).real
    expected = delta * sin(omega*t)**2 * gap / omega**3
    observed = sum(contrasts(histories(rho, propagate(h, t))))
    assert observed < 0 < expected
    print("Nonstationary control. Delta=4/7, beta*J=0.25, N=2 plus imaginary x,u coherence 0.10.")
    print("Same energy populations. Stationary prediction %+.8f, actual S %+.8f." % (expected, observed))


def illustration():
    delta = 4/7
    h = hamiltonian(delta)
    t = pi / (2 * sqrt(4 + delta**2 / 4))
    print("Synthetic size example. Delta=4/7, beta*J=1, T=%.8f. Ideal independent launches." % t)
    print("Preparation      Pr(N=2)    C_LR        F_LR        C_TB        F_TB        S           n/arm")
    for label, k, mu in (("N=2", 2, 0.), ("full mu=Delta", None, delta)):
        r = gibbs(h, 1., k, mu)
        q = histories(r, propagate(h, t))
        total = sum(contrasts(q))
        # For n independent Bernoulli launches in each of four arms,
        # one-sided Hoeffding gives Pr(estimated S <= 0) <= exp(-n*S^2/2).
        n = ceil(2 * log(20) / total**2)
        print("%-16s %.8f  %.8f  %.8f  %.8f  %.8f  %+.8f  %d" %
              (label, np.trace(P[2] @ r), *q, total, n))
    print("n/arm bounds wrong-sign probability by 5% at that fixed true S. Four arms. No systematic errors included.")
    h = hamiltonian(4.)
    r = gibbs(h, 1., 2)
    a, b = [sum(contrasts(histories(r, propagate(h, t)))) for t in TIMES]
    check(a, 0)
    assert b > TOL
    print("Delta=4, beta*J=1, N=2. First delay is a revival with S=0. Second S=%+.8f." % b)


if __name__ == "__main__":
    print("Full 16-state histories. Seed %d. Absolute tolerance %.1e." % (SEED, TOL))
    print("Main scan Delta in {0, +/-4/7, +/-1.25, +/-4}. Delays pi/(2 sqrt(2)) and pi/2.")
    random_checks()
    charge_coherence()
    endpoints()
    uniform_control()
    counterexample()
    illustration()
