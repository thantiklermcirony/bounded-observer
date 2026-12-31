"""Numerical tests of the infinite two-sided optimum. Run with Python -B."""
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.linalg import eig_banded, toeplitz
from scipy.special import roots_legendre, xlogy


def grid(m):
    return np.arange(m) * (2 * np.pi / m)


def band_cost(p, n):
    # X has columns z^j p. X J X* and sqrt(G) J sqrt(G) share nonzero
    # eigenvalues, G = X*X. Form only the lower diagonals of X J X*.
    band = np.zeros((len(p), 2*n + len(p) - 1), dtype=p.dtype)
    signs = np.repeat([-1, 1], n)
    for k in range(len(p)):
        for j in range(len(p) - k):
            band[k, j:j+2*n] += p[j+k] * p[j].conjugate() * signs
    ev = eig_banded(band, lower=True, eigvals_only=True)
    return n * np.vdot(p, p).real - abs(ev).sum()/2


def gram_cost(f, n):
    # Direct dense Gram calculation. The trapezoidal rule for the Fourier
    # coefficients is exact on the test polynomials up to roundoff.
    c = np.fft.fft(f(grid(16384))) / 16384
    g = toeplitz(np.real_if_close(c[:2*n]))
    d, v = np.linalg.eigh(g)
    assert min(d) >= -1e-11
    a = v * np.sqrt(np.maximum(d, 0))
    ev = np.linalg.eigvalsh(a.conj().T @ (np.repeat([-1, 1], n)[:, None] * a))
    return np.trace(g).real/2 - abs(ev).sum()/2


def chord(f, m):
    # Stagger the two uniform angular grids to avoid the diagonal.
    t = grid(m)
    s = t + np.pi/m
    a, b = f(t)[:, None], f(s)[None, :]
    h = (a+b)/2
    x = np.divide(a, h, out=np.ones_like(h), where=h > 0)
    y = np.divide(b, h, out=np.ones_like(h), where=h > 0)
    dist2 = 4 * np.sin((t[:, None]-s[None, :])/2)**2
    return np.mean((xlogy(a, x) + xlogy(b, y)) / dist2)


def phase(f, m=4096, order=160):
    # Integrate sum_k |k| |Fourier_k[atan(f/t)]|^2 dt/pi on t>0
    # by Gauss-Legendre in u with t = u^4/(1-u). Use a separate FFT grid.
    x, w = roots_legendre(order)
    u = (x+1)/2
    t = u**4 / (1-u)
    weights = w/2 * u**3 * (4-3*u) / (1-u)**2
    angles = np.arctan(f(grid(m))[None, :] / t[:, None])
    mass = abs(np.fft.fft(angles, axis=1)/m)**2
    return weights @ (mass @ abs(np.fft.fftfreq(m)*m)) / np.pi


def polynomial(coeff):
    p = np.array(coeff) / np.linalg.norm(coeff)

    def density(t):
        return abs(np.polynomial.polynomial.polyval(np.exp(1j*t), p))**2

    return p, density


def bump(t):
    c = np.cos(t)
    return np.exp(np.divide(-1., c, out=np.full_like(c, -np.inf), where=c > 0))


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    mean = bump(grid(16384)).mean()
    quartic = 1 - 2*(3*np.sqrt(2) - np.log(1+np.sqrt(2))) / (3*np.pi)
    cases = {
        "constant": polynomial([1]),
        "quartic zero": polynomial([1, 2, 1]),
        "quadratic zero": polynomial([1, 1]),
        "three zeros": polynomial([1, 0, 0, 1]),
        "complex": polynomial([1, .4j, .3-.2j]),
        "complex + zero": polynomial([1, 1+.3j, .3j]),
        "Poisson r=0.8": (None, lambda t: .36 / (1.64 - 1.6*np.cos(t))),
        "zero semicircle": (None, lambda t: bump(t)/mean),
    }
    print("All densities have mean one. Columns report total errors.")
    print(f"{'density':16} {'N=16':>13} {'N=64':>13} {'N=256':>13} "
          f"{'chord 768':>13} {'phase 4096':>13}")
    for name, (p, f) in cases.items():
        costs = [gram_cost(f, n) if p is None else band_cost(p, n)
                 for n in (16, 64, 256)]
        if p is not None:
            assert abs(gram_cost(f, 64) - costs[1]) < 1e-10
        coarse, fine, integral = chord(f, 384), chord(f, 768), phase(f)
        assert min(np.diff([0, *costs, integral])) > -1e-9
        assert abs(costs[-1] - integral) < 5e-5
        # Quadratic zeros give slower grid convergence. Check the leading
        # m^-2 extrapolation against the phase calculation on a finer grid.
        assert abs(fine - integral) < 6e-6
        extrap = (4*fine-coarse)/3
        assert abs(extrap - integral) < 1e-6
        if name == "quartic zero":
            assert max(abs(fine - quartic), abs(integral - quartic)) < 1e-11
            assert abs(integral - costs[-1]) < 2e-10
        if name in ("quadratic zero", "three zeros"):
            q = 1 if name == "quadratic zero" else 3
            assert abs(extrap - q*(.5-1/np.pi)) < 1e-8
        print(f"{name:16}", " ".join(f"{abs(v):13.10f}" for v in (*costs, fine, integral)))

    rng = np.random.default_rng(536)
    for d in range(1, 9):
        for _ in range(3):
            tail = rng.normal(size=d) + 1j*rng.normal(size=d)
            p, f = polynomial(np.r_[1, .7*tail/abs(tail).sum()])
            assert abs(band_cost(p, 96) - chord(f, 192)) < 1e-8
    print("24 further complex polynomials passed |E_96 - chord_192| < 1e-8.")
    print(f"Quartic closed form {quartic:.12f} agrees with both integrals to 1e-11.")
    print("For 1 + cos(q theta), q = 1, 3, extrapolation agrees with q(1/2 - 1/pi) to 1e-8.")


if __name__ == "__main__":
    main()
