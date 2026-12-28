"""R330. Full fixed-number two-chain switch. NumPy only, hbar set to one."""
from itertools import product
import numpy as np


def close(a, b, tol=2e-10):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


n = 2
m = 3*n-1
basis = [bits for bits in range(1 << m) if bits.bit_count() == n]
row = {bits: i for i, bits in enumerate(basis)}
eye = np.eye(len(basis))


def parity(bits, j):
    return (-1)**((bits & ((1 << j)-1)).bit_count())


def lift(h):
    # Apply c_i^dagger c_j to each occupation bit string. No sign shortcuts.
    out = np.zeros((len(basis), len(basis)), dtype=h.dtype)
    for col, bits in enumerate(basis):
        for j in range(m):
            if not (bits >> j) & 1:
                continue
            mid = bits ^ (1 << j)
            for i in range(m):
                if (mid >> i) & 1:
                    continue
                target = mid | (1 << i)
                out[row[target], col] += h[i, j]*parity(bits, j)*parity(mid, i)
    close(out, out.conj().T)
    return out


def end_link(k):
    t = np.zeros((m, m))
    t[k, n+k] = t[n+k, k] = 1.
    return lift(t)


def chain(a, b, weight=1.):
    L = np.array([[np.sqrt(1+a), 0.], [0., np.sqrt(1+b)], [-weight, weight]])
    h = np.zeros((m, m))
    h[n:, :n] = L
    h[:n, n:] = L.T
    H = lift(h)
    eps, modes = np.linalg.eigh(h)
    en, vec = np.linalg.eigh(H)
    assert (eps < -1e-10).sum() == n
    # Independent check of every many-body eigenvalue and the ground determinant.
    energies = [sum(eps[j] for j in range(m) if (bits >> j) & 1) for bits in basis]
    close(en, sorted(energies))
    slater = np.array([np.linalg.det(modes[[j for j in range(m) if (bits >> j) & 1], :n])
                       for bits in basis])
    close(abs(slater @ vec[:, 0]), 1)
    close(H @ slater, en[0]*slater)
    close(en[0], -sum(np.linalg.svd(L, compute_uv=False)))
    if weight == 1.:
        close(en[0], -np.sqrt(4+a+b+2*np.sqrt((2+a)*(2+b)-1)))
    return H, en[0], en[1]-en[0], vec[:, 0]


def pair(X, Y):
    H, e, gap, v = X
    G, f, gap2, w = Y
    M = np.kron(H, eye)+np.kron(eye, G)
    state = np.kron(v, w)
    vals = np.linalg.eigvalsh(M)
    close(M @ state, (e+f)*state)
    close(vals[:2], [e+f, e+f+min(gap, gap2)])
    return M, e+f, min(gap, gap2), state


def model(weight):
    arms = {ij: chain(*ij, weight) for ij in product((0, 1), repeat=2)}
    A = pair(arms[0, 0], arms[1, 1])
    B = pair(arms[0, 1], arms[1, 0])
    R = end_link(n-1)
    D = (np.sqrt(2)-1)*(np.kron(R, eye)-np.kron(eye, R))
    close(B[0]-A[0], D)
    for left in (np.kron(end_link(0), eye), np.kron(eye, end_link(0))):
        close(D @ left, left @ D)
    if weight == 1:
        for ij, (_, energy, gap, _) in arms.items():
            print(f"chain {ij[0]}{ij[1]}: ground {energy:.12f}  gap {gap:.12f}")
        print(f"right-only difference max residual {abs(B[0]-A[0]-D).max():.1e}")
    return A, B, arms


def switch(A, B, bias, g, T, title):
    H, e, _, a = A
    G, f, _, b = B
    e0 = e-bias
    dim = len(H)
    K = np.block([[H-bias*np.eye(dim), g*np.eye(dim)],
                  [g*np.eye(dim), G]])
    initial = np.r_[a, np.zeros_like(a)]
    # Remove one common phase only, then evolve the full 200-dimensional system.
    centered = K-e0*np.eye(2*dim)
    en, V = np.linalg.eigh(centered)
    amp = V.T @ initial
    final = V @ (np.exp(-1j*T*en)*amp)
    close(np.linalg.norm(initial), 1)
    close(np.linalg.norm(final), 1)
    close(np.linalg.norm(centered @ initial), g, 1e-12)
    close(np.linalg.norm(centered @ final), g, 1e-12)
    close(final.conj() @ centered @ final, 0., 1e-12)
    # Cross-check without removing the common phase.
    raw, U = np.linalg.eigh(K)
    direct = U @ (np.exp(-1j*T*raw)*(U.T @ initial))
    close(final, np.exp(1j*T*e0)*direct, 5e-10)
    fa, fb = final[:dim], final[dim:]
    pb = np.linalg.norm(fb)**2
    pa0, pb0 = abs(a @ fa)**2, abs(b @ fb)**2
    leakage = np.linalg.norm(fa-a*(a@fa))**2+np.linalg.norm(fb-b*(b@fb))**2
    close(pa0+pb0+leakage, 1.)
    overlap = abs(a @ b)
    R = np.hypot((e0-f)/2, g*overlap)
    projected = (g*overlap/R*np.sin(R*T))**2
    if title == "incidence removed":assert leakage<1e-28
    shown = "<1e-28" if leakage<1e-28 else f"={leakage:.3e}"
    print(f"{title}: p_B={pb:.12f}  p_B_ground={pb0:.12f}  leakage{shown}")
    print(f"  two-ground projection={projected:.12f}  overlap={overlap:.12f}")
    return pb, leakage


def main():
    A, B, arms = model(1.)
    D = A[1]-B[1]
    assert 0 < D < B[2]/2
    g = D/20
    T = np.pi/(2*g)
    print(f"chain dim {len(eye)}  pair dim {len(A[0])}  switch dim {2*len(A[0])}")
    print(f"E_A={A[1]:.12f}  E_B={B[1]:.12f}  Delta={D:.12f}")
    print(f"g={g:.12f}  T={T:.9f}  gT={g*T:.12f}")
    p, _ = switch(A,B,0.,g,T,"natural")
    r = g/D
    ceiling = (2*r/(1+r*r))**2
    assert p <= ceiling + 1e-10
    aligned, leak = switch(A,B,D,g,T,"aligned")
    overlap = abs(A[3] @ B[3])
    mu = np.sqrt(1-overlap**2)
    gap = min(A[2], B[2])
    floor = max(0., np.sin(np.pi*overlap/2)-np.pi*g*mu/gap)**2
    assert aligned >= floor-1e-10
    assert leak <= (2*g/gap)**2+1e-10
    print(f"natural ceiling={ceiling:.12f}  aligned floor={floor:.12f}")
    # Switch interaction unchanged when the left setting is absent.
    left0 = pair(arms[0,0], arms[0,1])
    right0 = pair(arms[0,1], arms[0,0])
    close(left0[1], right0[1])
    close(right0[0]-left0[0], B[0]-A[0])
    remote, _ = switch(left0,right0,0.,g,T,"equal left settings")
    assert remote > .99
    # A second run uses only an analytic lower scale, not the true contrast.
    alpha = np.arccosh(1.5)
    floor_g = .8/np.pi*np.exp(-4*alpha-1/np.sinh(alpha))/np.sqrt(2)/20
    floor_T = np.pi/(2*floor_g)
    print(f"alternative g={floor_g:.12f}  T={floor_T:.9f}")
    slow, _ = switch(A,B,0.,floor_g,floor_T,"natural, smaller coupling")
    slow_aligned, _ = switch(A,B,D,floor_g,floor_T,"aligned, smaller coupling")
    assert slow < .01 and slow_aligned > .99
    A0, B0, _ = model(0.)
    close(A0[1]-B0[1], 0.)
    control, _ = switch(A0,B0,0.,g,T,"incidence removed")
    close(control,1.)
    print("Slater, spectrum, locality, energy, probability and control checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
