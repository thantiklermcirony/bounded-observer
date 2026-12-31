"""Finite checks of Kraus.md. Run python -B kraus.py with NumPy only.

Reference probes are lower bounds on the diamond norm. The analytic argument,
rather than sample maximization, supplies the upper bound.
"""
import numpy as np

I = np.eye(4, dtype=complex)
OMEGA = np.exp(2j * np.pi / 3)
RNG = np.random.default_rng(520)
TOL = 3.e-9


def close(x, y):
    np.testing.assert_allclose(x, y, atol=TOL, rtol=TOL)


def adj(x):
    return x.conj().T


def gaussian(shape):
    return RNG.normal(size=shape) + 1j * RNG.normal(size=shape)


def haar():
    return np.linalg.qr(gaussian((4, 4)))[0]


def score(m):
    return np.trace(m).real / 16


def rep(ks):
    return sum(np.kron(k, k.conj()) for k in ks)


def F(t):
    # Equivalent to 2 sin(arccos(2 sqrt(1-t^2)-1)/3) near zero.
    return 2 * np.sin(2 * np.arcsin(t / np.sqrt(1 + np.sqrt(1 - t*t))) / 3)


def hs0_sq(x):
    y = x - np.trace(x) / 4 * I
    return np.vdot(y, y).real / 4


def canonical(ks):
    # Thin SVD of the vectorized Kraus family diagonalizes the Choi matrix.
    left, s, _ = np.linalg.svd(np.stack([k.ravel() for k in ks], axis=1),
                               full_matrices=False)
    return [(col * val).reshape(4, 4) for col, val in zip(left.T, s)]


def round_cube(u):
    # Diagonalize a Hermitian function of U, trying another phase if needed.
    for phase in (0., .237, 1.017):
        w = np.exp(1j * phase) * u
        b = np.linalg.eigh(w + adj(w))[1]
        lamb = np.diag(adj(b) @ u @ b)
        if np.linalg.norm(u - (b * lamb) @ adj(b)) < 1.e-10:
            break
    close(u, (b * lamb) @ adj(b))
    z = lamb**3
    phi = np.angle(z * np.conj(z.sum()))
    assert np.max(abs(phi)) < np.pi / 2
    step = (phi - (phi.min() + phi.max()) / 2) / 3
    g = (b * (lamb * np.exp(-1j * step))) @ adj(b)
    close(adj(g) @ g, I)
    close(hs0_sq(g @ g @ g), 0.)
    return g, 2 * np.sin((step.max() - step.min()) / 2)


def probes(ks, g, samples):
    # The normalized vectorization of a 4 by 4 array is a pure joint input.
    values = []
    for a in [I] + [gaussian((4, 4)) for _ in range(samples)]:
        a = a / np.linalg.norm(a)
        vecs = np.stack([(k @ a).ravel() for k in ks], axis=1)
        psi = (g @ a).ravel()
        diff = vecs @ adj(vecs) - np.outer(psi, psi.conj())
        values.append(abs(np.linalg.eigvalsh(diff)).sum())
    return max(values)


def audit(ks):
    m = rep(ks)
    close(sum(adj(k) @ k for k in ks), I)
    cube = m @ m @ m
    eps = max(0., 1 - score(cube))
    assert eps <= 1/64 + TOL
    ck = canonical(ks)
    close(rep(ck), m)
    k = ck[0]
    u1, singular, v1 = np.linalg.svd(k)
    u = u1 @ v1
    h = max(0., 4 - np.vdot(k, k).real)
    x = 1 - np.sqrt(1 - h)
    assert h <= 4 * eps + TOL
    assert 1 - min(singular) <= x + TOL
    a = np.sqrt(hs0_sq(u @ u @ u))
    lead = hs0_sq(k @ k @ k)
    single = sum(hs0_sq(t @ k @ k) + hs0_sq(k @ t @ k) + hs0_sq(k @ k @ t)
                 for t in ck[1:])
    assert lead + single <= eps + TOL
    assert lead + TOL >= a*a*(1 - 6*x) - a*(3*x*x + x**3)
    assert single + TOL >= .75*h*((1-h)**2 - (a+1.5*x)**2)
    assert eps + TOL >= a*a + .625*h
    g, coherent = round_cube(u)
    assert coherent <= F(a) + TOL
    certificate = F(np.sqrt(eps))
    assert 2*h + F(a) <= certificate + 3.e-7
    assert probes(ks, u, 3) <= 2*h + TOL
    assert probes(ks, g, 5) <= 2*h + coherent + TOL
    rg = score(rep([g]))
    assert min(abs(rg - y) for y in [1., 7/16, 1/4, 1/16]) < TOL
    assert abs(score(m) - rg) <= certificate / 2 + TOL
    if abs(score(m) - .25) + certificate / 2 < 3/16 - TOL:
        close(rg, .25)
    return .8*eps, certificate, rg, 2*h + coherent


def sharp(eps, balanced):
    half_angle = np.arccos(2 * np.sqrt(1 - eps) - 1)
    q = np.exp(1j * half_angle / 3)
    z = OMEGA if balanced else 1.
    g = np.diag([1., 1., z, z])
    u = np.diag([q, np.conj(q), z, z])
    delta, bound, rg, route = audit([u])
    close(delta, .8*eps)
    close(rg, .25 if balanced else 1.)
    close(route, bound)
    psi = np.array([1, 1, 0, 0]) / np.sqrt(2.)
    rho = np.outer(psi, psi)
    actual = np.abs(np.linalg.eigvalsh(u @ rho @ adj(u) - g @ rho @ adj(g))).sum()
    close(actual, bound)
    return delta, bound


def damping(rate):
    k = I.copy()
    k[3, 3] = np.sqrt(1 - rate)
    jump = np.zeros_like(I)
    jump[0, 3] = np.sqrt(rate)
    return [k, jump]


def main():
    print("Coherent equality examples, scalar and balanced rounded clocks")
    print("1-s(M^3)     diamond bound attained")
    for eps in [1.e-6, 1.e-4, .00125, .0125, 1/64]:
        delta, bound = sharp(eps, False)
        close(sharp(eps, True), (delta, bound))
        print(f"{delta:.8f}   {bound:.8f}")
    for rate in [.0001, .001, .01]:
        delta, bound, _, route = audit(damping(rate))
        close(route, 2 * rate)
        print(f"damping={rate:.4f}  1-s={delta:.8f}  upper={bound:.8f}  polar={route:.8f}")
    counts = {1.: 0, 7/16: 0, .25: 0, 1/16: 0}
    for roots in ([0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 1], [0, 0, 1, 2]):
        for _ in range(64):
            v = haar()
            phases = RNG.uniform(-.02, .02, 4)
            u = (v * (OMEGA**np.array(roots) * np.exp(1j * phases))) @ adj(v)
            env = np.linalg.qr(gaussian((12, 4)))[0].reshape(3, 4, 4)
            rate = RNG.uniform(.00001, .003)
            ks = [np.sqrt(1-rate)*u] + [np.sqrt(rate)*k for k in env]
            _, _, rg, _ = audit(ks)
            key = min(counts, key=lambda x: abs(x-rg))
            counts[key] += 1
    for y, n in counts.items():
        assert n == 64
        print(f"rounded r={y:.4f}   {n} random CPTP cases passed")
    # A full return need not identify the balanced class.
    close(audit([I])[2], 1.)
    # Small single-step return error alone need not give a cube.
    reflection = np.diag([1., 1., 1., -1.])
    m = rep([reflection])
    close(score(m), .25)
    close(score(m @ m @ m), .25)
    print("Identity and reflection controls passed")
    print("Reference probes are lower bounds only")


if __name__ == "__main__":
    main()
