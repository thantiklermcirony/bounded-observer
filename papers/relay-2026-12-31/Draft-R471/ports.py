"""R471. Two coherent return tests on the full 32-state selector.

Run with Python 3.11 and NumPy 2.3.3. All phases are integer quarter turns.
Each output array contains all command and selector labels for the eight
input columns. Uniform averaging of their squared lengths implements I/8.
"""

from functools import lru_cache
from itertools import product

import numpy as np


N, D = 3, 8
IDENTITY = np.eye(D, dtype=complex)
AXES = np.eye(N, dtype=int)
ZERO = np.zeros(N, dtype=int)
COS = np.array([1, 0, -1, 0])
SIN = np.array([0, 1, 0, -1])


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=2e-13)


def prepare(weights):
    """Real Householder mixer sending command zero to sqrt(weights)."""
    root = np.sqrt(weights)
    check(root @ root, 1)
    eye = np.eye(len(root))
    delta = eye[0] - root
    mixer = eye - 2 * np.outer(delta, delta) / (delta @ delta)
    check(mixer[:, 0], root)
    check(mixer.T @ mixer, eye)
    return mixer


def selector(gates, weights):
    """Return complete unitaries and independently computed input effects."""
    mixing = np.kron(prepare(weights), IDENTITY)

    @lru_cache(maxsize=64)
    def command(k):
        layer = np.zeros_like(mixing)
        layer[:D, :D] = -IDENTITY
        target = -weights[0] * IDENTITY
        for j, (phase, gate) in enumerate(zip(k, gates), 1):
            turn = COS[phase] * IDENTITY + 1j * SIN[phase] * gate
            rail = slice(j * D, (j + 1) * D)
            layer[rail, rail] = turn
            target += weights[j] * turn
        unitary = mixing.T @ layer @ mixing
        check(unitary.conj().T @ unitary, np.eye(len(unitary)))
        check(unitary[:D, :D], target)
        return unitary, target.conj().T @ target

    return lambda k: command(tuple(k % 4))


def recombine(weights, columns):
    """Apply command preparation, controlled signed branches and unpreparation."""
    mixer = prepare(weights)
    joint = mixer[:, 0, None, None] * np.stack(columns)
    result = np.einsum("ab,bsi->asi", mixer.T, joint)
    flat = result.reshape(-1, D)
    check(flat.conj().T @ flat, IDENTITY)
    return result


def mixed_probability(columns):
    return float(np.vdot(columns, columns).real / D)


def contrast(command, v):
    # Each center splits evenly between the positive and negative arms.
    # The first arm chooses a fair sign. The other stays or reverses 3:1.
    centers = [(ZERO, v, 2)] + [(2 * axis, axis, 1) for axis in AXES]
    weights, columns = [], []
    expected = np.zeros_like(IDENTITY)
    for center, direction, mass in centers:
        for step, prob, sign in ((1, 1/4, 1), (-1, 1/4, 1),
                                 (0, 3/8, -1), (2, 1/8, -1)):
            weight = mass * prob / (N + 2)
            unitary, effect = command(center + step * direction)
            # Launch selector zero, reflect about return, then invert.
            reflected = unitary[:, :D].copy()
            reflected[D:] *= -1
            columns.append(sign * (unitary.conj().T @ reflected))
            weights.append(weight)
            expected += 2 * sign * weight * effect
    joint = recombine(weights, columns)
    click = joint[0, :D]
    check(click, expected)
    check(click, click.conj().T)
    check(mixed_probability(click), np.trace(expected @ expected).real / D)
    return click


def nonzero_command(command):
    weights = np.array([N - 1] + [1] * N) / (2 * N - 1)
    columns = [command(ZERO)[0][:, :D]]
    columns.extend(-command(2 * axis)[0][:, :D] for axis in AXES)
    joint = recombine(weights, columns)
    check(joint[0, :D], IDENTITY / (2 * N - 1))
    # Exclude failed selector returns even when the command is nonzero.
    return mixed_probability(joint[1:, :D])


def run(name, gates, weights, expected_click, expected_nonzero):
    command = selector(gates, weights)
    average = mass = 0.0
    for entries in product((-1, 0, 1), repeat=N):
        v = np.array(entries)
        probability = float(np.prod(np.where(v == 0, 1/2, 1/4)))
        click = contrast(command, v)
        average += probability * mixed_probability(click)
        mass += probability
    check(mass, 1)
    other = nonzero_command(command)
    check(average, expected_click)
    check(other, expected_nonzero)
    print(f"{name:18s}  E tau(K^2) = {average:.12f}  nonzero and return = {other:.12f}")


if __name__ == "__main__":
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    anti = [np.kron(gate, np.eye(4)) for gate in (x, y, z)]
    commuting = [np.kron(np.kron(np.eye(2**j), z), np.eye(2**(2-j)))
                 for j in range(N)]
    standard = np.array([2, 1, 1, 1]) / 5
    run("anticommuting", anti, standard, 0, 0)
    run("commuting", commuting, standard, 12/15625, 0)
    # Preserve the parked weight and baseline, redistribute the three axes.
    # The signed half-turn returns are 0.4, 0.2, 0.0 instead of all 0.2.
    run("unequal axes", anti, np.array([4, 3, 2, 1]) / 10, 1/25000, 2/125)
