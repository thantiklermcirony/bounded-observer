"""R273. Two vacuum ancillas, parity-even quadratic pulses and pair readout.

Direct forward evolution in the six-mode Fock space. Compare conditional
record frequencies with the interaction-picture trace on the four-site path.

With B = X(t)X(s) and after factoring out the common final evolution, the
even amplitudes in order 00,11 are cos(theta)cos(eta) times (I, gain*B),
where gain = tan(theta)tan(eta)exp(i*phase). The 00 output at the two
quadratic readouts is proportional to I + gain*B and I - i*gain*B,
respectively. Use the 00 minus 11 survivor frequency divided by twice
the unrotated 00 frequency in each case. These are the real and imaginary
parts of gain*Tr(G B rho)/Tr(G rho). Only the first is needed for real
gain. A stable complex gain is measured at coincident pulse times.
"""

import os
if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[name] = "1"

from math import cos, pi, sin, sqrt, tan
import numpy as np


N = 4
D = 1 << N
DT = 0.25
END = 3*N
TOL = 2e-11


def adj(x):
    return x.conj().T


def check(x, y):
    assert np.max(np.abs(x-y)) < TOL


def annihilation(n, j):
    z = np.diag([1., -1.])
    op = np.ones((1, 1))
    for _ in range(j):
        op = np.kron(op, z)
    return np.kron(np.kron(op, [[0., 1.], [0., 0.]]), np.eye(1 << (n-j-1)))


def parity(n):
    return np.diag([(-1)**bin(i).count("1") for i in range(1 << n)])


def path():
    # The free Hamiltonian is number conserving. The pulses need only preserve
    # total parity. Use occupation order (ancilla A, ancilla B, system).
    links = [0.95, 1.2, 0.65]
    h = np.diag(links, 1) + np.diag(links, -1)
    c = [annihilation(N, j) for j in range(N)]
    h0 = sum(jump*(adj(x) @ y + adj(y) @ x)
             for jump, x, y in zip(links, c, c[1:]))

    def powers(matrix):
        e, u = np.linalg.eigh(matrix)
        return [(u*np.exp(-1j*j*DT*e)) @ adj(u) for j in range(END+1)]

    small = powers(h)
    free = powers(h0)
    x1 = c[0]+adj(c[0])
    heisenberg = [adj(u) @ x1 @ u for u in free]
    return small, free, heisenberg


def majoranas():
    c, d, f = [annihilation(N+2, j) for j in range(3)]
    a, b, b90, x = c+adj(c), d+adj(d), 1j*(adj(d)-d), f+adj(f)
    # x includes the Jordan-Wigner strings on both auxiliary modes.
    for i, left in enumerate((a, b, b90, x)):
        for j, right in enumerate((a, b, b90, x)):
            check(left @ right + right @ left, 2*(i == j)*np.eye(4*D))
    return a, b, b90, x


def rotation(k, angle):
    eye = np.eye(4*D)
    check(adj(k), -k)
    check(k @ k, -eye)
    check(parity(N+2) @ k, k @ parity(N+2))
    return cos(angle)*eye + sin(angle)*k


def settings(theta, eta, phase):
    a, b, b90, x = majoranas()
    # The second pulse may have an unknown but stable angle and phase.
    tilted = cos(phase)*b + sin(phase)*b90
    first = rotation(a @ x, theta)
    second = rotation(tilted @ x, eta)
    real = rotation(a @ b, -pi/4)
    imag = rotation(a @ b90, -pi/4)
    return first, second, real, imag


def flight(u, s, t, gates):
    first, second, real, imag = gates
    # Restrict the two ancilla inputs to vacuum. Evolve only forward, first
    # to s, then to t, then to the same final tick for every timing pair.
    state = first[:, :D] @ u[s]
    state = second @ np.kron(np.eye(4), u[t-s]) @ state
    state = np.kron(np.eye(4), u[END-t]) @ state
    check(adj(state) @ state, np.eye(D))
    return [x.reshape(4, D, D) for x in (state, real @ state, imag @ state)]


def ensemble(u, rng):
    """Unknown states and fixed final effects, all commuting with parity."""
    vac = np.eye(D, dtype=complex)[:, 0]
    phi = 0.3*vac.copy()
    phi[3 << (N-2)] = sqrt(0.91)*np.exp(-1j*pi/4)
    post = u[END] @ phi
    tests = [(np.outer(vac, vac.conj()), np.outer(post, post.conj())),
             (np.eye(D)/D, np.eye(D))]
    p = parity(N)

    def positive(rank):
        z = rng.normal(size=(D, rank))+1j*rng.normal(size=(D, rank))
        w = z @ adj(z)
        return w+p @ w @ p

    for i in (1, 2, 4, 7, D):
        r = positive(i)
        e = positive(i+1)
        tests.append((r/r.trace().real, e/np.linalg.eigvalsh(e)[-1]))
    return tests


def readout(blocks, rho, effect):
    """Use only survivor fractions of the two even records in each setting."""
    even = []
    for maps in blocks:
        weights = np.array([np.trace(effect @ k @ rho @ adj(k)) for k in maps])
        assert np.max(abs(weights.imag)) < TOL and np.min(weights.real) > -TOL
        assert weights.real.sum() < 1+TOL
        even.append(weights.real[[0, 3]])  # keep 00 and 11, discard 01 and 10
    even = np.array(even)
    sums = even.sum(axis=1)
    check(sums, sums[0])
    assert min(sums) > TOL
    q = even/sums[:, None]
    assert q[0, 0] > TOL
    delta = (q[1:, 0]-q[1:, 1])/(2*q[0, 0])
    return complex(*delta), even[0, 0]


def main():
    small, free, op = path()
    tests = ensemble(free, np.random.default_rng(273))
    pairs = [(N, N+j) for j in range(2*N)] + [(N-j, N) for j in range(1, N+1)]
    target_pair = (0, N)
    count = 0
    print("Four-site path, links 0.95 1.20 0.65. Two vacuum auxiliary modes.")
    print("Sample vacuum with even postselection at s=0, t=1 and deadline 3.")
    print("controls    gain Re    gain Im    raw Re   real-only   corrected    target")
    for name, theta, eta, phase in (("balanced", pi/4, pi/4, 0.0),
                                   ("reversed", pi/5, -pi/6, 0.0),
                                   ("tilted", pi/4, pi/4, 0.55)):
        gates = settings(theta, eta, phase)
        gain = tan(theta)*tan(eta)*np.exp(1j*phase)
        calibration = []
        for s, t in pairs:
            blocks = flight(free, s, t, gates)
            product = op[t] @ op[s]
            check(blocks[0][0], cos(theta)*cos(eta)*free[END])
            check(blocks[0][3], sin(theta)*sin(eta)*np.exp(1j*phase)*free[END] @ product)
            for j, (rho, effect) in enumerate(tests):
                g = adj(free[END]) @ effect @ free[END]
                w0 = np.trace(g @ rho).real
                assert w0 > TOL
                target = np.trace(g @ product @ rho)/w0
                reverse = np.trace(g @ adj(product) @ rho)/w0
                check((target.real+reverse.real)/2, small[t-s][0, 0].real)
                raw, blank = readout(blocks, rho, effect)
                check(blank, (cos(theta)*cos(eta))**2*w0)
                check(raw, gain*target)
                if s == t:
                    check(target, 1.)
                    calibration.append(raw)
                # Only the measured zero-lag value calibrates this ratio.
                corrected = raw/calibration[j]
                check(corrected, target)
                real_only = raw.real/calibration[j].real
                if not phase:
                    check(real_only, target.real)
                if j == 0 and (s, t) == target_pair:
                    assert target.real > 1
                    if name == "balanced":
                        check(raw.real, target.real)
                    elif name == "reversed":
                        assert raw.real < 0
                    else:
                        assert abs(real_only-target.real) > 0.1
                    shown = [calibration[j].real, calibration[j].imag, raw.real,
                             real_only, corrected.real, target.real]
                    print(f"{name:9s}" + "".join(f"{0. if abs(x) < TOL else x:11.6f}"
                                                 for x in shown))
                count += 1
    print(count, "conditional comparisons passed within 2e-11.")
    print(len(tests), "state/effect pairs,", len(pairs), "timings, 3 control settings.")
    print("Odd records discarded. Real calibration corrects a stable signed gain.")
    print("A tilted pulse biases real-only calibration. Both quadratures correct it.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
