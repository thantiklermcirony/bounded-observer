"""Finite checks for R239 Network.md. Python 3 + NumPy, no randomness."""
import itertools
import math

import numpy as np


def decision(a, b):
    return int((a % 4, b % 4) in {(1, 3), (3, 1)})


def permutations():
    words = list(itertools.product(range(4), repeat=2))
    for a, b in words:
        assert decision(a, b) == decision(-a, -b)
        for c, d in words:
            x, y = (a + c) % 4, (b + d) % 4
            assert ((x - c) % 4, (y - d) % 4) == (a, b)
            assert (-x) % 4 == (-a - c) % 4
            for flag in (0, 1):
                # Applying the same terminal operation in the output region
                # removes the forward edge action on the fixed flag.
                assert flag ^ decision(x, y) ^ decision(x, y) == flag
    for u, v in itertools.product((-1, 1), repeat=2):
        assert decision(u, v) == (u != v)
    print("Z4 x Z4 register permutations, reflection, terminal undo: passed")


def rail(L):
    D = 8 * L
    j = np.arange(D, dtype=float)
    w = np.sqrt((j + 1) * (D - j)) / (D + 1)
    assert np.all(w <= 0.5)
    assert np.all(w[1:] + w[:-1] <= 1.0)
    return w, math.pi * (D + 1) / 2


def one_clock():
    w, T = rail(6)
    D = len(w)
    H = np.eye(D + 1) - np.diag(w, 1) - np.diag(w, -1)
    h, U = np.linalg.eigh(H)
    assert h.min() > 0 and h.max() < 2
    for frac in (0.1, 0.5, 2 / 3, 0.8, 1.0):
        prob = abs(U @ (np.exp(-1j * h * T * frac) * U[0])) ** 2
        p = math.sin(math.pi * frac / 2) ** 2
        ref = [math.comb(D, k) * p**k * (1 - p)**(D - k)
               for k in range(D + 1)]
        assert max(abs(prob - ref)) < 1e-12
    print("49-site shifted clock spectrum and binomial law: passed")


def evolve(L, offsets, rates=None):
    """Actual simultaneous rails on the invariant input sector.

    Drop the scalar diagonal and factor i**(sum of coordinates) out of
    the state. Each active row contributes one coordinate and a mod-4
    counter for its signed number of successful column reads. Empty
    rows factor off. The terminal flag is undone, then read by conjugacy.
    """
    w, T = rail(L)
    D, n = len(w), len(offsets)
    assert len(set(offsets)) == n and all(0 <= r < L for r in offsets)
    shape = (4,) * n + (D + 1,) * (n + 1)
    speeds = (1.,) * (n + 1) if rates is None else rates
    assert len(speeds) == n + 1 and all(0.9 <= v <= 1.1 for v in speeds)
    clocks = [(axis, speeds[axis - n] * w.reshape((D,) + (1,) * (2 * n - axis)))
              for axis in range(n, 2 * n + 1)]

    def shift(x):
        y = np.zeros_like(x)
        for axis, weights in clocks:
            base = (slice(None),) * axis
            left = base + (slice(None, -1),)
            right = base + (slice(1, None),)
            y[right] += weights * x[left]
            y[left] -= weights * x[right]
        # Replace just the nontrivial column hops, including their reverses.
        for r, offset in enumerate(offsets):
            j = 4 * L + offset
            idx = [slice(None)] * (2 * n)
            idx[n + r] = slice(L, None)
            lo, hi = tuple(idx + [j]), tuple(idx + [j + 1])
            y[hi] += speeds[-1] * w[j] * (np.roll(x[lo], 1, axis=r) - x[lo])
            y[lo] -= speeds[-1] * w[j] * (np.roll(x[hi], -1, axis=r) - x[hi])
        return y

    state = np.zeros(shape)
    state.flat[0] = 1.0
    period = 3 if rates is None else 20
    steps = period * math.ceil(T * sum(speeds) / period)
    scans = ((steps * 2 // 3, steps) if rates is None else
             (steps * 3 // 4, steps * 9 // 10))
    dt = T / steps  # dt * generator norm <= 1
    for step in range(1, steps + 1):
        term = state.copy()
        for k in range(1, 20):
            term = (dt / k) * shift(term)
            state += term
        if step in scans:
            assert abs(np.sum(state**2) - 1) < 2e-12
            p = np.sum(state[..., 5 * L + 1:]**2, axis=tuple(range(n, 2*n + 1)))
            # A co-located pair shares the same signed read count.
            wrong = []
            for u, v in itertools.product((-1, 1), repeat=2):
                yes = sum(p[k] for k in np.ndindex(p.shape)
                          if decision(u * k[0], v * k[-1]))
                wrong.append(1 - yes if u != v else yes)
            assert abs(wrong[0] - wrong[3]) < 1e-12
            assert abs(wrong[1] - wrong[2]) < 1e-12
            assert 0 <= min(wrong) and max(wrong) < 0.5
            if step == steps:
                assert max(wrong) < 0.02
            print(f"{L:2d} {str(offsets):8} {step/steps:.4f} "
                  f"{abs(wrong[0]):.6e} {abs(wrong[1]):.6e}")


def estimates():
    print("Illustrative worst-case bounds, J=1, h=L^2")
    print(" L  window Pbound end Pbound   dressed extra norm")
    for L in (32, 64, 128, 256, 512, 1024):
        _, T = rail(L)
        eta = 2 * T * max(math.exp(-2 * L / 9),
                          math.sqrt(L) * math.exp(-25 * L / 72))
        h = L**2
        delta = math.sqrt(8 * (L**2 + 1)) / h**2
        rho = T * (4 / h + 2 * (L + 1) * delta)
        print(f"{L:4d} {min(1., eta + math.exp(-L/8))**2:.6e} "
              f"{min(1., eta)**2:.6e} {rho:.6e}")
    # Exact vacuum overlap for 4 real oscillator arrays. Uniform single
    # particles sit in unsqueezed modes and leave this overlap unchanged.
    for L in (2, 4, 8, 16, 32):
        h = L**2
        ev = 4 * np.sin(np.pi * np.arange(L) / L) ** 2
        lam = ev[:, None] + ev[None, :]
        r = 0.25 * np.log1p(lam / h**2)
        log_ov = -2 * np.sum(np.log1p(2 * np.sinh(r / 2) ** 2))
        assert -2 * np.expm1(log_ov) <= 8 * (L**2 + 1) / h**4
        assert np.max(lam / (np.sqrt(h**2 + lam) + h)) <= 4 / h
        # Bare occupation in an all-vacuum spectator band K through 2K.
        # Periodic translation symmetry makes the site value a mode average.
        K = L**2
        band = 0.0
        tail = 0.0
        for ell in range(K, 2 * K + 1):
            squeeze = 0.25 * np.log1p(lam / ell**2)
            band += 8 * np.mean(np.sinh(squeeze)**2)
            tail += 32 / ell**4
        assert 0 < band <= tail <= 128 / (3 * K**3)
    print("Periodic transverse spectrum and uniform-input squeeze bound: passed")
    print("Bare occupation bound on spectator bands K through 2K: passed")


if __name__ == "__main__":
    permutations()
    one_clock()
    print("Actual static walk, sign-conditioned error probabilities")
    print(" L row(s)   t/T    agree        disagree")
    for size in (1, 2, 4, 8):
        evolve(size, (0,))
    evolve(2, (0, 1))
    for speeds in ((0.9, 1.1), (1.1, 0.9)):
        print(f"Uniform multipliers per track, row and column {speeds}")
        evolve(4, (0,), speeds)
    estimates()
