"""R417. Finite matrix checks for retained X outputs, plus exact count tests."""
from fractions import Fraction
from math import comb, cos, pi

import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=3e-12, rtol=0)


def choose(n, j):
    return comb(n, j) if 0 <= j <= n else 0


def optimum(n, length):
    assert length > 0
    T = np.array([[choose(2*n, n+i-j)/4**n for j in range(length)]
                  for i in range(length)])
    w, U = np.linalg.eigh(T)
    u = np.abs(U[:, -1])
    check(T @ u, w[-1]*u)
    return w[-1], u


def basis(n):
    h = np.array([j.bit_count() for j in range(2**n)])
    H = np.array([[(-1)**int(h[i & j]) for i in range(2**n)]
                  for j in range(2**n)]) / np.sqrt(2**n)
    check(H.T @ H, np.eye(2**n))
    return h, H


def shifted(x, indices):
    z = np.zeros(indices.shape)
    keep = (indices >= 0) & (indices < len(x))
    z[keep] = x[indices[keep]]
    return z


def outcomes(n, d):
    # The independent reference measurement in each total energy sector.
    h, H = basis(n)
    best, u = optimum(n, d)
    probs = np.zeros_like(H)
    for e in range(d+n):
        active = (0 <= e-h) & (e-h < d)
        v = H[:, active]
        check(v.T @ v, np.eye(active.sum()))
        mapped = v * u[e-h[active]]
        probs += abs(mapped @ H[active, :])**2
    check(probs.sum(axis=0), 1)
    check(np.diag(probs), best)
    if n == 1:
        check(2*best-1, cos(pi/(d+1)))
    return best


def retained(n, d, rng):
    # Amplitudes in the actual charged output basis, including the record.
    h, H = basis(n)
    best, u = optimum(n, d-n)
    p = u*u
    w = np.convolve(np.bincount(h)/len(h), p)
    check(w.sum(), 1)
    check(np.arange(d) @ w, np.arange(d-n) @ p + n/2)
    shifted_u = shifted(u, np.arange(d)[:, None] - h)
    # J[record s, retained y, battery b, input x] on the supplied battery.
    J = np.einsum("sy,sx,bx->sybx", H, H, shifted_u)
    energy = h[:, None] + np.arange(d)
    for e in range(n+d):
        block = J[:, energy == e, :].reshape(-1, len(h))
        check(block.T @ block, np.diag(shifted(w, e-h)))
    # Each fixed-input energy component therefore extends to an orthogonal.
    probs = []
    effects = []
    for s, W in enumerate(J):
        V = W.reshape(-1, len(h))
        effects.append(V.T @ V)
        probs.append(np.sum((V @ H)**2, axis=0))
        # Test factorization for every input, at amplitude level.
        rest = np.einsum("y,ybx->bx", H[s], W)
        check(W, H[s, :, None, None]*rest[None, :, :])
    check(sum(effects), np.eye(len(h)))
    check(np.diag(probs), best)
    if n == 1:
        check(2*best-1, cos(pi/d))
    # Include stationary coherences within the equal-weight subspaces.
    A = rng.normal(size=H.shape)+1j*rng.normal(size=H.shape)
    A[h[:, None] != h[None, :]] = 0
    rho = A @ A.conj().T
    rho /= np.trace(rho)
    for s, effect in enumerate(effects):
        out = np.einsum("ybx,xz,tbz->yt", J[s], rho, J[s], optimize=True)
        target = np.outer(H[s], H[s])
        check(out, target*(H[s] @ rho @ H[s]))
        check(effect[h[:, None] == h[None, :]], target[h[:, None] == h[None, :]])
    # Independent marginal optimizer with a sine profile.
    l = d-n
    z = np.sqrt(2/(l+1))*np.sin(pi*np.arange(1,l+1)/(l+1))
    check(z[1:] @ z[:-1], cos(pi/(l+1)))
    return best


def battery_ground_test():
    target = np.ones((2,2))/2
    for q in np.linspace(0, .5, 21):
        ket = np.array([[0, np.sqrt(1-q)], [np.sqrt(q), 0]])
        system = ket @ ket.T
        battery = ket.T @ ket
        check(np.abs(np.linalg.eigvalsh(system-target)).sum()/2,
              np.sqrt(.25+(.5-q)**2))
        check(np.abs(np.linalg.eigvalsh(battery-np.diag([0,1]))).sum()/2, q)


def interference(n):
    h, H = basis(n)
    size = len(h)
    # One shared energy store records the number of transitions.
    s = (size-1)//3
    psi = H[s, :, None]*(np.arange(n+1)[None, :] == n-h[:, None])
    shared = psi @ psi.T
    # Sign correction uses only energy-diagonal Z gates.
    sign = np.sign(H[s])
    corrected = sign[:, None]*shared*sign[None, :]
    ideal = np.ones((size,size))/size
    check(corrected, ideal*(h[:, None] == h[None, :]))
    for j in range(n):
        rest = np.moveaxis(psi.reshape([2]*n+[n+1]), j, 0).reshape(2,-1)
        check(rest @ rest.T, np.eye(2)/2)
    D = np.stack([(h == k)/np.sqrt(comb(n, k)) for k in range(n+1)])
    projector = D.T @ D
    check(projector @ projector, projector)
    check(np.trace(projector @ corrected), 1)
    check(np.trace(projector)/size, (n+1)/size)
    check(abs(np.linalg.eigvalsh(corrected-np.eye(size)/size)).sum()/2,
          1-(n+1)/size)
    m = np.array([comb(n,k) for k in range(n+1)])
    F = D.T @ np.diag(np.minimum(1, m/100)) @ D
    assert np.max(np.diag(F)) <= 0.01+1e-12
    check(np.trace(F @ corrected), float(power(n)))


def power(n):
    counts = [comb(n,k) for k in range(n+1)]
    return sum(m*min(1, Fraction(m, 100)) for m in counts)/2**n


if __name__ == "__main__":
    rng = np.random.default_rng(417)
    battery_ground_test()
    print("Ground input | 21 battery return and conditional distances passed")
    print("n  d   word success, outcomes only   with exact retained states")
    for n in (1, 2, 3, 4):
        for d in (n+1, n+2, n+4, n+7):
            loose = outcomes(n, d)
            tight = retained(n, d, rng)
            assert loose > tight
            print(f"{n} {d:2d}             {loose:.8f}                   {tight:.8f}")
    print("Sector Gram matrices, poststates and stationary comparisons passed")
    for n in range(1, 8):
        interference(n)
    print("Shared-store mimic and pooled effect checked through n=7")
    print("At 1% diagonal false-positive ceiling")
    for n in (8, 10, 12, 14):
        print(f"n={n:2d} | ideal acceptance {float(power(n)):.8f}")
    assert power(14) > Fraction(997,1000)
