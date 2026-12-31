"""R526. Independent, synthetic two-qubit checks. No experiments or input files.

Use the conserved K from Finite.md for shooting, without quadrature. Search
independently in the original laboratory axes with both endpoints free apart
from the compulsory sign. Direct searches give lower bounds, never proofs.
"""
from math import atan2, cos, hypot, pi, sin, sqrt

import numpy as np
from scipy.optimize import brentq

P = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]],
              [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], dtype=complex)
OPS = np.array([[np.kron(a, b) for b in P] for a in P])
BELL = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                 [0, 1, 1, 0], [0, 1, -1, 0]]) / sqrt(2)
SEED = 52631
LENGTHS = (4, 6, 8, 12, 16)
SPIN_STARTS = 16
POVM_STARTS = 20


def examples(rng):
    def bell(weights):
        return BELL.T @ np.diag(weights) @ BELL

    yield "mixed", np.eye(4)/4
    yield "product", np.diag([1., 0, 0, 0])
    yield "biased product", np.kron((P[0]+.6*P[2])/2, (P[0]-.8*P[1])/2)
    yield "Bell", bell([1, 0, 0, 0])
    yield "noisy Bell", bell([.7, .1, .1, .1])
    yield "pure unequal", np.outer([2, 0, 0, 1], [2, 0, 0, 1])/5
    yield "dephased", bell([.9, .1, 0, 0])
    yield "rank two T", bell([.5, .3, .2, 0])
    yield "repeated top", bell([.45, .25, .25, .05])
    yield "distinct", bell([.8525, .1175, .0225, .0075])
    # Fresh complex factors, including genuinely nonzero one-site means.
    for rank in (1, 2, 3, 4):
        for j in range(5):
            f = rng.normal(size=(4, rank)) + 1j*rng.normal(size=(4, rank))
            rho = f @ f.conj().T
            yield f"factor {rank}.{j+1}", rho/np.trace(rho)


def response_table(rho):
    assert abs(np.trace(rho)-1) < 1e-12
    assert np.max(abs(rho-rho.conj().T)) < 1e-12
    assert np.linalg.eigvalsh(rho)[0] > -1e-12
    r = np.einsum('abij,ji->ab', OPS, rho)
    assert np.max(abs(r.imag)) < 1e-12
    return r.real


def advance(a, t, v):
    # The increasing solution K(a,b)=v*cos(t), with the phase unwrapped.
    s, c = sin(a), cos(a)
    shift = atan2((1-v)*s*c, v*c*c+s*s)
    half = atan2(hypot(sqrt((1-v)*(1+v))*s, v*sin(t)), v*cos(t))
    return a + shift + half


def shoot(length, v, start=0.):
    if v == 0.:
        assert start == 0.
        return np.array([0.]*length + [pi])
    if v == 1.:
        return np.linspace(start, start+pi, length+1)

    def middle(t):
        a = t
        for _ in range(length//2-1):
            a = advance(a, t, v)
            if a > pi/2:
                break
        return a-pi/2

    t = brentq(middle, 0., pi/2, xtol=1e-80, rtol=2e-15)
    if start == 0.:
        a = [0.]
        for _ in range(length//2-1):
            a.append(advance(a[-1], t, v))
        return np.array(a + [pi/2] + [pi-x for x in a[::-1]])
    a = [start]
    for _ in range(length):
        a.append(advance(a[-1], t, v))
    assert abs(a[-1]-start-pi) < 5e-9
    return np.array(a)


def forecast(length, v):
    angles = shoot(length, v)
    x, z = np.sin(angles), np.cos(angles)
    k = x[:-1]*x[1:] + v*z[:-1]*z[1:]
    assert np.ptp(k) < 2e-12
    return z[:-1]@z[1:] + v*(x[:-1]@x[1:])


def unit(h):
    norm = np.sqrt(np.sum(h*h, axis=-1, keepdims=True))
    return h / np.where(norm > 0., norm, 1.)


def spin(h):
    # A zero field permits any unit direction, including the first axis.
    u = unit(h)
    u[..., 0] += np.all(h == 0, axis=-1)
    return u


def binary(h):
    # b I + n.sigma is admissible exactly for |b| + norm(n) <= 1.
    # The support point is either a constant or a rank-one spin measurement.
    b, n = h[..., :1], h[..., 1:]
    use_constant = b*b >= np.sum(n*n, axis=-1, keepdims=True)
    return np.concatenate((np.where(use_constant, np.sign(b), 0.),
                           np.where(use_constant, 0., unit(n))), axis=-1)


def field(left, table):
    # Neighbours of each right vertex. Only the closing edge is negative.
    adj = left + np.roll(left, -1, axis=-2)
    adj[..., -1, :] = left[..., -1, :] - left[..., 0, :]
    return adj @ table


def search(table, length, rng, full):
    # Exact block updates in laboratory axes. No spectral directions,
    # target score, or angle guesses are provided to either search.
    m = length//2
    starts = POVM_STARTS if full else SPIN_STARTS
    best_response = binary if full else spin
    a = spin(rng.normal(size=(starts, m, 3)))
    if full:
        a = np.concatenate((np.zeros((starts, m, 1)), a), axis=-1)
        # Include arbitrary noisy observables with bias as admissible starts.
        noise = rng.normal(size=(starts//2, m, 4))
        budget = np.abs(noise[..., :1]) + np.linalg.norm(noise[..., 1:], axis=-1, keepdims=True)
        a[:starts//2] = rng.random((starts//2, m, 1))*noise/budget
        a[-1] = [1., 0., 0., 0.]  # one constant strategy as a feasible start
    previous = -np.inf
    for iteration in range(1400):
        hb = field(a, table)
        b = best_response(hb)
        score = np.max(np.sum(hb*b, axis=(1, 2)))
        assert score >= previous-1e-11
        if iteration >= 24 and score-previous < 2e-14:
            break
        previous = score
        adj = b + np.roll(b, 1, axis=1)
        adj[:, 0] = b[:, 0] - b[:, -1]
        a = best_response(adj @ table.T)
    return score


def witness(r):
    l = 8
    table = r[1:, 1:]
    u, sv, vt = np.linalg.svd(table)
    v = sv[1]/sv[0]
    scores = []
    print("Eight-edge dephased Bell control")
    for title, angles in [("equal", np.linspace(0, pi, l+1)),
                          ("pole", shoot(l, v)),
                          ("tilted", shoot(l, v, pi/7))]:
        vec = np.column_stack((np.cos(angles[:-1]), np.sin(angles[:-1])))
        a = vec[::2] @ u[:, :2].T
        b = vec[1::2] @ vt[:2]
        scores.append(np.sum(field(a, table)*b))
        print(title, "angles (deg)", " ".join(f"{x:.5f}" for x in np.degrees(angles)))
        print(title, "spin sum", f"{scores[-1]:.8f}")
    ceiling = sv[0]*l*cos(pi/l)
    assert scores[0] < scores[1] < ceiling
    assert abs(scores[1]-scores[2]) < 1e-10
    print("s1 L cos(pi/L)", f"{ceiling:.8f}", "gap", f"{ceiling-scores[1]:.8f}")


def main():
    rng, starts = np.random.default_rng(SEED), np.random.default_rng(SEED+1)
    count = violations = 0
    worst_spin = worst_povm = 0.
    print("Synthetic two-qubit tests. No experiment. State seed", SEED, "search seed", SEED+1)
    print("Even lengths", *LENGTHS)
    print("State            s1       s2       s3     spin at L=8    full at L=8")
    for name, rho in examples(rng):
        r = response_table(rho)
        table = r[1:, 1:]
        s = np.linalg.svd(table, compute_uv=False)
        assert 1+1e-12 >= s[0] >= s[1] >= s[2] >= 0
        ratio = s[1]/s[0] if s[0] else 0.
        for length in LENGTHS:
            predicted = s[0]*forecast(length, ratio)
            full = max(length-2, predicted)
            if length == 4:
                assert abs(predicted-2*hypot(s[0], s[1])) < 1e-11
            if length == 8:
                print(f"{name:15s} {s[0]:.6f} {s[1]:.6f} {s[2]:.6f} {predicted:13.8f} {full:14.8f}")
            spin_opt = search(table, length, starts, False)
            povm_opt = search(r, length, starts, True)
            worst_spin = max(worst_spin, abs(predicted-spin_opt))
            worst_povm = max(worst_povm, abs(full-povm_opt))
            assert abs(predicted-spin_opt) < 1e-9, (name, length, spin_opt, predicted)
            assert abs(full-povm_opt) < 1e-9, (name, length, povm_opt, full)
            count += 1
            violations += int(predicted > length-2+1e-9)
        if name == "dephased":
            control = r
    print(count, "state-length tests,", violations, "above the constant bound by more than 1e-9")
    print(count*SPIN_STARTS, "spin starts and", count*POVM_STARTS, "binary POVM starts")
    print("Largest absolute discrepancies, spin and full (rounded up to powers of ten)")
    print("spin <=", f"{10.**np.ceil(np.log10(max(worst_spin, 1e-16))):.0e}",
          "full <=", f"{10.**np.ceil(np.log10(max(worst_povm, 1e-16))):.0e}")
    witness(control)


if __name__ == "__main__":
    main()
