"""Hierarchy.md. Exact branch summation on synthetic finite schedules.

Python 3.11 and NumPy. No random trajectories are used. Every channel is
tested on all four matrix units, including the two non-Hermitian ones.
"""
from functools import lru_cache
from itertools import product
from math import cos, pi, sin, sqrt

import numpy as np


I = np.eye(2, dtype=complex)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
WRITE = np.stack([(I+Z)/2, (I-Z)/2])
INPUT = np.eye(4, dtype=complex).reshape(4, 2, 2)
RESET = -1
TOL = 2e-11


def check(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=0.)


def trace(a):
    return np.trace(a, axis1=-2, axis2=-1)


def thresholds(n):
    theta = pi/(2*n)
    c = 1/(n*sin(theta))
    d = 1/((n-2)*sin(theta)+sin(2*theta))
    return c, d, (c+d)/2


def axis(n, j):
    return cos(j*pi/n)*X+sin(j*pi/n)*Y


@lru_cache(maxsize=None)
def parent(n, deleted, eta):
    """Return effects and conditional signs for every retained question."""
    keep = np.delete(np.arange(n), deleted)
    angles = keep*pi/n
    w = eta*np.column_stack([np.cos(angles), np.sin(angles)])
    g = np.diff(np.vstack([w, -w[0]]), axis=0)/2
    b = np.where(np.arange(n-1)[None, :] < np.arange(n-1)[:, None], 1, -1)
    check(b @ g, w)
    lengths = np.linalg.norm(g, axis=1)
    theta = pi/(2*n)
    check(lengths.sum(), eta*((n-2)*sin(theta)+sin(2*theta)))
    assert lengths.sum() <= 1+TOL
    outcomes = []
    for i, (gx, gy) in enumerate(g):
        for sign in (1, -1):
            means = np.zeros(n, dtype=int)
            means[keep] = sign*b[:, i]
            effects = (lengths[i]*I+sign*(gx*X+gy*Y))/2
            outcomes.append((effects, means))
    # The final effect carries no directional information.
    outcomes.append((max(0., 1-lengths.sum())*I, np.zeros(n, dtype=int)))
    effects = np.array([x[0] for x in outcomes])
    assert np.linalg.eigvalsh(effects).min() >= -TOL
    check(effects.sum(axis=0), I)
    for j in keep:
        plus = sum((1+mu[j])*effect/2 for effect, mu in outcomes)
        check(plus, (I+eta*axis(n, j))/2)
        check(I-plus, (I-eta*axis(n, j))/2)
    return outcomes


@lru_cache(maxsize=None)
def rotations(n, j):
    """First active binary channel, retaining every sampled unitary."""
    eta = thresholds(n)[2]
    e = np.exp(-1j*j*pi/n)
    change = np.array([[1., e], [1., -e]])/sqrt(2)
    check(change @ axis(n, j) @ change.conj().T, Z)
    ensemble = []
    for random_phase in (I, Z):
        for flip, p in ((I, (1+eta)/2), (X, (1-eta)/2)):
            U = flip @ random_phase @ change
            check(U.conj().T @ U, I)
            ensemble.append((p/2, U))
    return ensemble


def sign_plans(questions, means):
    """Store classical output choices jointly, with repeats allowed."""
    options = []
    for j in questions:
        if j == RESET or means[j] == 1:
            options.append((0,))
        elif means[j] == -1:
            options.append((1,))
        else:
            options.append((0, 1))
    count = 1
    for labels in options:
        count *= len(labels)
    for labels in product(*options):
        yield 1/count, labels


@lru_cache(maxsize=None)
def target(n, j):
    """Independent target from the two effects, or the reset channel."""
    if j == RESET:
        return trace(INPUT)[:, None, None]*WRITE[0]
    eta = thresholds(n)[2]
    plus = (I+eta*axis(n, j))/2
    return (trace(plus @ INPUT)[:, None, None]*WRITE[0]
            +trace((I-plus) @ INPUT)[:, None, None]*WRITE[1])


@lru_cache(maxsize=None)
def run_active(n, questions):
    """A whole active schedule. Its only persistent side information is classical."""
    first = questions[0]
    tail = questions[1:]
    assert len(questions) <= n
    missing = next(j for j in range(n) if j not in tail)
    outcomes = parent(n, missing, thresholds(n)[2])
    result = np.zeros((len(questions), 4, 2, 2), complex)
    reset = first == RESET
    ensemble = [(1., I)] if reset else rotations(n, first)
    for prior, U in ensemble:
        visible = INPUT
        if not reset:
            visible = U @ visible @ U.conj().T
            result[0] += prior*visible
            if not tail:
                continue
            # Only now, at the next time, reverse the sampled operation.
            visible = U.conj().T @ visible @ U
            check(visible, INPUT)
        # First time for a reset, second time for a binary channel.
        # Measure and write the requested bit. The unnormalized output for
        # outcome G and bit b is tr(G rho)|b><b|, a qubit instrument.
        for G, means in outcomes:
            mass = trace(G @ visible)
            if reset:
                result[0] += prior*mass[:, None, None]*WRITE[0]
            for chance, labels in sign_plans(tail, means):
                state_weight = (prior*chance)*mass
                for j, bit in enumerate(labels, 1):
                    state = state_weight[:, None, None]*WRITE[bit]
                    result[j] += state
                    state_weight = trace(state)
    check(result, np.array([target(n, j) for j in questions]))
    return result


def test_schedule(n, times, clock):
    """Expand activation time and question choices before applying any inputs."""
    count = len(times)
    assert count <= n and np.all(np.diff(times) > 0)
    survival = np.cos(times/2)**2
    labels = tuple(range(RESET, n))
    if clock:
        # Finite clock in Clock.md, first column the reset.
        c, _, eta = thresholds(n)
        d = (eta-c)/2
        k = np.arange(n+1)
        displacement = (times-(pi-d))*(n/d)
        phase = (k[None, :]-displacement[:, None])/(n+1)
        mixture = abs(np.exp(2j*pi*phase[:, :, None]*k).mean(axis=2))**2
    else:
        # Another convex family keeping all schedules appreciably weighted.
        k = np.arange(1, n+2)
        mixture = 2+np.cos(k[None, :]*times[:, None])
        mixture /= mixture.sum(axis=1, keepdims=True)
    check(mixture.sum(axis=1), np.ones(count))
    # Never-activate is a separate final possibility.
    activation = -np.diff(np.r_[1., survival, 0.])
    assert activation.min() >= 0.
    check(activation.sum(), 1.)
    total = np.zeros((count, 4, 2, 2), complex)
    total_weight = 0.
    branches = 0
    for start, prob in enumerate(activation):
        for sequence in product(labels, repeat=count-start):
            weight = prob
            for j, q in enumerate(sequence, start):
                weight *= mixture[j, q+1]
            total_weight += weight
            total[:start] += weight*INPUT
            if sequence:
                total[start:] += weight*run_active(n, sequence)
            branches += 1
    check(total_weight, 1.)
    for step, a in enumerate(survival):
        F = sum(mixture[step, j+1]*target(n, j) for j in labels)
        check(total[step], a*INPUT+(1-a)*F)
        check(trace(total[step]), trace(INPUT))
    return branches


def main():
    deletions = 0
    for n in range(2, 21):
        c, d, eta = thresholds(n)
        assert c < eta < d and d <= 1+TOL
        assert 4*n*eta*sin(pi/(2*n)) > 4
        for omitted in range(n):
            # Check the boundary as well as the strictly interior setting.
            parent(n, omitted, d)
            parent(n, omitted, eta)
            deletions += 1
    print(f"n=2..20: {deletions} single-axis deletions at both strengths passed.")
    for n in (2, 3, 4):
        times = np.array([.173, .791, 1.684, 2.927][:n])
        runs = branches = 0
        for length in range(1, n+1):
            for clock in (False, True):
                branches += test_schedule(n, times[:length], clock)
                runs += 1
        # Make explicit that repeated measurements were included.
        if n >= 3:
            run_active(n, (RESET, 0, 0))
            run_active(n, (1, 0, 0))
        print(f"n={n}: {runs} irregular time tuples, {branches} activation and component schedules passed.")
    print("All four matrix units passed, including both coherences. Synthetic checks only.")


if __name__ == "__main__":
    main()
