"""Exact probability bounds and small matrix checks for a Haar coherent turn."""

from fractions import Fraction as F
from math import comb

import numpy as np


def example():
    n, k, g = 32, 26, 2_000_000
    eta, eps = F(9, 10), F(1, 16)
    # Allow the small circuit all system wires except A, plus clean ancillas.
    wires = n - 1 + 2*g
    assert wires < 2**22
    assert 1 + 2*F(22, 7)*g/eps < 2**28  # pi < 22/7
    net_bits = g * (2*22 + 16*28)
    base = 1 - (eta-eps)**2 / 2
    assert base < F(2, 3) and base**2 < F(1, 2)
    bits = 2**(n-2) - net_bits - 2
    assert bits == 89_741_822
    r, s = 2**(n-k), 2**k
    bad = F(r*r-1, r*s+1) / F(1, 200)
    assert bits > 30 and bad + F(1, 2**30) < F(1, 5000)
    assert 2*F(95, 100)-1 == eta and 2*999_999+1 <= g
    print("Haar example, n=32, designated control set size 26")
    print(f"At most {g} gates on 31 other qubits plus clean auxiliaries")
    print(f"Probability of overlap >= 0.90 below 2^(-{bits})")
    print(f"Unrestricted Bell below 0.995 or turn below 0.99 at most {float(bad):.10f} (rounded)")
    print("Both conclusions together have probability above 0.9998")
    print("A deterministic decoder reaching Bell probability 0.95 then needs >= 1000000 gates")


def identity_tail():
    # For identity control the positive weight has the Beta(m,m) law.
    checked = 0
    for n in range(1, 8):
        m = 2**(n-1)
        for t in (F(1, 4), F(1, 2), F(3, 4), F(9, 10)):
            u = (1+t)/2
            tail = sum(comb(2*m-1, j)*u**j*(1-u)**(2*m-1-j) for j in range(m))
            assert 0 < tail <= (1-t*t)**m
            checked += 1
    print(f"{checked} exact one-sided identity tails checked against the Chernoff bound")


def small_states():
    rng = np.random.default_rng(264)
    count = 0
    for r, s in ((2, 8), (4, 16), (8, 8), (8, 32)):
        z = np.diag([1.]*(r//2) + [-1.]*(r//2))
        for _ in range(20):
            x = rng.standard_normal((r, s)) + 1j*rng.standard_normal((r, s))
            x /= np.linalg.norm(x)
            rho = x @ x.conj().T
            eig, v = np.linalg.eigh(rho)
            root = (v*np.sqrt(np.maximum(eig, 0))) @ v.conj().T
            score = np.linalg.svd(root @ z @ root, compute_uv=False).sum()
            # A control on the second index of the bipartite amplitude matrix.
            values, w = np.linalg.eigh(x.conj().T @ z @ x)
            control = ((w*np.where(values < 0, -1., 1.)) @ w.conj().T).T
            changed = x @ control.T
            assert np.linalg.norm(changed @ changed.conj().T - rho) < 1e-11
            assert abs(np.vdot(x, z @ changed) - score) < 1e-11
            # Align the purification with an ideal Bell pair and purify E.
            u, sigma, vh = np.linalg.svd(x, full_matrices=True)
            right = vh.conj().T
            right[:, :r] = right[:, :r] @ u.conj().T
            decoded = x @ right
            assert np.linalg.norm(decoded[:, :r] - root) < 1e-11
            y = decoded.reshape(2, r//2, s//r, 2, r//2)
            bell = np.linalg.norm(y[0, :, :, 0, :] + y[1, :, :, 1, :])**2 / 2
            deficit = r*np.linalg.norm(rho - np.eye(r)/r)**2
            assert 1 - deficit <= sigma.sum()**2/r + 1e-11
            assert sigma.sum()**2/r <= bell + 1e-11
            assert 2*bell-1 <= score + 1e-11 <= 1 + 2e-11
            count += 1
    print(f"{count} small states matched the maximizing control, reduced state and Bell witness")
    print("The large example uses inequalities only. No large state was simulated.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    example()
    identity_tail()
    small_states()
