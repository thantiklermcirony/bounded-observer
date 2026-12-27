"""Occupation-basis checks for the interacting three-loop graph in Zero.md.

Python and NumPy. Run with python -B zero.py. No input files.
"""
from collections import defaultdict
from itertools import combinations, product
from math import pi, sqrt

import numpy as np


SIGMA = np.array([[[0, 1], [1, 0]],
                  [[0, -1j], [1j, 0]],
                  [[1, 0], [0, -1]]], dtype=complex)
GAP = 1 - sqrt(6)/4
TOL = 2e-11


def fermion(word, i, create):
    """Site i has sign (-1) raised to the number of occupied earlier modes."""
    bit = 1 << i
    if bool(word & bit) == create:
        return None
    sign = (-1)**((word & (bit-1)).bit_count())
    return word ^ bit, sign


def hub():
    # The two indicated basis vectors are a1^* a2^* |0> and a3^* a4^* |0>.
    omega = np.zeros(16)
    omega[[3, 12]] = 1/sqrt(2)
    xi = omega.copy()
    xi[12] *= -1
    add = np.zeros((16, 4))
    for i, word in product(range(4), (3, 12)):
        state = fermion(word, i, True)
        if state is not None:
            dest, sign = state
            add[dest, i] = sqrt(2)*sign*omega[word]
    assert np.allclose(add.T @ add, np.eye(4))
    b = [np.outer(xi, col) for col in add.T]
    other = np.eye(16) - np.outer(omega, omega) - add @ add.T
    return omega, b, other


OMEGA, B, OTHER = hub()


def coefficients(phi):
    """The 16 by 16 coefficient matrix multiplies noncanonical hub transitions."""
    M = np.zeros((16, 16), dtype=complex)
    M[:4, :4] = np.diag([73/64, 73/64, 2, 2])
    for j, angle in enumerate(phi):
        a = 4 + 4*j
        M[:2, a:a+2] = np.eye(2)/4
        M[:2, a+2:a+4] = 1j*SIGMA[j]/4
        M[a:a+4, a:a+4] = 2*np.eye(4)
        M[a:a+2, a+2:a+4] = np.exp(1j*angle)*np.eye(2)
        M[a+2:a+4, a:a+2] = M[a:a+2, a+2:a+4].conj().T
    M[4:, :4] = M[:4, 4:].conj().T
    assert np.linalg.eigvalsh(M)[0] >= GAP-TOL
    return M


class Sector:
    """Sparse action in the complete charge N occupation basis, including the hub."""

    def __init__(self, n):
        self.words = [sum(1 << i for i in occ) for occ in combinations(range(16), n)]
        self.index = {word: j for j, word in enumerate(self.words)}
        self.lower = defaultdict(list)
        self.potential = {}
        for col, word in enumerate(self.words):
            h, outer = word & 15, word & ~15
            for dest in np.flatnonzero(OTHER[:, h]):
                row = self.index[outer | int(dest)]
                self.potential[row, col] = OTHER[dest, h]
            # Hub modes come first. Outer annihilation includes hub parity.
            for i, transition in enumerate(B):
                for dest in np.flatnonzero(transition[:, h]):
                    self.lower[outer | int(dest)].append((i, col, transition[dest, h]))
            for i in range(4, 16):
                state = fermion(word, i, False)
                if state is not None:
                    dest, sign = state
                    self.lower[dest].append((i, col, sign))
        assert all(word.bit_count() == n-1 for word in self.lower)

    def blocks(self, M):
        # Contract pairs of lowering amplitudes through every intermediate word.
        entries = defaultdict(complex, self.potential)
        for terms in self.lower.values():
            for i, row, left in terms:
                for j, col, right in terms:
                    if M[i, j] != 0:
                        entries[row, col] += np.conj(left)*M[i, j]*right
        # Split only at exact zeros of the assembled occupation matrix.
        neighbours = [set() for _ in self.words]
        for (r, c), value in entries.items():
            if value != 0:
                neighbours[r].add(c)
                neighbours[c].add(r)
        visited = set()
        for seed in range(len(self.words)):
            if seed in visited:
                continue
            nodes = [seed]
            visited.add(seed)
            for site in nodes:
                for dest in sorted(neighbours[site]):
                    if dest not in visited:
                        nodes.append(dest)
                        visited.add(dest)
            H = np.array([[entries.get((i, j), 0j) for j in nodes] for i in nodes])
            assert np.max(abs(H-H.conj().T)) < TOL
            yield nodes, H
        assert len(visited) == len(self.words)


def insertions(source, target, ground, create):
    """Use all sixteen canonical operators, including canonical hub fermions."""
    result = np.zeros((len(target.words), 16), dtype=complex)
    for col, word in enumerate(source.words):
        for i in range(16):
            state = fermion(word, i, create)
            if state is not None:
                dest, sign = state
                result[target.index[dest], i] += sign*ground[col]
    return result


def solve(sectors, M):
    """Build Lehmann eigenvalues and residues from all N=1,2,3 states."""
    spectra = {}
    largest = 0
    for n, sector in sectors.items():
        E = []
        vectors = []
        for nodes, H in sector.blocks(M):
            largest = max(largest, len(nodes))
            e, V = np.linalg.eigh(H)
            E.extend(e)
            vectors.append((nodes, V))
        assert len(E) == len(sector.words)
        spectra[n] = np.asarray(E), vectors
    e, vectors = spectra[2]
    ground = np.zeros(len(sectors[2].words), dtype=complex)
    for nodes, V in vectors:
        ground[nodes] = V[:, 0] if abs(e[0]) < TOL else 0
        e = e[len(nodes):]
    E2 = np.sort(spectra[2][0])
    assert abs(E2[0]) < TOL and E2[1] >= GAP-TOL
    analytic = np.array([OMEGA[w] if w < 16 else 0 for w in sectors[2].words])
    assert abs(abs(np.vdot(analytic, ground))-1) < TOL
    energies, amplitudes = [], []
    for n in (3, 1):
        e, vectors = spectra[n]
        assert e.min() >= GAP-TOL
        X = insertions(sectors[2], sectors[n], ground, n == 3)
        Y = np.vstack([V.conj().T @ X[nodes] for nodes, V in vectors])
        energies.append((n-2)*(e-E2[0]))
        amplitudes.append(Y if n == 3 else Y.conj())
    return np.concatenate(energies), np.vstack(amplitudes), largest


def check(sectors, phi):
    M = coefficients(phi)
    e, A, largest = solve(sectors, M)
    # Independently evaluate the closed form at zero and at imaginary frequency.
    S = np.einsum('a,aij->ij', np.sin(phi), SIGMA)
    I = np.eye(2)
    for z in (0j, 1j):
        G = A.conj().T @ (A/(z-e)[:, None])
        exact = np.zeros_like(G)
        W = (z-73/64)*I - (3*(z-3)*I+S)/(8*((z-3)**2-1))
        exact[:2, :2] = (np.linalg.inv(W) + I/(z+1))/2
        exact[2:4, 2:4] = (1/(z-2)+1/(z+1))*I/2
        exact[4:, 4:] = np.linalg.inv(z*np.eye(12)-M[4:, 4:])
        assert np.linalg.norm(G-exact) < TOL
        if z == 0:
            static = G
    # The first flux-sensitive moment for the two active hub probes has order 3.
    a = 73/64
    expected = [I, (a-1)*I/2, (a*a+3/8+1)*I/2,
                ((a**3+2*a*3/8+9/8-1)*I+S/8)/2]
    assert np.linalg.norm(A.conj().T @ A-np.eye(16)) < TOL
    for r, target in enumerate(expected):
        moment = A[:, :2].conj().T @ (e[:, None]**r*A[:, :2])
        assert np.linalg.norm(moment-target) < TOL
    return static, largest


def octahedron(sectors, centre):
    """Oriented determinant overlaps of the positive space of the full G(0)."""
    frames = {}
    for axis, sign in product(range(3), (-1, 1)):
        delta = sign*pi/2*np.eye(3)[axis]
        G, _ = check(sectors, centre+delta)
        e, V = np.linalg.eigh(G)
        assert min(abs(e)) >= 1/130-TOL
        frames[axis, sign] = V[:, e > 0]
        assert frames[axis, sign].shape == (16, 3)
    angle = 0
    for signs in product((-1, 1), repeat=3):
        a, b, c = (frames[i, s] for i, s in enumerate(signs))
        if np.prod(signs) < 0:
            b, c = c, b
        loop = np.linalg.det((a.conj().T @ b) @ (b.conj().T @ c) @ (c.conj().T @ a))
        assert abs(loop) > .1
        angle += np.angle(loop)
    return angle/(2*pi)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    sectors = {n: Sector(n) for n in (1, 2, 3)}
    print("Complete occupation sectors N=1,2,3:", *(len(s.words) for s in sectors.values()))
    _, largest = check(sectors, np.array([.31, -.68, 1.27]))
    print("Largest connected block at the generic twist:", largest)
    for centre, sign in ((np.zeros(3), 1), (np.array([pi, 0., 0.]), -1)):
        G, _ = check(sectors, centre)
        assert np.count_nonzero(abs(np.linalg.eigvalsh(G)) < TOL) == 2
        charge = octahedron(sectors, centre)
        assert abs(charge-sign) < TOL
        print(f"Centre {tuple(int(t/pi) for t in centre)} times pi, "
              f"two zero eigenvalues, octahedron charge {charge:+.8f}.")
    print("15 twists. Ground state, sector lower bounds, all canonical residues summed,")
    print("G(0), G(i) and active hub moments 0 through 3 passed at tolerance 2e-11.")


if __name__ == "__main__":
    main()
