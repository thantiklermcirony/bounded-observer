"""R330. Geometry offsets, independent local subtractions and coupled waves.
Requires NumPy only. All quantities here are synthetic and dimensionless.
"""
import numpy as np

SECTORS = ((0, 0), (1, 0), (0, 1), (1, 1))
DIFF = np.array([1., -1., -1., 1.])


def mixed(values):
    return float(DIFF @ np.asarray(values))


def spins(n, beta, J, h):
    """Exact enumeration of the 2**n spin basis states in each geometry."""
    labels = np.arange(1 << n)[:, None] >> np.arange(n)
    s = 2. * (labels & 1) - 1.
    base = -J * (s[:, 1:] * s[:, :-1]).sum(axis=1)
    energies = np.array([base - h*(a*s[:, 0]+b*s[:, -1]) for a, b in SECTORS])
    weights = np.exp(-beta * energies)
    Z = weights.sum(axis=1)
    p = weights / Z[:, None]
    U = (p * energies).sum(axis=1)
    S = -(p * np.log(p)).sum(axis=1)
    assert np.allclose(S, np.log(Z) + beta*U)
    x, y = np.tanh(beta*h), np.tanh(beta*J)
    t = x*x*y**(n-1)
    dt = 2*x*h*(1-x*x)*y**(n-1) + x*x*(n-1)*J*(1-y*y)*y**(n-2)
    assert abs(mixed(np.log(Z))-np.log1p(t)) < 1e-12
    assert abs(mixed(U)+dt/(1+t)) < 1e-12
    return energies, p, U


def switch(energies, p, i, j):
    """A matched reference vector in each sector, with real hopping."""
    d = energies.shape[1]
    a = np.r_[np.sqrt(p[i]), np.zeros(d)]
    b = np.r_[np.zeros(d), np.sqrt(p[j])]
    psi = (a + b)/np.sqrt(2)
    Y = 1j*(np.outer(b, a) - np.outer(a, b))
    K = np.diag(np.r_[energies[i], energies[j]])
    K += 0.37*(np.outer(a, b) + np.outer(b, a))
    slope = 2*np.imag(np.vdot(psi, Y @ (K @ psi)))
    w, Q = np.linalg.eigh(K)
    def response(t):
        v = Q @ (np.exp(-1j*t*w) * (Q.T @ psi))
        return np.vdot(v, Y @ v).real
    step = 1e-5
    approx = (response(step) - response(-step))/(2*step)
    assert abs(approx-slope) < 2e-8
    return slope


def waves(n, beta, coupling=1.):
    """Independent harmonic modes of a positive nearest-neighbour spring matrix."""
    off = -coupling*np.ones(n-1)
    base = 2.25*np.eye(n) + np.diag(off, 1) + np.diag(off, -1)
    U, ground = [], []
    for a, b in SECTORS:
        M = base.copy()
        M[0, 0] += 1.5*a
        M[-1, -1] += 1.5*b
        lam = np.linalg.eigvalsh(M)
        assert lam.min() > 0.
        w = np.sqrt(lam)
        ground.append(float(w.sum()/2))
        U.append(float((w/(2*np.tanh(beta*w/2))).sum()))
    return mixed(U), mixed(ground)


def main():
    beta = 1.3
    E, p, U = spins(5, beta, 1.1, .8)
    # Fit constant and two local terms to the first three geometries.
    design = np.array([[1, a, b] for a, b in SECTORS], dtype=float)
    theta = np.linalg.solve(design[:3], -U[:3])
    total = E + (design @ theta)[:, None]
    residual = (total*p).sum(axis=1)
    assert np.allclose(residual[:3], 0.)
    assert abs(residual[3] - mixed(U)) < 1e-12
    best = U - design @ np.linalg.lstsq(design, U, rcond=None)[0]
    assert np.allclose(best, DIFF*mixed(U)/4, atol=1e-12, rtol=0)
    s_left = switch(total, p, 0, 1)
    s_right = switch(total, p, 2, 3)
    assert abs(s_left-s_right-mixed(U)) < 1e-12
    # Same total under any compensated reassignment. A nonlocal shift also
    # removes the last discrepancy if it is made without compensation.
    move = np.array([.2, -.8, .9, .16])[:, None]
    assert np.allclose((E + move) + ((design @ theta)[:, None]-move), total)
    fixed = total - residual[:, None]
    assert abs(switch(fixed, p, 2, 3)) < 1e-12
    weights = np.exp(-beta*fixed)
    assert np.allclose(weights/weights.sum(axis=1, keepdims=True), p)
    print("Four spin sectors 00 10 01 11, five sites, beta=1.3")
    print("Mean energies:", " ".join(f"{v:.9f}" for v in U))
    print(f"Fourth residual after fitting three: {residual[3]:.9f}")
    print(f"Minimum worst residual fitting all four: {max(abs(best)):.9f}")
    print(f"Difference of switch slopes: {s_left-s_right:.9f}")
    print("Sites  spin mixed      wave mixed       wave ground mixed")
    for n in (2, 3, 4, 6, 8, 10):
        d = mixed(spins(n, beta, 1.1, .8)[2])
        w, g = waves(n, 5.)
        assert d < 0 and w < 0 and g < 0
        assert max(map(abs, waves(n, 5., 0.))) < 1e-12
        print(f"{n:5d}  {d: .7e}  {w: .7e}  {g: .7e}")
    print("Wave beta=5. Disconnected wave controls vanish to 1e-12.")
    print("Synthetic checks only. The signs at arbitrary distances are proved on paper.")


if __name__ == "__main__":
    main()
