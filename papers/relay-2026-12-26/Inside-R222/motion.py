"""R222. Numerical checks of algebra and limiting contrasts in Motion.md.
Run with Python 3 and NumPy. No input data or file writes.
"""
from itertools import combinations, combinations_with_replacement
import numpy as np


def triad(x, y, theta=0.0):
    t = (theta + 2 * np.pi * np.arange(3) / 3)[:, None]
    return np.cos(t) * x + np.sin(t) * y


def angular():
    axes = np.eye(3)
    tests = [triad(x, y, t) for x, y in combinations(axes, 2)
             for t in (0, np.pi / 6)]
    tests.append(triad(axes[0], (axes[1] + axes[2]) / np.sqrt(2)))
    cols = list(combinations_with_replacement(range(3), 3))
    design = np.array([[np.prod(k[:, col], axis=1).sum() for col in cols]
                       for k in tests])
    kernel = np.array([[sum(tuple(sorted((i, j, j))) == col for j in range(3))
                        for i in range(3)] for col in cols])
    assert design.shape == (7, 10) and np.linalg.matrix_rank(design) == 7
    assert np.linalg.matrix_rank(kernel) == 3
    assert np.max(np.abs(design @ kernel)) < 2e-14
    assert abs(design[-1, cols.index((0, 1, 2))] + 3 / 8) < 1e-14
    print("Angular design: 7 independent constraints, kernel Q times linear.")


def odd_remainder(h, mass):
    # sqrt(mass^2+|p+h|^2) minus its reflected value and the linear term,
    # p = first basis vector. Rationalize both differences for small h.
    h2, a = (h*h).sum(axis=-1), h[..., 0]
    f2 = mass**2 + 1
    f = np.sqrt(f2)
    plus, minus = np.sqrt(f2 + h2 + 2*a), np.sqrt(f2 + h2 - 2*a)
    s = plus + minus
    excess = 2*(h2 + (2*f2*h2 + h2*h2 - 4*a*a)/(plus*minus+f2))/(s+2*f)
    return -2*a*excess/(s*f)


def triple(extra):
    # E(p) = sqrt(1+|p|^2) + extra*sqrt(4+p_1^2). Centre p=(1,0,0).
    a11 = 2**(-1.5) + extra*4*5**(-1.5)
    a22 = 2**(-0.5)
    c111 = -3*2**(-2.5) - extra*12*5**(-2.5)
    c122 = -2**(-1.5)
    d = 0.75*(c111/a11**1.5 - 3*c122/(np.sqrt(a11)*a22))
    assert (abs(d) > 0.1) == bool(extra)
    k = triad(np.eye(3)[0]/np.sqrt(a11), np.eye(3)[1]/np.sqrt(a22))
    n = 32768
    u = 1 + (np.arange(n)+0.5)/n
    print(f"Triple extra={extra}: D={d:.9f}")
    for delta in [1e-2, 1e-4, 1e-6]:
        h = delta*u[:, None, None]*k
        phase = delta**(-3.5)*(odd_remainder(h, 1) +
                                extra*odd_remainder(h[..., :1], 2)).sum(axis=1)
        leading = delta**(-0.5)*d*u**3/3
        # The central rays z=0 have an O(delta^5) energy remainder.
        assert np.max(abs(phase-leading)) < 100*delta**1.5 + 1e-10
        contrast = abs(np.mean(np.exp(1j*phase)))
        print(f"  delta={delta:g} central-ray contrast={contrast:.9f}")
    assert contrast < 0.01 if extra else contrast > 0.999999


def measure(velocity, mass, drift, g):
    w = velocity - drift
    b = np.linalg.solve(g, w)
    tau = np.sqrt(1 - w @ b)
    assert tau > 0
    p = mass*b/tau
    energy = np.sqrt(mass**2 + p @ g @ p)
    assert np.linalg.norm(g @ p/energy - w) < 1e-13
    assert abs((energy - w @ p)/mass - tau) < 1e-13
    return (g - np.outer(w, w))/energy


def reconstruct(a0, samples):
    def h(u, a):
        n = np.cross(u, np.eye(3)[np.argmin(np.abs(u))])
        t = (n @ a @ n)/(n @ a0 @ n)
        diff = a/t - a0
        b = u/(u @ u)
        return diff @ b - 0.5*(b @ diff @ b)*u
    (v, av), (w, aw) = samples
    hv, hw = h(v, av), h(w, aw)
    lam = ((w-v) @ (w-v))/(2*(w-v) @ (hv-hw))
    drift = lam*hv + v/2
    g = lam*a0 + np.outer(drift, drift)
    mass = lam*np.sqrt(1-drift @ np.linalg.solve(g, drift))
    return drift, g, mass


def reconstruction_test():
    rng = np.random.default_rng(222)
    for index in range(64):
        mat = rng.standard_normal((3, 3))
        g = np.eye(3) + mat @ mat.T
        drift = rng.uniform(-0.1, 0.1, 3)
        mass = rng.uniform(0.2, 4)
        v, w = rng.uniform(-0.3, 0.3, (2, 3))
        if index % 2:
            w = -v
        a0 = measure(np.zeros(3), mass, drift, g)
        samples = [(u, measure(u, mass, drift, g)) for u in (v, w)]
        recovered = reconstruct(a0, samples)
        for known, got in zip((drift, g, mass), recovered):
            assert np.linalg.norm(known-got) < 1e-9
    print("Reconstructed drift, G and mass from 64 Hessian triples.")


def comparison():
    identity, zero = np.eye(3), np.zeros(3)
    v = np.array([0.4, 0., 0.])
    s = 2.
    alpha = (1-s)*v/2
    g = s*identity + np.outer(alpha, alpha)
    for i, u in enumerate((zero, v, -v)):
        a = measure(u, 1, zero, identity)
        assert np.linalg.norm(a - 2*measure(u, 2, zero, identity)) < 1e-13
        b = measure(u, 2, alpha, g)
        r2 = np.sum(a*b)/np.sum(b*b)
        diff = a - r2*b
        error = np.linalg.norm(diff)
        if i == 0:
            fixed = r2
        if i < 2:
            assert abs(r2-fixed) < 1e-13 and error < 1e-13
        else:
            assert error > 0.1
        # Quadratic phase only, independent unit Gaussian offsets and T*delta^2=100.
        contrast = np.prod(1+4*100**2*np.linalg.eigvalsh(diff)**2)**(-0.5)
        print(f"Pair v={u[0]:+.1f} r^2={r2:.9f} residual={error:.9f}"
              f" Gaussian quadratic contrast={contrast:.9g}")


if __name__ == "__main__":
    angular()
    triple(0)
    triple(1)
    comparison()
    reconstruction_test()
    print("Motion checks passed.")
