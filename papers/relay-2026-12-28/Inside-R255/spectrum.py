"""Finite ring via two independent twisted chains. Use --long for SciPy sizes."""
import argparse
from functools import lru_cache
from itertools import combinations
from math import cos, pi, sin

import numpy as np


D = -cos(pi/10)
THETA = 2*pi/5
V = sin(pi/10)/1.8


def occupancy_basis(L, particles):
    return {sum(1 << j for j in occupied): i
            for i, occupied in enumerate(combinations(range(L), particles))}


@lru_cache(None)
def ground(L, N, twist):
    """One-chain sector. Positive forward seam factor exp(i*THETA*twist)."""
    particles = L//2+N
    basis = occupancy_basis(L, particles)
    size = len(basis)
    rows, cols, values = [], [], []
    for x, i in basis.items():
        energy = 0.0
        for j in range(L):
            k = (j+1) % L
            p, q = (x >> j) & 1, (x >> k) & 1
            energy += D * (p-.5)*(q-.5)
            if p != q:
                rows.append(basis[x ^ (1 << j) ^ (1 << k)])
                cols.append(i)
                phase = 1
                if k == 0:
                    phase = (-1)**(particles-1)*np.exp(1j*THETA*twist*(p-q))
                values.append(-0.5*phase)
        rows.append(i)
        cols.append(i)
        values.append(energy)
    if L <= 10:
        H = np.zeros((size, size), dtype=complex)
        H[rows, cols] = values
        assert np.allclose(H, H.conj().T)
        energies, vectors = np.linalg.eigh(H)
        assert energies[1]-energies[0] > 1e-8
    else:
        from scipy.sparse import coo_matrix
        from scipy.sparse.linalg import eigsh
        H = coo_matrix((values, (rows, cols)), shape=(size, size)).tocsr()
        assert (H-H.getH()).nnz == 0
        seed = np.random.default_rng(63).normal(size=size)
        energies, vectors = eigsh(H, k=1, which="SA", v0=seed, tol=1e-11)
    v = vectors[:, 0]
    energy = energies[0]
    assert np.linalg.norm(H @ v-energy*v) < 1e-9
    # Physical one-site translation, conjugated by the gauge transformation.
    translated = np.zeros_like(v)
    for x, i in basis.items():
        last = x >> (L-1)
        y = ((x << 1) % (1 << L)) | last
        sign = (-1)**((particles-1)*last)
        translated[basis[y]] = sign*np.exp(1j*THETA*twist*(last-.5))*v[i]
    phase = np.vdot(v, translated)
    assert np.linalg.norm(translated-phase*v) < 1e-6
    return energy, phase, basis, v


def overlap(L, species, N, twist):
    """Apply local factors in order 0,1 (chain 1) or 0,L-1 (chain 2)."""
    _, _, basis, ref = ground(L, 0, 0)
    _, _, target, v = ground(L, N, twist)
    total = 0j
    for x, i in basis.items():
        amp = ref[i]
        for k in range(abs(N)):
            site = k if species == 1 else (-k) % L
            if bool(x & (1 << site)) == (N > 0):
                break
            amp *= (-1)**((x & ((1 << site)-1)).bit_count())
            x ^= 1 << site
        else:
            total += amp*v[target[x]].conjugate()
    return total


def check(L):
    e0, t0, _, _ = ground(L, 0, 0)
    assert abs(t0*t0-1) < 1e-8
    results = []
    momenta = []
    for a, b, p in [(2, -1, 1-L//2), (1, 2, 1+L//2),
                    (2, 1, -1-L//2), (-1, 2, -1+L//2)]:
        e1, t1, _, _ = ground(L, a, b)
        e2, t2, _, _ = ground(L, b, -a)
        assert abs(t1*t2 - np.exp(-1j*pi*p/L)) < 1e-8
        momenta.append(p)
        gap = e1 + e2 - 2*e0
        # The remaining inter-chain sign and diagonal phase are constant on
        # contributing configurations. Only the squared magnitude is needed.
        weight = L*abs(overlap(L, 1, a, b)*overlap(L, 2, b, -a))**2
        assert gap > 0 and weight > 0
        results.append([gap, gap*L/(2*pi*V), weight])
    assert np.max(abs(np.array(results)-results[0])) < 1e-7
    if L == 6:
        assert abs(results[0][1]-.447211845) < 1e-8
        assert abs(results[0][2]-.23964364) < 1e-8
    print(f"{L:2d}", *(f"{x:.8f}" for x in results[0]),
          " ".join(f"{p:+d}" for p in momenta))
    ground.cache_clear()


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--long", action="store_true",
                        help="include L=14 and L=18 using sparse diagonalisation")
    args = parser.parse_args()
    print("Equal results within each row for Q = 3, 4, 5, 0.")
    print(" L   gap        scaled gap   L|overlap|^2   momenta P*L/pi in charge order")
    for L in ((6, 10, 14, 18) if args.long else (6, 10)):
        check(L)


if __name__ == "__main__":
    main()
