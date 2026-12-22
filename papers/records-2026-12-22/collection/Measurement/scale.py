"""O(4) finite-volume gap and common scale check. See Scale.md for sources."""
import os
from math import log, pi

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


def gaps(lengths, nodes, cells, cutoff, iterations):
    """Solve both even O(4) TBA systems. Lengths are in inverse mass units."""
    ell = np.asarray(lengths, dtype=float)[:, None]
    dx = cutoff / cells
    x = (np.arange(cells) + 0.5) * dx
    y = pi * x / 2
    c = np.cosh(y)
    kernel = dx / 4 * (1 / np.cosh(y[:, None] - y)
                       + 1 / np.cosh(y[:, None] + y))
    k = np.arange(2, nodes + 1)[:, None]

    def energy(excited):
        # Large-volume auxiliary Y_k from Eqs. (32)-(35), (107).
        aux = (k*k - 1) * (x*x / (x*x + k*k) if excited else np.ones_like(x))
        source = np.tanh(y / 2)**2 if excited else np.ones_like(x)
        first = source * np.exp(-ell*c + 2 * (kernel @ np.log1p(aux[0])))
        base = np.empty((len(ell), nodes, cells))
        base[:, 0] = first
        base[:, 1:] = aux
        # Subtract the limiting solution before truncating the auxiliary integrals.
        # Node 1 has zero infinite-volume Y, so its subtracted logarithm is zero.
        reference = np.log1p(base)
        reference[:, 0] = 0
        correction = np.zeros_like(base)
        for _ in range(iterations):
            h = (np.log1p(base * np.exp(correction)) - reference) @ kernel
            correction[:, 0] = 2 * h[:, 1]  # two equal wings
            correction[:, 1:-1] = h[:, :-2] + h[:, 2:]
            correction[:, -1] = h[:, -2]   # next node frozen at its limit
        integral = dx / 2 * np.sum(c * np.log1p(first * np.exp(correction[:, 0])), axis=1)
        return int(excited) - integral

    return ell[:, 0] * (energy(True) - energy(False))


def halve_one_loop(u):
    return 1 / (1/u + 2*log(2)/(3*pi))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    lattice = np.array([1.584, 2.309, 4.132])
    errors = np.array([0.004, 0.010, 0.010])
    published = np.array([1.5821717, 2.3087261, 4.0611160])
    # A scale sensitivity check, including a value chosen to fit the last row.
    factors = np.array([1.0, 1.016, 1.01868685])
    sizes = factors[:, None] * np.array([1., 2., 4.])
    print("O(4) continuum TBA. Numerical truncation check, no lattice simulation.")
    print("one-loop half step at 4.132 and 4.0611160:",
          *(f"{halve_one_loop(x):.4f}" for x in (lattice[2], published[2])))
    assert round(halve_one_loop(lattice[2]), 4) == 2.5700
    print("nodes cells cutoff iterations scale u(scale) u(2*scale) u(4*scale)")
    runs = []
    for config in [(20, 120, 24, 240), (32, 256, 40, 560)]:
        values = gaps(sizes.ravel(), *config).reshape(sizes.shape)
        runs.append(values)
        for factor, row in zip(factors, values):
            print(*config, f"{factor:.8f}", *(f"{u:.7f}" for u in row))
    coarse, fine = runs
    assert np.max(abs(fine - coarse)) < 1e-5
    assert np.max(abs(fine[0] - published)) < 2e-6
    assert np.all(np.diff(fine, axis=0) > 0)
    assert fine[1, 2] < lattice[2] - errors[2]
    assert fine[1, 1] > lattice[1] + errors[1]
    assert abs(fine[2, 2] - lattice[2]) < 1e-6
    print("scale (lattice - fine) / quoted error at nominal mL = 1, 2, 4")
    for factor, row in zip(factors, (lattice - fine) / errors):
        print(f"{factor:.8f}", *(f"{v:+.2f}" if abs(v) >= 0.005 else "0.00" for v in row))


if __name__ == "__main__":
    main()
