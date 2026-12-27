"""Deterministic finite-ring checks. Run with python -B kicks.py (NumPy only).

A_d moves a charge q forward r sites, d=q*r including its sign.
H=V+sum(A_d+A_d^*), X=sum q*x, U_s=exp(-i*s*a*X), a=2*pi/L.
The wrap at the seam contributes only whole turns. V is diagonal here.
T_d+i J_d = 2 conjugate(<A_d>). Then d<E>/dt at zero for the
uniform Peierls phase A_d -> exp(i*t*d) A_d is sum d J_d.
Only t=integer*a is identified with a position kick on the ring.
"""

import numpy as np


def energy(rho, H):
    return np.einsum("ij,ji->", rho, H)


def hamiltonian(V, hops, t=0.0):
    H = np.diag(V.astype(complex))
    for d, A in hops.items():
        B = np.exp(1j * t * d) * A
        H += B + B.conj().T
    return H


def check(L, X, V, hops, rho, passive=True):
    H = hamiltonian(V, hops)
    a = 2 * np.pi / L
    d = np.array(list(hops))
    Z = 2 * np.conj([energy(rho, A) for A in hops.values()])
    T, J = Z.real, Z.imag
    C = (np.cos(a*d) - 1) @ T
    S = np.sin(a*d) @ J
    I = d @ J
    changes = []
    for s in (-1, 1):
        U = np.exp(-1j * s * a * X)
        after = U[:, None] * rho * U.conj()[None, :]
        delta = energy(after - rho, H)
        assert abs(delta - (C + s*S)) < 1e-11
        changes.append(delta.real)
    assert abs(min(changes) - (C - abs(S))) < 1e-11
    h = 1e-5
    slope = energy(rho, hamiltonian(V, hops, h) - hamiltonian(V, hops, -h)) / (2*h)
    assert abs(slope - I) < 1e-8
    if passive:
        assert C >= abs(S) - 1e-11
        bound = (C + abs((a*d - np.sin(a*d)) @ J)) / a
        coarse = a/2 * (d**2 @ abs(T)) + a**2/6 * (abs(d)**3 @ abs(J))
        # A separate estimate from |exp(iu)-1-iu| <= u^2/2.
        modulus = a/2 * (d**2 @ abs(Z))
        assert abs(I) <= min(bound, modulus) + 1e-11
        assert bound <= coarse + 1e-11
    return T, J, C, S, I


def two_species(L, flux):
    # One distinguishable particle of each charge. The contact potential
    # couples them. Particle 2 is also subject to a weak site potential.
    x, y = np.indices((L, L)).reshape(2, -1)
    X = x - 2*y
    V = 0.83 * (x == y) + 0.19 * np.cos(2*np.pi*y/L)
    hops = {}
    for q, r, amplitude in [(1, 1, 1.), (1, 2, 0.34), (-2, 1, 0.57), (-2, 2, 0.11)]:
        d = q*r
        target = ((x+r) % L)*L+y if q == 1 else x*L+(y+r) % L
        A = np.zeros((L*L, L*L), complex)
        A[target, np.arange(L*L)] = -amplitude * np.exp(1j * d * flux / L)
        hops[d] = A
    E, P = np.linalg.eigh(hamiltonian(V, hops))
    for beta in (None, 0.4, 2.0):
        p = (E == E[0]).astype(float) if beta is None else np.exp(-beta*(E-E[0]))
        rho = (P * (p/p.sum())) @ P.conj().T
        _, _, C, S, I = check(L, X, V, hops, rho)
        if L == 11 and beta is None and flux > 0:
            assert abs(I) > 1e-3
            print(f"L={L}, q=(1,-2), flux/pi={flux/np.pi:.2f}, ground state")
            print(f"C={C:.8f}  S={S:.8f}  I={I:.8f}  min kick cost={C-abs(S):.8f}")


def plane(L, weights, k=0, ground=True):
    X = np.arange(L)
    V = np.zeros(L)
    hops = {r: -w*np.roll(np.eye(L), r, axis=0) for r, w in enumerate(weights, 1)}
    v = np.exp(2j*np.pi*k*X/L) / np.sqrt(L)
    rho = np.outer(v, v.conj())
    H = hamiltonian(V, hops)
    gap = energy(rho, H).real - np.linalg.eigvalsh(H)[0]
    assert abs(gap) < 1e-11 if ground else gap > 1e-3
    return check(L, X, V, hops, rho, passive=ground)


def main():
    for L in (7, 9, 11):
        for phi in (-0.37, 0.37):
            two_species(L, phi*np.pi)
    print("18 interacting ground/Gibbs checks passed, signed displacements 1,2,-2,-4")

    L = 12
    u = np.pi/L
    _, _, C, S, _ = plane(L, [np.exp(1j*u)])
    assert abs(C - abs(S)) < 1e-11
    T, J, C, S, I = plane(L, np.exp(1j*u*np.array([1, 2])))
    naive = np.tan(u)*abs(sum(T))
    assert abs(C - abs(S)) < 1e-11 and abs(I) > naive
    print(f"Half flux, r=1,2: |I|={abs(I):.8f} > tan(pi/L)|sum T|={naive:.8f}")
    print("Exact kick bound saturated for r=1 alone and for r=1,2 together")

    T, J, C, S, I = plane(L, np.exp(1j*np.array([np.pi/3, -np.pi/6])))
    naive = np.tan(u)*abs(T[0])
    assert abs(J[0]) > naive and C > abs(S)
    print(f"Frustrated ground state: |J_1|={abs(J[0]):.8f} > tan(pi/L)|T_1|={naive:.8f}")

    # Both kicks uphill at a local band minimum above the true ground.
    _, _, C, S, _ = plane(L, [0.2, 1.0], k=L//2, ground=False)
    assert C > abs(S)
    print(f"Excited state passing both kicks: min kick cost={C-abs(S):.8f}")
    _, _, C, S, _ = plane(L, [1.0], k=1, ground=False)
    assert C < abs(S)
    print(f"Excited state failing one kick: extracted work={abs(S)-C:.8f}")


if __name__ == "__main__":
    main()
