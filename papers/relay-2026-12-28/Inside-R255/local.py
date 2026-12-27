"""Direct occupation-basis checks of Ring.md. Python and NumPy, no input files."""
from itertools import product
from math import cos, pi, sin

import numpy as np


THETA = 2*pi/5
DELTA = -cos(pi/10)
VELOCITY = pi*sin(pi/10)/(2*(pi-pi/10))
SECTORS = ((2, -1), (1, 2), (2, 1), (-1, 2))


def z(x, j):
    return 2*((x >> j) & 1) - 1


def phase4(x, y, L):
    """Four times the exponent B before multiplication by theta."""
    return sum(z(x, j)*z(y, k) for j in range(L) for k in range(j))


def sign_to_site(x, j):
    return (-1)**((x & ((1 << j) - 1)).bit_count())


def transitions(x, y, L, bonds):
    """All allowed directed hops. Return target, sign, 4*phase, 4*seam."""
    for species, (a, b) in enumerate(((x, y), (y, x))):
        for j in bonds:
            k = (j + 1) % L
            if z(a, j) == z(a, k):
                continue
            direction = z(a, j)
            source, dest = (j, k) if direction == 1 else (k, j)
            mid = a ^ (1 << source)
            target = mid ^ (1 << dest)
            sign = sign_to_site(a, source)*sign_to_site(mid, dest)
            phase = 2*direction*(z(b, j) if species == 0 else -z(b, k))
            seam = 0
            if k == 0:
                seam = 4*direction*(b.bit_count() - L//2)*(-1)**species
            xy = (target, y) if species == 0 else (x, target)
            yield xy, sign, phase, seam


def rotate(x, L):
    top = x >> (L-1)
    return ((x << 1) % (1 << L)) | top, (-1)**(top*(x.bit_count()-1))


def check_phases(L):
    B = {(x, y): phase4(x, y, L)
         for x, y in product(range(1 << L), repeat=2)}
    count = 0
    for (x, y), initial in B.items():
        for target, sign, phase, seam in transitions(x, y, L, range(L)):
            assert initial - B[target] + phase == seam
            species = x if target[0] != x else y
            changed = (x ^ target[0]) | (y ^ target[1])
            crossing = changed == (1 | (1 << (L-1)))
            assert sign == ((-1)**(species.bit_count()-1) if crossing else 1)
            count += 1
        u, _ = rotate(x, L)
        v, _ = rotate(y, L)
        assert initial - B[u, v] == 2*(z(x, L-1)*(y.bit_count()-L//2)
                                       - z(y, L-1)*(x.bit_count()-L//2))
    print(f"L={L}: {len(B)} configurations, {count} directed hops.")
    print("Integer phase differences, seam signs and physical translation passed.")


def direct_basis(L, N):
    return [(x, y) for x, y in product(range(1 << L), repeat=2)
            if (x.bit_count(), y.bit_count()) == (L//2+N[0], L//2+N[1])]


def direct_H(L, states, bonds, theta):
    """Original correlated-hopping Hamiltonian, without removing its phases."""
    index = {s: i for i, s in enumerate(states)}
    H = np.zeros((len(states), len(states)), dtype=complex)
    for i, (x, y) in enumerate(states):
        H[i, i] = DELTA/4 * sum(z(w, j)*z(w, (j+1) % L)
                                 for w in (x, y) for j in bonds)
        for target, sign, phase, _ in transitions(x, y, L, bonds):
            H[index[target], i] += -0.5*sign*np.exp(1j*theta*phase/4)
    assert np.max(abs(H-H.conj().T)) < 1e-13
    return H


def check_dimer():
    H = direct_H(2, list(product(range(4), repeat=2)), (0,), -THETA)
    energies = np.linalg.eigvalsh(H)
    one = [DELTA/4, DELTA/4, -DELTA/4-.5, -DELTA/4+.5]
    target = sorted(a+b for a, b in product(one, repeat=2))
    assert max(abs(energies-target)) < 1e-12
    assert abs(energies[1]-energies[0] - (1+DELTA)/2) < 1e-12
    print(f"Dimer: all 16 levels matched. Unique ground, gap {(1+DELTA)/2:.10f} at G=1.")


def projected_triple(L, source, dest, vector, N):
    """Act in the full ordering (all species 1 modes, then species 2)."""
    index = {s: i for i, s in enumerate(dest)}
    out = np.zeros(len(dest), dtype=complex)
    for (x, y), amp in zip(source, vector):
        state = x | (y << L)
        for species, number in enumerate(N):
            for j in range(abs(number)):
                # Keep the two insertions on species 2 at 0 and L-1.
                # Then the phase change of B is fixed on contributing states.
                site = j if species == 0 else L + (-j) % L
                if bool(state & (1 << site)) == (number > 0):
                    amp = 0
                    break
                amp *= sign_to_site(state, site)
                state ^= 1 << site
        if amp:
            out[index[state % (1 << L), state >> L]] += amp
    return out


def direct_light():
    L = 6
    base = direct_basis(L, (0, 0))
    H = direct_H(L, base, range(L), THETA)
    E, V = np.linalg.eigh(H)
    assert E[1]-E[0] > 1e-8
    # The two winding trials are orthogonal to the ground state.
    costs = []
    for sign in (-1, 1):
        phase = [sum(j*((x >> j) & 1) for j in range(L)) for x, _ in base]
        trial = V[:, 0] * np.exp(sign*2j*pi*np.array(phase)/L)
        assert abs(np.vdot(V[:, 0], trial)) < 1e-12
        costs.append(np.vdot(trial, H @ trial).real - E[0])
    assert E[1]-E[0] <= min(costs)+1e-11
    assert sum(costs)/2 <= L/2*(1-cos(2*pi/L))+1e-11
    print(f"L=6 balanced block: gap {E[1]-E[0]:.8f}, winding cost {min(costs):.8f}.")
    print("Direct L=6 sectors: Q, P*L/pi, scaled difference, L times squared local overlap")
    for N, expected_p in zip(SECTORS, (-2, 4, -4, 2)):
        states = direct_basis(L, N)
        energy, states_v = np.linalg.eigh(direct_H(L, states, range(L), THETA))
        assert energy[1]-energy[0] > 1e-8
        w = states_v[:, 0]
        index = {s: i for i, s in enumerate(states)}
        translated = np.zeros_like(w)
        for i, (x, y) in enumerate(states):
            u, sx = rotate(x, L)
            v, sy = rotate(y, L)
            translated[index[u, v]] = sx*sy*w[i]
        assert np.linalg.norm(translated - np.exp(-1j*pi*expected_p/L)*w) < 1e-10
        local = projected_triple(L, base, states, V[:, 0], N)
        residue = L * abs(np.vdot(w, local))**2
        scaled = (energy[0]-E[0])*L/(2*pi*VELOCITY)
        assert abs(scaled-.447211845) < 1e-8 and abs(residue-.23964364) < 1e-8
        print(f"{2*N[0]+N[1]} {expected_p:+d} {scaled:.8f} {residue:.8f}")


def check_lattice():
    N = np.array(SECTORS, dtype=int).T
    J = np.array([[0, 1, 0, 1], [-1, 0, -1, 0]])
    assert np.all((N-J) % 2 == 0)
    columns = np.vstack(((N+J)//2, (N-J)//2))
    eta = np.diag([1, 1, -1, -1])
    inv = eta @ columns.T @ eta
    assert np.array_equal(inv @ columns, np.eye(4, dtype=int))
    assert np.array_equal(np.array([[2, 1], [1, 2]]) @ N,
                          [[3, 4, 5, 0], [0, 5, 4, 3]])
    currents = 5*J - 2*np.vstack((N[1], -N[0]))
    assert np.array_equal(currents, N @ eta)
    for pair in (N[:, :2], N[:, 2:]):
        assert np.array_equal(pair.T @ pair, 5*np.eye(2, dtype=int))
    back = inv @ np.array([[1, 0], [0, 1], [-1, 0], [0, -1]])
    assert np.array_equal(back.T, [[2, 1, -2, 1], [-1, 2, -1, -2]])
    assert not np.any(back.T @ eta @ back)
    print("Chiral lattice, both charges, integral inverse and two null vectors passed.")


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    check_phases(6)
    check_dimer()
    direct_light()
    check_lattice()


if __name__ == "__main__":
    main()
