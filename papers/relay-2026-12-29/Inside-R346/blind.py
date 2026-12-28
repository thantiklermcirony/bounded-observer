"""R346. Recover a signed interaction without knowing the delay law.

The simulator works with 16 by 16 density matrices and ideal measurements.
It takes exact finite mixtures of delays, without shot noise. Only the two
endpoints of each history are measured. The inverse uses measured rates
alone. Run with Python 3.11 and NumPy alongside passive.py.
"""
from math import pi, sqrt, atan2
import numpy as np
import passive as sq

if not __debug__:
    raise RuntimeError("Assertions required.")

SEED = 346104
RNG = np.random.default_rng(SEED)
TOL = 3e-10
I, N, P2 = sq.I, sq.N, sq.P[2]
Q = (I - 2*N[0]) @ (I - 2*N[2])
PLUS, MINUS = (I + Q)/2, (I - Q)/2


def check(a, b):
    assert np.max(np.abs(np.subtract(a, b))) < TOL, (a, b)


def probability(p, r):
    x = np.trace(p @ r)
    check(x.imag, 0.)
    assert -TOL <= x.real <= 1 + TOL
    return x.real


def select_two(r):
    # The final number filter is equivalent to filtering first because
    # the two readouts and all propagators commute with total charge.
    x = P2 @ r @ P2
    return x / np.trace(x)


def simulate(rho, h, delays, weights, frozen=False):
    """Return A, four P(+,-), four P(-,+), f_L and f_full.

    Each positive delay has probability w in every draw. In the deliberate
    failure control one delay is redrawn per launch and reused within it.
    """
    check(sum(weights), 1.)
    assert len(weights) == len(delays) and min(weights) > 0 and min(delays) > 0
    check(rho, P2 @ rho @ P2)
    check(np.trace(rho), 1.)
    check(rho @ h, h @ rho)
    unitaries = [sq.propagate(h, t) for t in delays]

    def channel(r):
        return sum(w * (u @ r @ u.conj().T) for w, u in zip(weights, unitaries))

    def transitions(first, last):
        start = first @ rho @ first    # The Lüders projection preserves the block
        r = start
        out = []
        for n in range(1, 5):
            if frozen:
                powers = [np.linalg.matrix_power(u, n) for u in unitaries]
                r = sum(w * (v @ start @ v.conj().T) for w, v in zip(weights, powers))
            else:
                # Evolve the full mixture left by n-1 independent draws.
                # There is no intermediate projection or delay label.
                r = channel(r)
            out.append(probability(last, r))
        return np.array(out)

    local = N[0] @ rho @ N[0] + (I-N[0]) @ rho @ (I-N[0])
    full = np.diag(rho.diagonal())
    return (probability(PLUS, rho), transitions(PLUS, MINUS), transitions(MINUS, PLUS),
            probability(PLUS, channel(local)), probability(PLUS, channel(full)))


def infer(A, forward_three, reverse_one):
    """The fourth endpoint and the local-control results are withheld."""
    r1, r2, r3 = forward_three / A
    assert r1 > TOL
    B = reverse_one/r1
    M = 1-A-B
    z = A-B
    R = (2*r1-r2)/r1
    V = (3*r1-3*r2+r3)/r1
    disc = 9*R**2-8*V
    assert disc >= -TOL
    a = (3*R+sqrt(max(disc, 0.)))/4
    assert a > 0
    b2 = a*(a-R)
    K = 2*r1/a
    assert b2 >= -TOL and (1-a)**2+b2 <= 1+TOL
    assert 0 < K <= 1+TOL
    r4 = K/2 * (1 - ((1-a)**4 - 6*(1-a)**2*b2 + b2**2))
    # In exact arithmetic K=1 singles out zero. A sign requires nonzero
    # z for K<1. These thresholds serve only to compare numerical examples.
    if abs(K-1) < TOL:
        delta = 0.
    elif abs(z) < TOL:
        delta = None
    else:
        delta = np.sign(z)*4*sqrt(1/K-1)
    return B, M, z, a, b2, K, delta, r4


def validate(rho, delta, delays, weights, uniform=False):
    h = sq.hamiltonian(delta)
    A, f, g, local, full = simulate(rho, h, delays, weights)
    B, M, z, a, b2, K, estimated, r4 = infer(A, f[:3], g[0])
    rates = f/A
    check(g, B*rates)
    check(r4, rates[3])
    check(local-full, rates[0]*z/2)
    check(full, A + rates[0]*(1-3*A)/2)
    # Independent spectral and timing information enters only this audit.
    omega = sqrt(4+delta**2/4)
    phi = np.dot(weights, np.exp(2j * omega * np.array(delays)))
    check([a, b2, K], [1-phi.real, phi.imag**2, 4/omega**2])
    _, v = sq.spectrum(h, 2)
    low, dark, high = [probability(w @ w.T, rho) for w in np.split(v, 3, axis=1)]
    check(M, dark)
    check(z, delta*(low-high)/(2*omega))
    if uniform:
        assert estimated is None and abs(z) < TOL and abs(delta) > 0
    else:
        check(estimated, delta)
    return A, B, rates, local, full


def random_audit():
    for delta in (-4., -1.25, -4/7, 0., 4/7, 1.25, 4.):
        h = sq.hamiltonian(delta)
        for i in range(48):
            raw = sq.random_mixture(h, passive=True)
            rho = select_two(raw)
            assert np.linalg.norm(rho.imag) > 1e-12
            count = 1 + i % 4
            # Broad phase support, away from an unresolved first transition.
            delays = RNG.uniform(.15, .94, count)
            weights = RNG.dirichlet(np.ones(count))
            validate(rho, delta, delays, weights)
        if delta:
            validate(P2/6, delta, [.35, .81], [.3, .7], uniform=True)
        # A delay supported entirely on revivals gives no inverse.
        t = pi/sqrt(4+delta**2/4)
        _, f, g, local, full = simulate(rho, h, [t, 2*t], [.3, .7])
        check(f, 0.)
        check(g, 0.)
        check(local-full, 0.)
    print("336 nonuniform passive states, random complex rotations within degenerate energies.")
    print("One to four delay atoms. Delta in {0, +/-4/7, +/-1.25, +/-4}.")
    print("First three forward rates and one reverse joint probability recovered signed Delta.")
    print("Fourth rate, reverse transitions, dark weight, and both local dephasings matched.")
    print("Six uniform controls lost the sign. Seven revival controls had zero transition rates.")


def example(k, phi, frozen=False):
    # For each k choose the same dark weight 1/3 and z=1/6. Populate
    # both members of each energy doublet equally. The weights are passive.
    delta = 4*k/sqrt(1-k*k)
    omega = sqrt(4 + delta**2/4)
    h = sq.hamiltonian(delta)
    _, v = sq.spectrum(h, 2)
    groups = np.array([1/3 + 1/(12*k), 1/3, 1/3 - 1/(12*k)])
    assert groups[0] >= groups[1] >= groups[2] >= 0
    rho = (v * np.repeat(groups / 2, 2)) @ v.T
    if frozen:
        phases, weights = [pi/3, 2*pi/3], [.75, .25]
    else:
        # Two antipodal phases realize the desired characteristic phi.
        alpha = atan2(phi.imag, phi.real) + 2*pi
        phases, weights = [alpha, alpha+pi], [(1+abs(phi))/2, (1-abs(phi))/2]
    delays = np.array(phases)/(2*omega)
    if not frozen:
        validate(rho, delta, delays, weights)
    return simulate(rho, h, delays, weights, frozen)


def prefix(data, length):
    A, f, g, local, full = data
    return np.r_[A, f[:length], g[:length], local, full]


def identical_two():
    one = example(1/2, .5)
    two = example(3/4, (1+1j*sqrt(15))/7)
    check(prefix(one, 2), prefix(two, 2))
    A, f, g = one[:3]
    check([A, g[0]*A/f[0], f[0]/A, f[1]/A], [5/12, 1/4, 3/16, 9/32])
    check((f[2]-two[1][2])/A, 255/3136)
    print("Two rates cannot suffice in general. k=1/2 or 3/4, phi=1/2 or (1+i sqrt(15))/7.")
    print("A=5/12, B=1/4, r1=3/16, r2=9/32 and both local checks agree. Third rates differ by 255/3136.")


def frozen_failure():
    data = example(1/2, None, frozen=True)
    A, f, g = data[:3]
    check(f/A, [9/32, 9/16, 9/16, 9/16])
    B, M, z, a, b2, K, estimated, r4 = infer(A, f[:3], g[0])
    check([a, b2, K, r4], [1/sqrt(2), .5, 9*sqrt(2)/16, 9*sqrt(2)/32])
    # An actual iid passive device can reproduce the first three readings
    # of this correlated clock, including the reverse and local controls.
    mimic = example(sqrt(1-K), 1-a+1j*sqrt(b2))
    check(prefix(data, 3), prefix(mimic, 3))
    check(mimic[1][3]/A, r4)
    assert abs(r4-f[3]/A) > .16
    print("Shared-delay failure. Reuse a phase pi/3 or 2pi/3, probabilities 3/4 and 1/4.")
    print("A different iid passive device matches the first three rates, reverse and local controls.")
    print("True Delta %.8f, inferred %.8f. Fourth rate predicted %.8f, observed %.8f." %
          (4/sqrt(3), estimated, r4, f[3]/A))


if __name__ == "__main__":
    sq.RNG = RNG
    print("Normalized N=2 in the 16-state square. Seed %d. Absolute tolerance %.1e." % (SEED, TOL))
    random_audit()
    identical_two()
    frozen_failure()
