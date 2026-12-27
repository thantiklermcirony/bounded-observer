"""R300. Late-bit tests using independent triples and local Pauli axes.

Numerical checks of the general joint-unitary witness and the analytic
sampling bounds in Trial.md. The examples need not use repeated gates.
Requires NumPy. No experimental samples are loaded or generated.
"""

from itertools import product
from math import exp, log, sqrt

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
PAULIS = np.array([np.kron(np.kron(a, b), c)
                   for a, b, c in product((I, X, Y, Z), repeat=3)])[1:]
WORDS = np.array(list(product((0, 1), repeat=3)))
SIGNS = 1 - 2*WORDS


def close(x, y):
    np.testing.assert_allclose(x, y, atol=1.e-11, rtol=0.)


def trace_norm(A):
    return np.abs(np.linalg.eigvalsh(A)).sum()


def best_bits(blocks):
    """Independent binary measurements optimized separately by question."""
    base = np.trace(blocks.mean(axis=0)).real/2
    return base + sum(trace_norm(np.tensordot(v, blocks, axes=1))
                      for v in SIGNS.T)/48


def check(U, initial):
    close(U.conj().T @ U, np.eye(32))
    close(np.trace(initial), 1.)
    T = U.reshape(8, 4, 8, 4)
    probe = T.sum(axis=2)/sqrt(8)
    sigma = np.einsum("yea,ab,zeb->yz", probe, initial, probe.conj())
    mu = np.einsum("kij,ji->k", PAULIS, sigma)
    close(mu.imag, 0.)
    R = np.linalg.norm(mu)
    purity = np.trace(sigma @ sigma).real
    close(R**2, 8*purity-1)
    p = np.linalg.eigvalsh(initial)[-1]
    assert p <= np.linalg.eigvalsh(sigma)[-4:].sum() + 1.e-11
    assert p <= (1+R)/2 + 1.e-11

    # Keep all outputs, or separately audit that every output word is right.
    omega = np.einsum("yewa,ab,yfwb->wef", T, initial, T.conj())
    same = T[np.arange(8), :, np.arange(8), :]
    tau = same @ initial @ same.conj().transpose(0, 2, 1)
    close(np.trace(omega, axis1=1, axis2=2), 1.)
    assert np.linalg.eigvalsh(omega-tau).min() > -1.e-11
    assert np.linalg.eigvalsh(tau).max() <= p + 1.e-11
    b = 1 - np.trace(tau.mean(axis=0)).real

    # Read one fixed private basis. Give each label its best whole-word
    # guess or, separately, its three best bit guesses.
    weights = tau.diagonal(axis1=1, axis2=2).real
    whole = weights.max(axis=0).sum()/8
    joint = (1-b)/2 + abs(SIGNS.T @ weights).sum()/48
    assert whole <= p/2 + 1.e-11
    assert joint <= 2*(1-b)/3 + whole/3 + 1.e-11
    assert joint <= .75+R/12 + 1.e-11

    # Check also the noncommuting score with disturbance in the given basis.
    eta = sum(trace_norm(a-np.diag(np.diag(a))) for a in omega)/16
    score = best_bits(tau)-b/3
    assert score <= .75+R/12 + eta + 1.e-11
    assert best_bits(omega) <= .75+R/12 + eta + b/3 + 1.e-11
    return np.array([R, b, whole, joint, score, best_bits(omega), eta])


def ordinary_record():
    """A commuting example tight at R=0. The four labels mean (a,a,c).
    A given word has exactly two labels at distance zero or one. Use their
    two private positions, and opposite relative signs for a duplicate pair.
    Pairs sharing just one position use opposite incoming seed columns there.
    """
    U = np.zeros((32, 32))
    for w, (a, b, c) in enumerate(WORDS):
        labels = [2*a, 2*a+1] if a == b else [c, 2+c]
        block = np.zeros((4, 4))
        for y in labels:
            seed = (y//2) ^ (y % 2) ^ (a ^ b)
            block[y, seed] = (-1)**(seed*(c if a == b else a))
        for seed, y in enumerate(sorted(set(range(4))-set(labels)), 2):
            block[y, seed] = 1
        U[4*w:4*w+4, 4*w:4*w+4] = block
    result = check(U, np.diag([.5, .5, 0., 0.]))
    close(result, [0., 0., .25, .75, .75, .75, 0.])
    print("Joint commuting example    R=0, perfect return, score=0.750000")


def steal_two():
    """Swap the first two bits with the two private bits and couple the
    old first bit to the third by a controlled sign. The equal-superposition
    probe alone sees I/8. The decoder reads the first two bits perfectly.
    """
    U = np.zeros((32, 32))
    for w, (a, _, c) in enumerate(WORDS):
        for seed in range(4):
            out = 2*seed+c
            U[4*out+w//2, 4*w+seed] = (-1)**(a*c)
    result = check(U, np.eye(4)/4)
    close(result, [0., .75, .125, 5/24, -1/24, 5/6, 0.])
    print(f"Wrong-return control       R=0, raw={result[5]:.6f}, "
          f"wrong return={result[1]:.6f}, score={result[4]:.6f}")


def general_devices():
    rng = np.random.default_rng(300)
    for i in range(32):
        def unitary(n):
            a, b = rng.normal(size=(2, n, n))
            return np.linalg.qr(a+1j*b)[0]

        U = unitary(32)
        if i % 2:
            U = np.zeros_like(U)
            for k in range(0, 32, 4):
                U[k:k+4, k:k+4] = unitary(4)
        V = unitary(4)
        eig = rng.dirichlet([1., 1., 1., 1.])
        check(U, (V*eig) @ V.conj().T)
    print("32 fixed-seed joint unitaries checked, 16 preserving basis words")


def finite_test():
    n, m, dim = 2600, 250000, len(PAULIS)
    assert dim == 63
    close(np.einsum("kij,lji->kl", PAULIS, PAULIS), 8*np.eye(dim))
    target = (1+1/sqrt(3))/2
    gap = target-.75
    minimum_R = 12*gap
    close(minimum_R, 2*sqrt(3)-3)
    print(f"Ideal target               score={target:.9f}, excess={gap:.9f}")
    print(f"Rival at that accuracy     R>={minimum_R:.9f}, "
          f"purity>={(1+minimum_R**2)/8:.9f}")
    Rcut, norm_max, score_min = .30, .22, .780
    Smax = .75+Rcut/12
    reject_norm = exp(-n*(Rcut-norm_max)**2/2)
    reject_score = exp(-2*m*((score_min-Smax)/(4/3))**2)
    reject = max(reject_norm, reject_score)
    q = n*norm_max**2
    assert q > dim
    miss_norm = exp((dim-q+dim*log(q/dim))/2)
    miss_score = exp(-2*m*(target-score_min)**2)
    miss = miss_norm + miss_score
    assert reject < .000884 and miss < .000067
    assert n*dim+m == 413800
    print(f"Independent triples        probe={n*dim}, basis={m}, total={n*dim+m}")
    print(f"Rival false rejection      norm={reject_norm:.10f}, "
          f"score={reject_score:.10f}, maximum={reject:.10f}")
    print(f"Ideal target missed        norm={miss_norm:.10f}, "
          f"score={miss_score:.4e}, sum={miss:.10f}")
    higher = score_min+.004
    close(higher-(Smax+.004), score_min-Smax)
    stronger = miss_norm + exp(-2*m*(target-higher)**2)
    assert stronger < .000085
    print(f"Disturbance above 0.004    cutoff={higher:.3f}, miss bound={stronger:.10f}")


if __name__ == "__main__":
    ordinary_record()
    steal_two()
    general_devices()
    finite_test()
