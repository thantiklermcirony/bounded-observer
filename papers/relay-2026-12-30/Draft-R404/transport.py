"""Transport.md. Synthetic checks. Python 3.11 and NumPy, assertions enabled."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial, pi, prod, sqrt

import numpy as np


# One orientation from each pair of opposite steps.
STEPS = [(s, (0, 6, 4, 6)[sum(s)]) for s in product(range(2), repeat=3) if any(s)]


def incidence(lengths):
    """Enumerate all tetrahedra without the step-weight formula."""
    edges, faces, vertices = Counter(), Counter(), Counter()
    for base in product(*(range(l) for l in lengths)):
        for perm in permutations(range(3)):
            chain = [base]
            for i in perm:
                point = list(chain[-1])
                point[i] = (point[i] + 1) % lengths[i]
                chain.append(tuple(point))
            vertices.update(chain)
            edges.update(combinations(sorted(chain), 2))
            faces.update(combinations(sorted(chain), 3))
    b = prod(lengths)
    assert len(vertices) == b and set(vertices.values()) == {24}
    assert len(faces) == 12*b and set(faces.values()) == {2}
    assert len(edges) == 7*b
    c = np.zeros((len(edges), b))
    for i, ((a, z), count) in enumerate(edges.items()):
        step = tuple((u-v) % l for u, v, l in zip(z, a, lengths))
        if step not in dict(STEPS):
            step = tuple((-s) % l for s, l in zip(step, lengths))
        assert count == dict(STEPS)[step]
        c[i, np.ravel_multi_index(a, lengths)] = sqrt(count/72)
        c[i, np.ravel_multi_index(z, lengths)] = -sqrt(count/72)
    np.testing.assert_allclose(np.diag(c.T @ c), 1., atol=1e-13)
    np.testing.assert_allclose(np.linalg.eigvalsh(c.T @ c),
                               np.sort(spectrum(lengths).ravel()), atol=1e-12)


def spectrum(lengths):
    """Fourier eigenvalues of C* C on a periodic quotient."""
    grid = np.ogrid[tuple(slice(l) for l in lengths)]
    angles = [pi * k / l for k, l in zip(grid, lengths)]
    result = np.zeros(lengths)
    for step, n in STEPS:
        phase = sum(u for s, u in zip(step, angles) if s)
        result += (n/18)*np.sin(phase)**2
    return result


def walks(lengths, h):
    """Exact integer return numerators, denominator 72**j."""
    origin = (0, 0, 0)
    current = {origin: 1}
    result = []
    for _ in range(h):
        counts = Counter()
        for v, weight in current.items():
            for s, n in STEPS:
                for sign in (-1, 1):
                    w = tuple((x + sign*y) % l for x, y, l in zip(v, s, lengths))
                    counts[w] += weight*n
        current = counts
        result.append(counts[origin])
    return result


def pair(L, h):
    assert L % h == 0 and 4 <= h < L
    return (L, L, L), (h, L, L*L//h)


def coherent(lengths, waits, gates):
    """Single excitation plus stationary arm and coherent two-level memory."""
    grid = np.ogrid[tuple(slice(l) for l in lengths)]
    symbol = np.empty((7, *lengths, 1), complex)
    for i, (s, n) in enumerate(STEPS):
        angle = 2*pi*sum(k/l for a, k, l in zip(s, grid, lengths) if a)
        symbol[i, ..., 0] = sqrt(n/72)*(1-np.exp(1j*angle))
    omega = np.sqrt(np.sum(abs(symbol)**2, axis=0))
    np.testing.assert_allclose(omega[..., 0]**2, spectrum(lengths), atol=1e-13)
    psi = np.zeros((8, *lengths, 2), complex)
    root = (0, 0, 0, 0)
    ref = np.array([1., 0.], complex)
    for i, gate in enumerate(gates):
        both = gate @ np.r_[psi[root], ref]
        psi[root], ref = both[:2], both[2:]
        if i == len(waits):
            break
        time = waits[i]
        # Exact exponential of the incidence block in each Fourier mode.
        z = np.fft.fftn(psi, axes=(1, 2, 3), norm="ortho")
        v = z[0].copy()
        dot = np.sum(symbol.conj()*z[1:], axis=0)
        sine = time*np.sinc(time*omega/pi)
        second = -.5*time**2*np.sinc(time*omega/(2*pi))**2
        z[0] = np.cos(time*omega)*v - 1j*sine*dot
        z[1:] += symbol * (second*dot - 1j*sine*v)
        psi = np.fft.ifftn(z, axes=(1, 2, 3), norm="ortho")
    state = np.vstack((psi.reshape(-1, 2), ref))
    rho = state.T @ state.conj()
    np.testing.assert_allclose(np.trace(rho), 1., atol=1e-12)
    return rho


def check_coherence():
    rng = np.random.default_rng(40416)
    a, b = pair(8, 4)
    ratios = []
    for duration in (.25, .5, 1.):
        for _ in range(5):
            waits = duration*rng.dirichlet(np.ones(4))
            gates = [np.linalg.qr(rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4)))[0]
                     for _ in range(5)]
            delta = coherent(a, waits, gates)-coherent(b, waits, gates)
            distance = abs(np.linalg.eigvalsh(delta)).sum()/2
            x = 2*sqrt(2)*duration
            tail = sum(x**n/factorial(n) for n in range(8, 80))
            assert distance <= tail+1e-13
            ratios.append(distance/tail)
    assert max(ratios) > 1e-9
    print("15 coherent root protocols passed the short-time bound.")


def kernel(lam, M):
    r = 1-1/M
    return (1+4*r*M*M*np.sin(np.sqrt(lam)/2)**2)**-2


def check_stopping():
    for M in (24, 48, 600):
        r = 1-1/M
        a = (1-r)/(1+r)
        c = (1+r*r)/(1-r*r)
        w0, w1, w2 = a*a*c, 2*r*a*a*c*M, 2*r*a*a*M*M
        np.testing.assert_allclose(w0+w1+w2, 1., atol=1e-12)
        t = np.arange(1, 50*M+1)
        prob = r**(t-1)*(w1/M+w2*t/M**2)
        np.testing.assert_allclose(w0+prob.sum(), 1., atol=1e-12)
        assert np.dot(t, prob) <= 2*M
        for lam in (0., 1e-7, 1e-4, .03, .99, 1.99):
            direct = w0+np.dot(prob, np.cos(t*sqrt(lam)))
            np.testing.assert_allclose(direct, kernel(lam, M), atol=1e-12, rtol=1e-12)
    print("18 direct stopping-time transforms agree with the squared filter.")


def compare(L, h, exact=True):
    results = []
    for lengths in pair(L, h):
        lam = spectrum(lengths).ravel()
        assert lam[0] == 0. and np.all((lam >= 0.) & (lam <= 2.))
        gap = lam[1:].min()
        ref = 2*np.sin(pi/max(lengths))**2
        assert ref/6-1e-14 <= gap <= (5/9)*ref+1e-14
        S = kernel(lam[1:], 6*L).sum()
        row = walks(lengths, h) if exact else []
        if row:
            for j, val in enumerate(row, 1):
                np.testing.assert_allclose(np.mean((1-lam)**j), val/(72**j), atol=1e-13)
        results.append((gap, S, row))
    (g1, s1, w1), (g2, s2, w2) = results
    if exact:
        assert w1[:-1] == w2[:-1] and w2[-1]-w1[-1] == 2*6**h
    if L == 10:
        print("Return numerators for L=10, h=5:", w1, w2)
    if L >= 24*h:
        assert s1 < .15
        assert s2 >= 2*(36/61)**2 and s2-s1 > .5
    print(f"L={L:3d} h={h:2d} gaps {g1:.9g}, {g2:.9g}, B x score difference {s2-s1:.8f}")


if __name__ == "__main__":
    for model in ((4, 4, 4), (4, 5, 6)):
        incidence(model)
    print("Two explicit tetrahedral incidence matrices match the Fourier spectra.")
    check_coherence()
    check_stopping()
    for L, h in ((8, 4), (10, 5), (12, 6), (21, 7), (16, 8), (27, 9)):
        compare(L, h)
    for L, h in ((96, 4), (120, 5), (128, 4)):
        compare(L, h, exact=False)
    print("All checks passed. Synthetic finite systems only.")
