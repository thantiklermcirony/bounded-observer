"""R463. Static couplings, synthetic tests, Python 3.11 and NumPy.

Period tau=1 throughout. Distances use half the trace norm. The rotor
tests a maximally entangled system-reference input, not the worst input.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from math import ceil, pi
import numpy as np


def adj(A):
    return A.conj().T


def close(A, B, tol=1e-10):
    assert np.max(np.abs(A-B)) < tol


def evolve(G, t):
    e, V = np.linalg.eigh(G)
    return (V*np.exp(-1j*t*e)) @ adj(V)


def generator(V):
    e, Q = np.linalg.eig(V)
    H = (Q*(-np.angle(e))) @ np.linalg.inv(Q)
    H = (H+adj(H))/2
    close(evolve(H, 1), V)
    assert max(abs(np.linalg.eigvalsh(H))) <= pi+1e-10
    return H


def td(A, B):
    return sum(abs(np.linalg.eigvalsh(A-B)))/2


def choi(columns):
    # Columns are the evolved images of the two system input vectors.
    # Their last output index is the system. The last input index is
    # retained as reference. All earlier factors are traced out.
    Z = columns.reshape(-1, 4)/np.sqrt(2)
    return Z.T @ Z.conj()


def target(H, r, j):
    result = r**(j-1)*choi(evolve(H, j))
    for k in range(1, j):
        result += (1-r)*r**(k-1)*choi(evolve(H, k))
    return result


def diagonal_case():
    r = .6
    theta = np.arccos(r)
    launch = np.kron((np.array([1, 0, 1, 0])/np.sqrt(2))[:, None], np.eye(2))
    K = np.zeros((8, 8), complex)
    for j in (0, 1):
        C = np.zeros((4, 4), complex)
        for a, sign in enumerate((1, -1)):
            C[2*a+1, 2*a] = 1
            C[2*a, 2*a+1] = np.exp(1j*j*sign*theta)
        K += np.kron(generator(C), np.diag([1-j, j]))
    for gap in np.linspace(-6*pi, 6*pi, 49):
        H = np.diag([0., gap])
        G = K + np.kron(np.eye(4), H)
        close(choi(evolve(G, 1) @ launch), target(H, r, 1))
        close(td(choi(evolve(G, 2) @ launch), target(H, r, 2)), (1-r)/2)
    print("Known axis, r=0.6. Exact first channel and second trace distance"
          " 0.2 on 49 gaps with a Bell input.")


def bandwidth():
    rng = np.random.default_rng(463)
    K = rng.normal(size=(8, 8))+1j*rng.normal(size=(8, 8))
    K += adj(K)
    K /= max(abs(np.linalg.eigvalsh(K)))
    R = np.kron(np.eye(4), np.diag([0., 1.]))
    D = R @ K @ R + (np.eye(8)-R) @ K @ (np.eye(8)-R)
    print("Unit coupling norm, time 2, diagonal-block approximation")
    print(" gap/pi   operator error    ceiling")
    for n in (2, 8, 32, 128):
        gap = n*pi
        err = np.linalg.norm(evolve(K+gap*R, 2)-evolve(D+gap*R, 2), 2)
        assert err <= 6/gap
        print(f"{n:7d}   {err:14.9f}   {6/gap:.9f}")


def pulses(L, r):
    V = np.zeros((L, L))
    V[0, 0], V[1, 0] = np.sqrt(r), np.sqrt(1-r)
    V[0, -1], V[1, -1] = np.sqrt(1-r), -np.sqrt(r)
    for i in range(1, L-1):
        V[i+1, i] = 1
    swap = np.eye(4)[[0, 2, 1, 3]]
    first = np.kron(np.eye(L), swap)
    first[:4, :4] = np.eye(4)
    last = np.kron(V, np.eye(4)) @ first
    return first, last


def rotor():
    L, r, h = 3, .5, .5
    H = h*np.array([[.6, -.8j], [.8j, -.6]])
    first, last = pulses(L, r)
    G1, G2 = generator(first), generator(last)
    dim = len(first)
    initial = np.eye(dim, dtype=complex)[:, :2]
    ideal = last @ np.kron(np.eye(2*L), evolve(H, 1)) @ first
    for j in range(1, L+1):
        close(choi(np.linalg.matrix_power(ideal, j) @ initial), target(H, r, j))
    print("Three ideal steps with a dummy qubit reproduce every target Choi state.")
    print("Static rotor, r=0.5, unknown qubit spectral width 1")
    print("    a    M    joint dim     Bell TD 1     Bell TD 2     Bell TD 3")
    for a, M in ((.1, 12), (.05, 24), (.025, 48)):
        freq = np.arange(-M, M+1)
        # Fourier coefficients of the compact cosine packet on the unit circle.
        packet = np.sqrt(a)*(np.sinc(2*a*freq-.5)+np.sinc(2*a*freq+.5))
        packet /= np.linalg.norm(packet)
        start = np.kron(packet[:, None], initial)
        # Compression of the two fixed rectangular pulse potentials.
        diff = freq[:, None]-freq[None, :]
        R1 = np.sinc(a*diff)*np.exp(-3j*pi*a*diff)
        R2 = R1.conj()
        K = (np.kron(np.diag(2*pi*freq), np.eye(dim)) +
             np.kron(R1, G1) + np.kron(R2, G2))
        G = K + np.kron(np.eye(len(K)//2), H)
        close(G, adj(G))
        energies, Q = np.linalg.eigh(G)
        coeff = adj(Q) @ start
        errors = []
        for j in range(1, L+1):
            columns = Q @ (np.exp(-1j*j*energies)[:, None]*coeff)
            errors.append(td(choi(columns), target(H, r, j)))
        print(f"{a:6.4f} {M:4d} {len(G):12d}", *(f"{e:13.8f}" for e in errors))
    assert max(errors) < .06
    tol = .01
    a = tol/(16*L*h)
    scale = (pi/(2*a)+2*(h+pi/a))/(2*pi)
    M = ceil((2+L*pi/a)*scale/(tol/2))
    upper = 8*L*a*h + (2+L*pi/a)*scale/(M+1)
    assert upper <= tol
    print(f"Conservative sufficient choice for all inputs at 0.01: "
          f"a={a:.10f}, M={M}. This size was not simulated.")


if __name__ == "__main__":
    diagonal_case()
    bandwidth()
    rotor()
