"""R512 synthetic checks. Run python -B shared.py with assertions enabled.

The two-rebit calculation starts from nine product densities. The quadrature,
matrix projections and sign-pair expectations use no external data or files.
"""

from math import ceil, cos, log, pi, sin, sqrt

import numpy as np


def check(actual, expected, atol=2e-10):
    np.testing.assert_allclose(actual, expected, rtol=0.0, atol=atol)


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
R = np.array([[0., -1.], [1., 0.]])
A = np.kron(R, Z)
E = np.kron(R, R) / 2
V = np.kron(I, X) / 2
local = [(I + Z) / 2, (I - Z) / 2, (I + X) / 2]
B = np.array([np.kron(x, y) for x in local for y in local])
rows = B.reshape(9, 16)
H = rows @ rows.T
K = np.linalg.inv(H)
nodes, masses = np.polynomial.legendre.leggauss(80)
nodes = (nodes + 1) / 2
masses = masses / 2


def evolve(theta, states, generator=A):
    # The rotation of the underlying 4-vector has half the record angle.
    angles = np.atleast_1d(theta)[:, None, None] / 2
    O = np.cos(angles) * np.eye(4) + np.sin(angles) * generator
    return O[:, None] @ states @ O.transpose(0, 2, 1)[:, None]


def gram_loss(C, inverse=K):
    return 9 - np.trace(inverse @ C.swapaxes(-1, -2) @ inverse @ C,
                        axis1=-2, axis2=-1)


def rebit(theta, generator=A):
    evolved = evolve(theta, B, generator).reshape(-1, 9, 16)
    C = rows @ evolved.swapaxes(1, 2)
    assert np.min(C) >= -1e-12 and np.max(C) <= 1 + 1e-12
    # Compute the lost norm twice, first from physical probe readings and
    # then by directly projecting an orthonormal frame on the hidden axis.
    L = gram_loss(C)
    frame = np.linalg.qr(rows.T)[0].T.reshape(9, 4, 4)
    hidden = evolve(theta, frame, generator).reshape(-1, 9, 16) @ E.ravel()
    check(L, np.sum(hidden ** 2, axis=1))
    check(gram_loss(evolved @ evolved.swapaxes(1, 2)), 0.)
    if generator is A:
        check(L, np.sin(theta) ** 2)
    return L


def alias_checks():
    assert np.linalg.matrix_rank(H) == 9
    check(rows @ E.ravel(), 0.)
    check(A @ E, V)
    check(E @ A, -V)
    check(A @ A, -np.eye(4))
    check(np.sum(E**2), 1.)
    check(rebit(6 * pi * nodes, np.kron(R, I)), 0.)
    print("Nine product states and one hidden real direction")
    print("Local rotation and co-moving probes both give zero residual.")
    print("Fixed delays with speed 2*pi*n")
    print("    n        L(1)        L(sqrt(2))       L(1/(4n))")
    last = 1.
    for n in (12, 408, 13860):
        a, b, c = rebit(2 * pi * n * np.array([1., sqrt(2), 1 / (4 * n)]))
        check([a, c], [0., 1.])
        assert 0 < b < last
        last = b
        print(f"{n:5d}     {abs(a):.7f}    {b:.4e}         {c:.7f}")
    assert last < 1e-7
    eps = .001
    t = 1 + eps * (2 * nodes - 1)
    D = masses @ rebit(2 * pi * t)
    check(D, (1 - np.sinc(4 * eps)) / 2)
    assert D <= 4 * pi**2 * eps**2 / 3
    check(rebit(pi / 2), 1.)
    print(f"Atomless narrow window at 1 gives D={D:.9f}, L(1/4)=1.")


def sharpness():
    print("\nDecreasing density with median 1 and speed pi/2")
    print("     M      eps         D            L(1)/D")
    peak = rebit(pi / 2)[0]
    ratio = 0.
    for M in (4, 16, 256, 65536):
        eps = 1 / M
        p = .5 / (1 - 1 / M)
        check(p * (1 - 1 / M), .5)
        # The broad interval spans M/2 full periods of the squared leakage.
        assert M % 2 == 0
        wide = masses @ rebit(pi * nodes)
        narrow = masses @ rebit(pi * eps * nodes / 2)
        D = p * wide + (1 - p) * narrow
        check(D, (1 - p * np.sinc(M) - (1 - p) * np.sinc(eps)) / 2)
        assert ratio < peak / D < 4
        ratio = peak / D
        print(f"{M:6d}   {eps:.7f}   {D:.9f}    {ratio:.8f}")
    assert ratio > 3.9999


def synchronization():
    print("\nExponential waits of mean 1, synthetic controls")
    print(" speed    shared     independent   corrected    visible-only false positive")
    for w in (1., 10., 1000.):
        # Integrate the phase density after summing the exponential tail
        # over complete rotations. No rapidly oscillating quadrature.
        phase = 2 * pi * nodes
        weights = masses * (2 * pi / w) * np.exp(-phase / w) / -np.expm1(-2 * pi / w)
        check(weights.sum(), 1.)
        shared = weights @ rebit(phase)
        check(shared, 2 * w**2 / (1 + 4 * w**2))
        # Separate one-plane check with one or both axes visible.
        mean = (weights @ np.cos(phase)) * I + (weights @ np.sin(phase)) * R
        check(mean, np.linalg.inv(I - w * R))
        independent = 1 - mean[0, 0]**2
        corrected = mean[0, 0] - mean[0, 0]**2
        false = 2 - np.sum(mean**2)
        check(corrected, mean[1, 0]**2)
        check(corrected, w**2 / (1 + w**2)**2)
        check(false, 2 * w**2 / (1 + w**2))
        print(f"{w:6.0f}   {shared:.7f}    {independent:.7f}     "
              f"{corrected:.7f}       {false:.7f}")
    # Uniform first phase. Half a cycle of skew negates the second read.
    true = 1 - masses @ np.cos(phase)**2
    skewed = 1 - masses @ (np.cos(phase) * np.cos(phase + pi))
    check([true, skewed], [.5, 1.5])
    print("Half-cycle timing mismatch changes the one-axis score from 0.5 to 1.5.")


def multifrequency():
    # Independent eight-dimensional test of the nonnegative spectral weights.
    rates = np.array([.13, .55, 1.7, 8.5])
    A8 = np.kron(np.diag(rates), R)
    frame = np.linalg.qr(np.array([
        [1, 2, 3, 4, 5, 6, 7, 8], [3, 4, 1, 0, 2, -3, 0, 5],
        [0, 3, 2, -2, 0, -1, 0, 2]], dtype=float).T)[0]
    P = frame @ frame.T
    Q = np.eye(8) - P

    def leakage(t):
        U = np.zeros((8, 8))
        for i, speed in enumerate(rates):
            block = slice(2 * i, 2 * i + 2)
            U[block, block] = cos(speed * t) * I + sin(speed * t) * R
        return np.sum((Q @ U @ frame)**2)

    eig, basis = np.linalg.eigh(1j * A8)
    weights = abs(basis.conj().T @ P @ basis)**2
    gaps = eig[:, None] - eig[None, :]
    check(weights.sum(), 3.)
    probs, lengths = [.3, .5, .2], [.2, 2., 5.]
    D = 0.
    for p, length in zip(probs, lengths):
        direct = masses @ np.array([leakage(u * length) for u in nodes])
        check(direct, np.sum(weights * (1 - np.sinc(gaps * length / pi))))
        D += p * direct
    tests = np.linspace(0, 5, 501)
    for t in tests:
        observed = leakage(t)
        check(observed, np.sum(weights * (1 - np.cos(gaps * t))))
        survival = sum(p * max(0., 1 - t / a) for p, a in zip(probs, lengths))
        assert observed * survival <= 2 * D + 1e-10
    print(f"\nEight dimensions, four frequencies, three visible directions, D={D:.8f}.")
    print("Projection and spectral formulas agree at 501 times and on three interval means.")


def estimator_checks():
    # Test every setting of the importance-sampled sign-pair formula.
    evolved = evolve(.79, B)[0].reshape(9, 16)
    C = rows @ evolved.T
    noise = .001 * (np.ones_like(H) - np.eye(9))
    estimate = H + noise
    eta = np.linalg.norm(noise, 2)
    eps = eta / np.linalg.eigvalsh(estimate).min()
    assert eps < 1
    inverse = np.linalg.inv(estimate)
    W = np.sum(abs(inverse))**2
    coeff = np.einsum("ab,cd->abcd", inverse, inverse)
    probs = abs(coeff) / W
    check(probs.sum(), 1.)
    replies = np.einsum("cb,da->abcd", C, C)
    expected = np.sum(probs * W * np.sign(coeff) * replies)
    check(9 - expected, gram_loss(C, inverse))
    err = abs(gram_loss(C) - gram_loss(C, inverse))
    assert 0 < err < 9 * (2 * eps + eps**2)
    print(f"All {coeff.size} weighted settings checked, Gram perturbation error={err:.8f}.")
    # An optional targeted check assumes the specified real motion and
    # trusted access to both additional product preparations, including minus.
    labels = np.array([-1., 1.])
    products = np.array([np.kron(I / 2, (I + k * X) / 2) for k in labels])
    check(products[1] - products[0], V)
    phases = 2 * pi * nodes
    table = products.reshape(2, 16) @ evolve(phases, products).reshape(-1, 2, 16).swapaxes(1, 2)
    contrast = labels @ table @ labels
    check(contrast, np.cos(phases))
    check(1 - masses @ contrast**2, .5)
    # Two random labels per replica. Conditional signed response has
    # absolute value 4, so the two-replica product is bounded by 16.
    n = ceil(2 * 16**2 * log(20) / .25**2)
    assert np.exp(-n * .25**2 / (2 * 16**2)) <= .05
    print(f"Targeted one-axis test of D=0 versus D=1/2 uses {n} trials for 5% each.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions for this replay.")
    alias_checks()
    sharpness()
    synchronization()
    multifrequency()
    estimator_checks()
    print("All shared-clock checks passed. Synthetic calculations only.")

