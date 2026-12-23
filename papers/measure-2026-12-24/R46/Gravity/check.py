"""Exact moment matching, physical phase readout and constrained transfer checks.

Run with Python 3.10+ and NumPy. The units for the examples are Omega = 1.
No files or online inputs are needed.
"""
from fractions import Fraction as F
from math import comb, exp, isqrt, lcm, pi, sqrt

import numpy as np


def close(a, b, tol=2e-11):
    if not np.allclose(a, b, rtol=0, atol=tol):
        raise AssertionError(np.max(np.abs(a-b)))


def check_four_pairs():
    """Two states of three source pairs, each facing the same fourth pair."""
    ensembles = [
        [(F(2, 5), (0, 0, 0)), (F(3, 5), (4, 5, 8))],
        [(F(7, 8), (2, 2, 5)), (F(1, 8), (2, 10, 13))],
    ]
    expansions = []
    for label, rows in enumerate(ensembles):
        law = {}
        for weight, source in rows:
            source_sq = sum(n*n for n in source)
            energies = []
            for m in [4, 16]:
                e = isqrt(source_sq+m*m)
                assert e*e == source_sq+m*m
                law[e] = law.get(e, 0) + weight/2
                energies.append(e)
            assert (energies[1]-energies[0]) % 4 == 2*label
            # Fifth pair supplies a sign and axis degeneracy at each magnitude.
            # Check every one and a coherent superposition on the full basis.
            modes = [(m, 0) for m in (4, 16)]
            axes = np.array([[(m, n), (-m, n), (n, m), (n, -m)] for m, n in modes])
            freqs = np.sqrt(source_sq + np.sum(axes**2, axis=2))
            reference = np.array([1., 2j, -3., 4j])/sqrt(30)
            output = np.exp(-1j*pi*freqs/2)*reference[None, :]/sqrt(2)
            close(output[1], (-1)**label*output[0])
            close(output.T @ output.conj(), np.outer(reference, reference.conj()))
        moments = [sum(w*e**k for e, w in law.items()) for k in range(4)]
        assert moments[:3] == [1, 13, 199]
        expansions.append(law)
        print("label", label, "expansion moments 0..3:", *moments)
    assert expansions[0] != expansions[1]
    print("Five-pair extension: both sign and axis preserved")


def determinant(rows):
    """Exact elimination, including the sign from the row permutations."""
    a = [[F(x) for x in row] for row in rows]
    n = len(a)
    out = F(1)
    for col in range(n):
        k = next((k for k in range(col, n) if a[k][col]), None)
        if k is None:
            return F(0)
        if k != col:
            a[k], a[col] = a[col], a[k]
            out = -out
        pivot = a[col][col]
        out *= pivot
        for i in range(col+1, n):
            q = a[i][col]/pivot
            for j in range(col+1, n):
                a[i][j] -= q*a[col][j]
    return out


def matched(order):
    """Alternating cofactor construction, no fitted or rounded probabilities."""
    n = order+2
    multiple = lcm(*range(1, n+1))
    d = multiple*(2*n**3//multiple + 1)
    low, high = d//n-n, d//n+n
    pairs = []
    for z in range(1, n+1):
        x, y = d//z-z, d//z+z
        q = x*x-low*low
        assert q == y*y-high*high and q >= 0
        assert not pairs or y < pairs[-1][0]
        assert (y-x) % 4 == 2*(z % 2)
        pairs.append((x, y))
    moment_matrix = [[F(x**j+y**j, 2) for x, y in pairs] for j in range(n)]
    cofs = [(-1)**i*determinant([row[:i]+row[i+1:] for row in moment_matrix[:-1]])
            for i in range(n)]
    assert all(a*b < 0 for a, b in zip(cofs, cofs[1:]))
    groups = []
    for parity in [0, 1]:
        raw = [abs(c) if (j+1) % 2 == parity else 0 for j, c in enumerate(cofs)]
        groups.append([x/sum(raw) for x in raw])
    for j, row in enumerate(moment_matrix):
        delta = sum((p-q)*v for p, q, v in zip(*groups, row))
        assert (delta == 0) == (j <= order)
    return low, high, pairs[0][1]


def measurement():
    """Direct propagation in the physical product basis. No gate relabelling."""
    h = np.sqrt(np.array([0, 81])[:, None]+np.array([144, 1600])[None, :])
    plus = np.array([1., 1.])/sqrt(2)
    minus = np.array([1., -1.])/sqrt(2)
    m = np.exp(-1j*pi*h/2)*plus[None, :]
    close(np.abs(m @ plus)**2, [1, 0])
    close(np.abs(m @ minus)**2, [0, 1])
    # The reduced source of a coherent superposition is maximally mixed.
    close(m @ m.conj().T/2, np.eye(2)/2)
    print("k=0,9 pointer sign fidelity: 1,1. Coherent source purity: 1/2.")


def check_no_signal():
    """Correlated inputs, unnormalized selected histories on the remaining cells."""
    rng = np.random.default_rng(4601)
    worst = 0.
    def draw(shape):
        return rng.normal(size=shape)+1j*rng.normal(size=shape)
    phases = np.exp(1j*np.array([0., pi, .31]))
    for _ in range(40):
        amp = draw((3, 4))
        amp /= np.linalg.norm(amp)
        flipped = phases[:, None]*amp
        q = np.array([4, 16, 19])[:, None]**2 + np.array([0, 3, 13, 25])[None, :]**2
        for _ in range(4):
            evolution = np.exp(-1j*rng.random()*np.sqrt(q))
            unitary, _ = np.linalg.qr(draw((4, 4)))
            outcome = unitary @ np.diag([1., .8, .7, .3])
            amp = (amp*evolution) @ outcome.T
            flipped = (flipped*evolution) @ outcome.T
            worst = max(worst, np.max(np.abs(amp.T @ amp.conj()
                                            - flipped.T @ flipped.conj())))
    assert worst < 2e-12
    print("40 four-step phase erasures, largest unnormalized remote change", f"{worst:.2g}")


def check_chain():
    """Direct spin-chain propagation, logical encoding and dephasing."""
    rng = np.random.default_rng(4602)
    for L in (1, 2, 5, 12):
        # One logical sign coordinate, one source. n_j = 2 + j.
        sigma = np.zeros((L+1, L+1))
        for j in range(L):
            sigma[j+1, j] = sigma[j, j+1] = sqrt((j+1)*(L-j))/2
        e, V = np.linalg.eigh((2+L/2)*np.eye(L+1)+sigma)
        close(e, np.arange(2, L+3))
        gates = [np.eye(2)]
        H = (2+L/2)*np.eye(2*(L+1), dtype=complex)
        W = np.zeros_like(H)
        for j in range(L):
            U, _ = np.linalg.qr(rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)))
            gates.append(U @ gates[-1])
            H[2*j+2:2*j+4, 2*j:2*j+2] = sigma[j+1, j]*U
            H[2*j:2*j+2, 2*j+2:2*j+4] = sigma[j+1, j]*U.conj().T
        for j, G in enumerate(gates):
            W[2*j:2*j+2, 2*j:2*j+2] = G
        embedding = np.kron(V.T, np.eye(2)) @ W.conj().T
        close(embedding.conj().T @ np.kron(np.diag(e), np.eye(2)) @ embedding, H)
        end = (V*np.exp(-1j*pi*e)) @ V.T
        close(abs(end[-1, 0])**2, 1.)
        loaded = (V*np.exp(-1j*pi*np.sqrt(e**2+9**2))) @ V.T
        assert abs(loaded[-1, 0])**2 < 1
        # Nonselective Gaussian resolution in units of Omega.
        for sigma_p in (0., .25, 1., 4.):
            gram = (np.eye(L+1) if not sigma_p else
                    np.exp(-(e[:, None]-e[None, :])**2/(8*sigma_p**2)))
            amps = V[-1]*V[0]*np.exp(-1j*pi*e)
            p = (amps.conj() @ gram @ amps).real
            predicted = sum(comb(2*L, L+r)*
                            (exp(-r*r/(8*sigma_p**2)) if sigma_p else int(r == 0))
                            for r in range(-L, L+1))/4**L
            close(p, predicted)
        print(f"L={L:2d} ideal=1 loaded(k=9)={abs(loaded[-1, 0])**2:.9f} "
              f"exact expansion read={comb(2*L, L)/4**L:.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    measurement()
    check_four_pairs()
    for m in range(1, 11):
        low, high, max_e = matched(m)
        print(f"exact matched moments 0..{m:2d}, pointer ({low},{high}), max E/Omega={max_e}")
    check_no_signal()
    check_chain()
    print("PASS")
