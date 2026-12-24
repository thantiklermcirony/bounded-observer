"""Seven spins on straight rapidity lines. NumPy only, no samples or fit."""
import itertools
from fractions import Fraction as Q
from math import pi, sqrt, tanh
import numpy as np

# Tensor slots are fixed at the initial left-to-right order throughout.
FL, NL, A, B, C, NR, FR = range(7)
LABEL = ('farL', 'nearL', '1', '2', '3', 'nearR', 'farR')
NEAR, FAR = sqrt(5/4), 0.5
S = np.array([-1., -1.5 + NEAR, 1.5, 0, -1.5, 1.5 - NEAR, 1.])

IDENTITY = np.eye(128)
PERM = {(i, j): np.arange(128).reshape((2,)*7).swapaxes(i, j).ravel()
        for i, j in itertools.combinations(range(7), 2)}
PROBES = ((NL, C), (A, NR), (FL, C), (A, FR))
SS = (A, C)
NN = (NL, NR)
FF = (FL, FR)
GAIN = Q(16, 81)


def schedule(middle, s=S, quiet=False):
    """Enumerate every future meeting. t=0 is the finite preparation time."""
    velocity = np.array([tanh(pi * a) for a in s])
    positions = [-6, -4, -2, middle, 2, 4, 6]
    events = sorted(((positions[j]-positions[i])/(velocity[i]-velocity[j]), (i, j))
                    for i, j in PERM if velocity[i] > velocity[j])
    order = [pair for t, pair in events]
    wanted = [(A, B), (A, C), (B, C)]
    if middle > 0:
        wanted.reverse()
    assert order[:3] == wanted and len(events) == 7
    assert set(order[3:5]) == set(PROBES[:2]) and set(order[5:]) == set(PROBES[2:])
    assert all(abs(t-u) > 1e-6 or set(p).isdisjoint(q)
               for (t, p), (u, q) in itertools.combinations(events, 2))
    if quiet:
        return order
    print(f"middle {middle:+.1f} | " + ", ".join(
        f"{LABEL[i]}:{LABEL[j]} at {t:.6f}" for t, (i, j) in events))
    return order


def prepared(pair):
    # rank-32 normalized singlet projector tensored with five mixed spins.
    return (IDENTITY - IDENTITY[PERM[pair], :])/64


def encounter(rho, pair, coherent, s=S):
    p = PERM[pair]
    i, j = pair
    d = s[i] - s[j]
    assert d > 0
    new = d*d*rho + rho[p, :][:, p]
    if coherent:
        new = new + 1j*d*(rho[:, p] - rho[p, :])
    return new/(1 + d*d)


def select(rho, pair):
    return (rho - rho[PERM[pair], :])/2


def outcome(rho, *pairs):
    for pair in pairs:
        rho = select(rho, pair)
    tr = np.trace(rho)
    assert abs(tr.imag) < 2e-13
    return tr.real


def read(rho, coherent):
    delta = outcome(rho, SS) - .25
    g = float(GAIN)
    b = 64/405 if coherent else 0.
    expected = (.25+g*delta, .25+g*delta, 1/16+(g-b)*delta/2)
    assert np.allclose((outcome(rho, NN), outcome(rho, FF)), (.25, .25))
    # Collision order around each arm matters. Left and right commute.
    for pair in PROBES:
        rho = encounter(rho, pair, coherent)
    assert abs(np.trace(rho)-1) < 2e-13
    assert np.max(np.abs(rho.conj().T-rho)) < 2e-13
    observed = (outcome(rho, NN), outcome(rho, FF), outcome(rho, NN, FF))
    assert max(abs(a-b) for a, b in zip(observed, expected)) < 2e-13
    n, f, joint = observed
    assert min(joint, n-joint, f-joint, 1-n-f+joint) > -2e-13
    assert abs(joint-outcome(rho, FF, NN)) < 2e-13
    return np.array((delta+.25, n, f, joint))


def frac(x):
    y = Q(float(x)).limit_denominator(10**7)
    assert abs(float(y)-x) < 2e-13
    return str(y)


def interval_schedule():
    # Independent errors in each s. Monotonic tanh bounds every denominator.
    eps = .0005
    lo = [tanh(pi*(a-eps)) for a in S]
    hi = [tanh(pi*(a+eps)) for a in S]
    for m in (-.5, .5):
        x = [-6, -4, -2, m, 2, 4, 6]
        hits = schedule(m, quiet=True)
        windows = {}
        for i, j in PERM:
            if (i, j) in hits:
                assert lo[i] > hi[j]
                windows[i, j] = ((x[j]-x[i])/(hi[i]-lo[j]), (x[j]-x[i])/(lo[i]-hi[j]))
            else:
                assert hi[i] < lo[j]
        stages = [[p] for p in hits[:3]] + [hits[3:5], hits[5:]]
        for first, second in zip(stages[:-1], stages[1:]):
            assert max(windows[p][1] for p in first) < min(windows[p][0] for p in second)
    print("PASS schedule endpoint bounds for |error in s| <= 0.0005, both middle intercepts")
    print("Per-record systematic ceiling 0.007, remaining model separation > 0.0238")


def randomized_control():
    # Endpoint comparison for the optional randomized-setting optimization.
    for coherent in (False, True):
        gains = np.zeros(2)
        for near, weight in ((.5, 175/682), (1.5, 1-175/682)):
            s = S.copy()
            s[NL], s[NR] = near-1.5, 1.5-near
            for m in (-.5, .5):
                schedule(m, s, quiet=True)
            rho = prepared(SS)
            for p in PROBES:
                rho = encounter(rho, p, coherent, s)
            gains += weight*(np.array([outcome(rho, NN), outcome(rho, FF)])-.25)/.75
        assert np.max(np.abs(gains-80/341)) < 2e-13
    print("PASS randomized endpoint gains 80/341 with parallel lines permitted")


def run():
    orders = [schedule(m) for m in (-.5, .5)]
    print("rule        source order   P13       near      far       both       covariance")
    for coherent in (True, False):
        label = 'coherent' if coherent else 'random'
        results = np.zeros((2, 2, 4))
        for i, source in enumerate(((A, B), (B, C))):
            for j, order in enumerate(orders):
                rho = prepared(source)
                for p in order[:3]:
                    rho = encounter(rho, p, coherent)
                results[i, j] = read(rho, coherent)
        for i, name in enumerate(('12', '23', 'fair')):
            for j, order in enumerate(('12', '23', 'fair')):
                idx = [i] if i != 2 else [0, 1]
                jdx = [j] if j != 2 else [0, 1]
                values = results[np.ix_(idx, jdx)].mean(axis=(0, 1))
                p, n, f, joint = values
                if coherent or i == 2 or j == 2:
                    exact = ((.25, .25, .25, 1/16) if coherent else
                             (.25+162/845, 973/3380, 973/3380, 1101/13520))
                    assert max(abs(a-b) for a, b in zip(values, exact)) < 2e-13
                print(f"{label:11} {name:6} {order:7} " +
                      " ".join(f"{frac(x):9}" for x in values) + f" {0.0 if abs(joint-n*f)<1e-14 else joint-n*f:+.10f}")
        # Control with one known singlet at the meter input, no triple.
        values = read(prepared(SS), coherent)
        print(f"control singlet 13, {label}, near {frac(values[1])}, far {frac(values[2])}, "
              f"both {frac(values[3])}")
    randomized_control()
    interval_schedule()
    print("PASS all future encounters, 128x128 evolutions, both joint readout orders and marginals")
    print("Fractions from floating-point results are reconstructions checked to 2e-13.")


if __name__ == "__main__":
    run()
