"""Compare qubit-factor projections in two four-level laboratories.

Python 3.11 and NumPy. Run python -B compare_days.py. No external data.
All statistics are ideal probabilities or means, without finite-shot noise.
"""
from itertools import product
import numpy as np


I2 = np.eye(2, dtype=complex)
I = np.eye(4, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.]).astype(complex)
PAULI = (I2, X, Y, Z)
SWAP = I.reshape(2, 2, 2, 2).swapaxes(0, 1).reshape(4, 4)
# Real Hilbert-Schmidt orthonormal basis of Hermitian matrices.
BASIS = np.array([np.kron(a, b)/2 for a, b in product(PAULI, repeat=2)])


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=4e-12, atol=4e-12)


def dagger(a):
    return np.swapaxes(a.conj(), -1, -2)


def coordinates(a):
    c = np.einsum("kij,...ji->...k", BASIS, a)
    close(c.imag, 0)
    return c.real


def design():
    phases = (1, 1j, -1, -1j)
    flat = np.array([(1,)+t for t in product(phases, repeat=3)])/2
    vectors = np.concatenate((I, flat))
    weights = np.array([1/20]*4+[1/80]*64)
    states = vectors[:, :, None]*vectors[:, None, :].conj()
    close(weights.sum(), 1)
    close(states@states, states)
    close(np.einsum("k,kij->ij", weights, states), I/4)
    # Independently verify the weighted second moment as a 16 by 16 matrix.
    swap16 = np.eye(16).reshape(4, 4, 4, 4).swapaxes(0, 1).reshape(16, 16)
    moment = sum(w*np.kron(p, p) for w, p in zip(weights, states))
    close(moment, (np.eye(16)+swap16)/20)
    return states, weights


INPUTS, WEIGHTS = design()


class Action:
    def __init__(self, operation):
        self.apply = operation
        self.matrix = coordinates(operation(BASIS)).T
        close(self.matrix[0], np.eye(16)[0])


def transport(u):
    close(dagger(u)@u, I)
    action = Action(lambda a: u@a@dagger(u))
    close(action.matrix.T@action.matrix, np.eye(16))
    return action


def frame(u):
    """Average conjugation by the four Pauli choices on the first factor."""
    gates = [u@np.kron(s, I2)@dagger(u) for s in PAULI]
    action = Action(lambda a: sum(g@a@dagger(g) for g in gates)/4)
    e = action.matrix
    close(e, e.T)
    close(e@e, e)
    close(np.trace(e), 4)
    return action


def replace_by(state):
    close(np.trace(state), 1)
    assert np.linalg.eigvalsh(state)[0] >= -1e-12
    return Action(lambda a: np.trace(a, axis1=-2, axis2=-1)[..., None, None]*state)


def mix(m, n, weight):
    return Action(lambda a: weight*m.apply(a)+(1-weight)*n.apply(a))


def sign_mean(a, b):
    # One sign per comparison of independent arms with the same design label.
    profile = np.einsum("kij,kji->k", a, b)
    close(profile.imag, 0)
    return float(WEIGHTS@profile.real)


def compare(first, second, step, reversible=False):
    left = step.apply(first.apply(INPUTS))
    right = second.apply(step.apply(INPUTS))
    aa, cross, bb = sign_mean(left, left), sign_mean(left, right), sign_mean(right, right)
    mismatch = aa-2*cross+bb
    close(mismatch, sign_mean(left-right, left-right))
    a, b, t = first.matrix, second.matrix, step.matrix
    diff = t@a-b@t
    identity = np.linalg.norm(diff@coordinates(I))**2/20
    frobenius = np.linalg.norm(diff, "fro")**2/20
    close(mismatch, identity+frobenius)
    if reversible:
        close([aa, bb], [0.4, 0.4])
        delta = t@a@t.T-b
        close(0.4-cross, np.linalg.norm(delta, "fro")**2/40)
        close(mismatch, 2*(0.4-cross))
    return np.array([aa, cross, bb, mismatch, identity, frobenius])


def haar(rng):
    q, r = np.linalg.qr(rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4)))
    z = np.diag(r)
    return q*(z/np.abs(z))


def row(name, values):
    print(f"{name:20s}", " ".join(f"{abs(x):.6f}" for x in values))


def main():
    print("68 weighted probes. First and second moments verified.")
    print("case                 left     cross    right    mismatch identity Frobenius")
    e, f = frame(I), frame(SWAP)
    stay, swap = transport(I), transport(SWAP)
    for name, target, step, score in [
        ("unchanged", e, stay, 0.4),
        ("swapped", f, stay, 0.25),
        ("compensating swap", f, swap, 0.4),
    ]:
        result = compare(e, target, step, True)
        close(result[1], score)
        row(name, result)
    depol = replace_by(I/4)
    noisy = mix(stay, depol, 0.4)
    reset = replace_by(np.diag([1., 0., 0., 0.]))
    fixed = replace_by(np.kron(np.diag([1., 0.]), I2/2))
    for name, step, target in [
        ("40 percent identity", noisy, [0.274, 0.25, 0.274, 0.048, 0, 0.048]),
        ("erase to neutral", depol, [0.25, 0.25, 0.25, 0, 0, 0]),
        ("erase to fixed", fixed, [0.5, 0.5, 0.5, 0, 0, 0]),
        ("erase to pure", reset, [1, 0.5, 0.5, 0.5, 0.4, 0.1]),
    ]:
        result = compare(e, f, step)
        close(result, target)
        row(name, result)
    # Reusing a twirl label across arms violates the intended independence.
    common = 0.
    for p in PAULI:
        u = np.kron(p, I2)
        output = u@INPUTS@dagger(u)
        common += sign_mean(output, output)/4
    close(common, 1)
    print(f"unchanged with a shared Pauli draw instead of independent draws   cross={common:.6f}")

    rng = np.random.default_rng(519)
    samples = []
    for _ in range(32):
        u, v, g = haar(rng), haar(rng), haar(rng)
        initial, final, step = frame(u), frame(v), transport(g)
        samples.append(compare(initial, final, step, True)[1])
        close(compare(initial, frame(g@u), step, True)[1], 0.4)
        pure = np.outer(v[:, 0], v[:, 0].conj())
        compare(initial, final, mix(step, replace_by(pure), rng.random()))
    print(f"32 seeded frames, matched transports and noisy checks passed. Random cross range "
          f"{min(samples):.6f} to {max(samples):.6f}")

    def turn(t):
        return np.cos(t)*I+1j*np.sin(t)*SWAP

    print("partial SWAP drift   n    step_gap       sum_step_gaps  endpoint_gap   co_moving_gap")
    for n in (1, 4, 16, 64, 256):
        angle = np.pi/(2*n)
        motion = transport(turn(angle))
        now = e
        gaps, paired = [], []
        for k in range(1, n+1):
            nxt = frame(turn(k*angle))
            gaps.append(0.4-compare(now, nxt, stay, True)[1])
            paired.append(0.4-compare(now, nxt, motion, True)[1])
            now = nxt
        endpoint = 0.4-compare(e, now, stay, True)[1]
        close(gaps, 3*(1-np.cos(angle)**4)/20)
        close(paired, 0)
        close(endpoint, 0.15)
        print(f"                    {n:3d}   {gaps[0]:.10f}   {sum(gaps):.10f}   "
              f"{endpoint:.10f}   {max(map(abs, paired)):.10f}")


if __name__ == "__main__":
    main()
