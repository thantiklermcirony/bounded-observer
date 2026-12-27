"""Free walk between two spatial windows, with no intermediate measurements."""

import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.fft import fft, next_fast_len
from scipy.special import airy, roots_legendre


C = np.array([[0.5, np.sqrt(0.75)], [np.sqrt(0.75), -0.5]])
BRIGHT = (np.eye(2) + C) / 2
AI0 = airy(0.0)[0]


def scale(t):
    return (3 * t / 16) ** (1 / 3)


def kernels(t, delta):
    """Fourier coefficients of U**t at the requested displacements.

    Cayley-Hamilton gives U**t = A_t U + A_(t-1) I. The sampled Fourier
    grid exceeds twice the maximal Laurent degree, so no aliases enter.
    """
    n = next_fast_len(2 * t + 3)
    omega = np.arcsin(0.5 * np.sin((2 * np.pi / n) * np.arange(n)))
    divisor = 2 * np.cos(omega)

    def coefficients(j):
        phase = np.exp(1j * j * omega)
        values = (phase - (-1)**j * phase.conj()) / divisor
        return fft(values, overwrite_x=True) / n

    main = coefficients(t)
    diagonal = coefficients(t - 1)[delta % n]
    arrays = np.stack([main[(delta - 1) % n], main[(delta + 1) % n]], axis=-1)
    result = arrays[..., None] * C + diagonal[..., None, None] * np.eye(2)
    result[np.abs(delta) > t] = 0
    assert np.max(np.abs(result.imag)) < 2e-10
    assert np.max(np.abs(result[(t - delta) % 2 != 0]), initial=0.0) < 2e-10
    return result.real


def direct(t):
    """Two input columns moved by the real-space rule."""
    packet = np.eye(2)[None, :, :]
    for _ in range(t):
        mixed = C @ packet
        packet = np.zeros((len(mixed) + 2, 2, 2))
        packet[2:, 0] = mixed[:, 0]
        packet[:-2, 1] = mixed[:, 1]
    return packet


def norm2(matrix):
    return np.linalg.svd(matrix, compute_uv=False)[0] ** 2


def window_probability(blocks, width):
    """Table indexed by D-Wmax+1 through D+Wmax-1, with D in the middle."""
    j = np.arange(width)
    transfer = blocks[len(blocks) // 2 + j[:, None] - j[None, :]]
    transfer = transfer.transpose(0, 2, 1, 3).reshape(2 * width, 2 * width)
    return norm2(transfer)


def continuum(length, order):
    x, weight = roots_legendre(order)
    x = length * (x + 1) / 2
    root = np.sqrt(weight * length / 2)
    kernel = airy(x[:, None] - x[None, :])[0]
    return norm2(root[:, None] * kernel * root[None, :])


def parity_product(t, shift, width):
    counts = [(width + 1) // 2, width // 2]
    e = (t - shift) % 2
    return max(counts[j] * counts[j ^ e] for j in (0, 1))


def narrow(t, shift, width):
    return 4 * (AI0 / scale(t)) ** 2 * parity_product(t, shift, width)


def bound(t, shift, width):
    """Sample admissible split points in the proved finite-time bound."""
    r = np.linspace(0, np.pi, 2049)[1:-1]
    cos = np.cos(r)
    gap = shift - width + 1 - t * cos / np.sqrt(3 + cos**2)
    use = gap > 0
    if not np.any(use):
        return 1.0
    kernel = (2 / np.pi) * (r[use] + (2 + np.pi / 2) / gap[use])
    return min(1.0, parity_product(t, shift, width) * kernel.min() ** 2)


def main():
    for t in (1, 2, 3, 4, 11, 18, 37, 64):
        real = direct(t)
        computed = kernels(t, np.arange(-t, t + 1))
        np.testing.assert_allclose(computed, real, atol=4e-14, rtol=0)
        transfer = real.reshape(-1, 2)
        np.testing.assert_allclose(transfer.T @ transfer, np.eye(2), atol=4e-14)
        for width in range(1, 6):
            shift = t // 2
            blocks = kernels(t, shift + np.arange(1 - width, width))
            p = window_probability(blocks, width)
            assert p <= bound(t, shift, width) + 1e-12
            if not parity_product(t, shift, width):
                assert p < 1e-24
    print("PASS  Fourier amplitudes against direct shift and coin at eight times")
    print("PASS  unitarity on both columns and 40 finite window bounds")
    lengths = (1, 2, 3, 4)
    target = np.array([continuum(a, 80) for a in lengths])
    coarse = np.array([continuum(a, 40) for a in lengths])
    np.testing.assert_allclose(target, coarse, atol=2e-12, rtol=0)
    assert np.all(np.diff(target) > 0) and 0 < target[0] < target[-1] < 1
    print("Squared largest singular value, free endpoint windows")
    print("       T    h      W=h         W=2h        W=3h        W=4h")
    for h in (3, 6, 12, 24, 48):
        t = 16 * h**3 // 3
        shift = t // 2
        offsets = np.arange(1 - 4*h, 4*h)
        table = kernels(t, shift + offsets)
        probabilities = []
        for a in lengths:
            p = window_probability(table, a*h)
            assert p <= bound(t, shift, a*h) + 1e-10
            probabilities.append(p)
        print(f"{t:8d}  {h:3d}  " + "  ".join(f"{x:.8f}" for x in probabilities))
    print("Airy limit      " + "  ".join(f"{x:.8f}" for x in target))
    np.testing.assert_allclose(probabilities, target, atol=1.5e-3, rtol=0)
    mask = (offsets % 2 == 0) & (np.abs(offsets) <= 2*h)
    approx = airy(offsets[mask] / h)[0][:, None, None] * BRIGHT
    assert np.max(np.abs(table[mask] * (h / 2) - approx)) < 0.015
    print("PASS  Airy quadrature at 40 and 80 nodes and critical window comparison")
    print("Fixed W=3, both parity alignments")
    print("       T    best probability    leading term    finite bound")
    for t in (9216, 9218, 73728, 73730):
        shift = t // 2
        blocks = kernels(t, shift + np.arange(-2, 3))
        p = window_probability(blocks, 3)
        predicted = narrow(t, shift, 3)
        upper = bound(t, shift, 3)
        print(f"{t:8d}       {p:.9f}     {predicted:.9f}     {upper:.9f}")
        assert p <= upper and abs(p / predicted - 1) < 0.025
    print("PASS  narrow probabilities and finite bounds")


if __name__ == "__main__":
    main()
