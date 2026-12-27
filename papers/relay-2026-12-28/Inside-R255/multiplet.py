"""First complete excited multiplet of the uniform copy, using dense NumPy.

Particle numbers label computational blocks only. Select the multiplet by
energy alone. Its tests use physical charge, two-site translation relative
to the vacuum, and the derivative with respect to one physical flux.
"""
from functools import lru_cache
from itertools import product
from math import pi, sin

import numpy as np

from spectrum import D, THETA, occupancy_basis


TOL = 1e-9  # Absolute energy tolerance for grouping, in Hamiltonian units.


def chain(L, n, twist, phase, project=False):
    """Single spin-chain block including the fermionic seam sign.

    phase is an additional seam angle. When requested, return eigenvectors,
    physical one-site translation at zero added flux and dH/d(phase).
    """
    particles = L//2 + n
    basis = occupancy_basis(L, particles)
    H = np.zeros((len(basis), len(basis)), dtype=complex)
    if project:
        assert phase == 0
        T, dH = np.zeros_like(H), np.zeros_like(H)
    phi = THETA*twist
    seam = (-1)**(particles-1) * np.exp(1j*(phi+phase))
    for x, i in basis.items():
        for j in range(L):
            k = (j+1) % L
            p, q = (x >> j) & 1, (x >> k) & 1
            H[i, i] += D*(p-.5)*(q-.5)
            if p and not q:
                r = basis[x ^ (1 << j) ^ (1 << k)]
                H[r, i] = -.5*(seam if k == 0 else 1)
                H[i, r] = H[r, i].conjugate()
                if project and k == 0:
                    dH[r, i] = 1j*H[r, i]
                    dH[i, r] = dH[r, i].conjugate()
        if project:
            last = x >> (L-1)
            y = ((x << 1) % (1 << L)) | last
            sign = (-1)**((particles-1)*last)
            T[basis[y], i] = sign*np.exp(1j*phi*(last-.5))
    if not project:
        return np.linalg.eigvalsh(H)
    assert np.linalg.norm(H @ T - T @ H) < 1e-10
    E, V = np.linalg.eigh(H)
    assert np.linalg.norm(H @ V - V*E) < 1e-10
    return E, V, T, dH


def spectrum(L, flux=0.0):
    """All product levels, including all multiplicities and empty/full chains."""
    labels = range(-L//2, L//2+1)

    @lru_cache(None)
    def levels(n, twist, phase):
        return chain(L, n, twist, phase)

    blocks = {}
    for a, b in product(labels, repeat=2):
        x = levels(a, b, 2*flux)
        y = levels(b, -a, flux)
        blocks[a, b] = x[:, None] + y[None, :]
    assert sum(block.size for block in blocks.values()) == 4**L
    return blocks


def compress(L, blocks, energy):
    """Compress Q, T^2 and -L dH/d(flux) to a complete energy cluster.

    All three operators conserve the computational blocks. Within each
    block form every matrix element, including off-diagonal elements.
    Paired column indices select tensor products without building the full
    two-chain matrices. Products of overlaps below are entrywise.
    """
    parts = []
    for (a, b), energies in blocks.items():
        i, j = np.nonzero(abs(energies-energy) <= TOL)
        if not len(i):
            continue
        e, x, tx, dx = chain(L, a, b, 0, project=True)
        f, y, ty, dy = chain(L, b, -a, 0, project=True)
        assert np.max(abs(e[i]+f[j]-energy)) <= 2*TOL
        x, y = x[:, i], y[:, j]
        T2 = (x.conj().T @ (tx @ (tx @ x))) * (y.conj().T @ (ty @ (ty @ y)))
        slope = (2*(x.conj().T @ dx @ x)*(y.conj().T @ y)
                 + (x.conj().T @ x)*(y.conj().T @ dy @ y))
        parts.append(((2*a+b)*np.eye(len(i)), T2, -L*slope))
    size = sum(len(q) for q, _, _ in parts)
    out = np.zeros((3, size, size), dtype=complex)
    start = 0
    for block in parts:
        stop = start + len(block[0])
        out[:, start:stop, start:stop] = block
        start = stop
    return out


def diagnose(L, Q, T2, J):
    """Use only operators in the multiplet. J is the negative scaled slope."""
    eye = np.eye(len(Q))
    for A in (Q, J):
        assert np.linalg.norm(A-A.conj().T) < 1e-9
        assert np.linalg.norm(A @ T2-T2 @ A) < 1e-9
    assert np.linalg.norm(Q @ J-J @ Q) < 1e-9
    assert np.linalg.norm(T2.conj().T @ T2-eye) < 1e-9
    # For T|P> = exp(-iP)|P>, the two predicted phases of T^2 are
    # -exp(-2 pi i/L) and -exp(+2 pi i/L). Check both quadratures.
    hand = (T2-T2.conj().T)/(2j*sin(2*pi/L))
    assert np.linalg.norm(T2+np.cos(2*pi/L)*eye-1j*sin(2*pi/L)*hand) < 1e-9
    assert np.linalg.norm(hand @ hand-eye) < 1e-9
    charges = []
    for sign in (1, -1):
        p, v = np.linalg.eigh((eye+sign*hand)/2)
        v = v[:, p > .5]
        q = np.linalg.eigvalsh(v.conj().T @ Q @ v)
        assert np.max(abs(q-np.rint(q))) < 1e-9
        charges.append(tuple(int(round(x)) for x in q))
    assert charges == [(-4, -3, 3, 4), (-5, 0, 0, 5)]
    # Difference of characters at a sixth root of unity and two moments.
    right, left = map(np.array, charges)
    diff = tuple(int(sum(right**r)-sum(left**r)) for r in (2, 4))
    chi = [sum(np.exp((1j*pi/3)*q)) for q in (right, left)]
    assert diff == (0, -576) and np.max(abs(np.array(chi)-[-3, 3])) < 1e-9
    target = hand @ Q
    speed = max(0.0, np.vdot(target, J).real/np.vdot(target, target).real)
    assert np.linalg.norm(J) > 0
    residual = (np.linalg.norm(J-speed*target)/np.linalg.norm(J))**2
    # A neutral pair can have opposite slopes even when their trace vanishes.
    q, v = np.linalg.eigh(Q)
    v = v[:, abs(q) < .5]
    neutral = np.linalg.eigvalsh(v.conj().T @ J @ v)
    return charges, diff, (speed, residual, *neutral)


def check(L):
    blocks = spectrum(L)
    levels = np.sort(np.concatenate([e.ravel() for e in blocks.values()]))
    ground = levels[0]
    first = levels[levels > ground+TOL][0]
    multiplicity = np.count_nonzero(abs(levels-first) <= TOL)
    second = levels[levels > first+TOL][0]
    assert np.count_nonzero(levels <= ground+TOL) == 1
    assert min(first-ground, second-first) > 1000*TOL
    q0, t0, j0 = compress(L, blocks, ground)
    assert abs(q0.item()) < TOL and abs(j0.item()) < TOL
    assert abs(abs(t0.item())-1) < TOL
    Q, T2, J = compress(L, blocks, first)
    T2 /= t0.item()
    assert len(Q) == multiplicity
    charges, diff, result = diagnose(L, Q, T2, J)
    # Check invariance under mixing all eight states in an unrelated basis.
    U = np.fft.fft(np.eye(len(Q)), norm="ortho")
    transformed = diagnose(L, *(U.conj().T @ A @ U for A in (Q, T2, J)))
    assert transformed[:2] == (charges, diff)
    assert np.max(abs(np.array(transformed[2])-result)) < 1e-9
    # For positive flux, energy shifts are ordered as the negatives of J.
    # Use all levels again, without matching individual species or states.
    delta = 1e-5
    deriv = np.linalg.eigvalsh(-J/L)
    for sign in (-1, 1):
        shifted = spectrum(L, sign*delta)
        all_levels = np.concatenate([e.ravel() for e in shifted.values()])
        radius = min(first-ground, second-first)/2
        shell = all_levels[abs(all_levels-first) < radius]
        assert shell.size == multiplicity
        slopes = np.sort((shell-first)/(sign*delta))
        assert np.max(abs(slopes-deriv)) < 2e-5
    speed, residual, minus, plus = result
    print(f"L={L}: {len(blocks)} blocks, {len(levels)} levels. "
          f"First gap {first-ground:.8f}, multiplicity {multiplicity}, "
          f"next gap above ground {second-ground:.8f}.")
    print(f"  Relative T^2 phases -exp(-/+2pi i/L), charges {charges[0]} and {charges[1]}.")
    print(f"  Right minus left moments (2,4) = {diff}. Characters at exp(i pi/3) = (-3, 3).")
    print(f"  Best scale {speed:.8f}, squared relative residual {residual:.8f}, "
          f"neutral J eigenvalues {minus:.8f}, {plus:.8f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    print("Uniform copy, all numbers. J = -L times the physical flux derivative.")
    for length in (6, 10):
        check(length)
    print("Complete multiplets, basis changes and both flux perturbations passed.")
