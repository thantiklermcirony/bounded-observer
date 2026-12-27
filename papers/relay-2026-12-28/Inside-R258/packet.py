"""One-marker phase, local Fourier tails and a separate hopping check.

All phase identities use integers. Fourier weights and eigenvalues use NumPy.
Run with Python -B and NumPy, alongside cochain.py.
"""
from itertools import product
import numpy as np
from cochain import boundary, direct_charge, gate, shear, shift, torus, triangulation

LAYERS = ((-1, 3),) * 3 + ((3, 3),)


def labels(y, j, n):
    last = list(y)
    if j is not None:
        last[j] = (y[j] + n // 2) % n
    return (tuple(y),) * 3 + (tuple(last),)


def full(space, y, theta, j, n):
    """Full independent charge from the output labels and gate on the input."""
    u = labels(y, j, n)
    s = shear(u, theta, LAYERS, n)
    x = s[0]
    assert s == labels(x, j, n)
    charge = direct_charge(space, s, LAYERS, n)
    assert charge % 3 == 0
    q = charge // 3
    local, f, _ = gate(space, u, theta, LAYERS, n)
    assert sum(local) == charge
    if j is None:
        assert q == f == 0 and not any(local)
        return 0, 0
    assert all(not val or j in cell for val, (cell, _) in zip(local, space[0]))
    return q, (x[j] * (q - 1) - f) % n


def star(space, j):
    cells = [(tet, eps) for tet, eps in space[0] if j in tet]
    return cells, {i for tet, _ in cells for i in tet}


def local_phase(cells, y, theta, j, n):
    """Vectorized D/3 restricted to the star, tested against full().

    The three identical layers combine into minus the unmarked contribution.
    The last layer supplies the marked contribution. Input labels can be
    arrays with broadcast dimensions for simultaneous evaluation.
    """
    cache = {}

    def edge(a, b):
        if (a, b) not in cache:
            z = theta[b] - theta[a]
            t = y[b] - y[a] + 3 * z
            marked = t + ((b == j) - (a == j)) * (n // 2)
            # The marked input lift is reduced before applying the shear.
            if a == j:
                marked = marked + n * ((y[a] + n // 2) // n)
            if b == j:
                marked = marked - n * ((y[b] + n // 2) // n)
            cache[a, b] = tuple((2 * v + n) // (2 * n) for v in (z, t, marked))
        return cache[a, b]

    def curl(a, b, c, layer):
        return edge(a, b)[layer] - edge(a, c)[layer] + edge(b, c)[layer]

    q, f = 0, 0
    for (a, b, c, d), eps in cells:
        t0, base, changed = edge(a, b)
        delta = (changed - 3 * t0) * curl(b, c, d, 2)
        delta = delta - (base - 3 * t0) * curl(b, c, d, 1)
        delta = delta + 3 * curl(a, b, c, 0) * (edge(c, d)[2] - edge(c, d)[1])
        q = q + eps * delta
        f = f + 3 * eps * theta[a] * delta
    xj = (y[j] + 3 * theta[j]) % n
    return q, (xj * (q - 1) - f) % n


def one_axis(space, rng):
    j, samples = 13, 64
    cells, near = star(space, j)
    assert 0 < len(near) < space[2]
    print(f"T3 marker {j}, {len(cells)} tetrahedra, {len(near)} of {space[2]} vertices in star")
    print("One-axis conditional mean squared Fourier tails, 64 frozen samples per size")
    print("N  r=3        r=6        r=12       max(r=6)   nonzero_q  nonzero_phase")
    # Round common random fractions down to compare similar frozen labels.
    draws = rng.random((2, space[2], samples, 1))
    sizes = (32, 63, 128, 255, 1024)
    for n in sizes:
        y, theta = (draws * n).astype(np.int64)
        for row in range(samples):
            base, angles = y[:, row, 0].tolist(), theta[:, row, 0].tolist()
            q0, e0 = full(space, base, angles, j, n)
            assert full(space, base, angles, None, n) == (0, 0)
            b = int(rng.integers(1, n))
            qb, eb = full(space, base, shift(angles, b, n), j, n)
            assert qb == q0 and (eb - e0 + 3 * b) % n == 0
            other_y = [x if i in near else (x + 1) % n for i, x in enumerate(base)]
            other_t = [x if i in near else (x + i + 1) % n for i, x in enumerate(angles)]
            assert full(space, other_y, other_t, j, n) == (q0, e0)
            assert local_phase(cells, base, angles, j, n) == (q0, e0)
        axes = list(theta)
        axes[j] = np.arange(n)[None, :]
        q, exponent = local_phase(cells, y, axes, j, n)
        assert np.any((q != 0) & (exponent != 0))
        # Check the vectorized sweep against the output-label oracle at every
        # marker angle in one sample, not just its initial value.
        for t in range(n):
            frozen = theta[:, 0, 0].tolist()
            frozen[j] = t
            assert full(space, y[:, 0, 0].tolist(), frozen, j, n) == (q[0, t], exponent[0, t])
        # |p> has wave function zeta^(-p theta). A ket shift has eigenvalue zeta^p.
        power = abs(np.fft.ifft(np.exp((2j * np.pi / n) * exponent), axis=-1)) ** 2
        assert np.max(abs(power.sum(axis=1) - 1)) < 2e-13
        p = np.arange(n)
        dist = np.minimum(p, n - p)
        tails = [power[:, dist > r].sum(axis=1) for r in (3, 6, 12)]
        print(f"{n:3d}", *(f"{t.mean():.8f}" for t in tails), f"{tails[1].max():.8f}",
              int(np.count_nonzero(q)), int(np.count_nonzero(exponent)))
        if n == sizes[-1]:
            print("N=1024 larger bands, (r, mean tail)",
                  [(r, round(float(power[:, dist > r].sum(axis=1).mean()), 8))
                   for r in (24, 48, 96, 192, 384)])
    print(len(sizes) * samples, "full shifts, vacuum and off-star checks passed. All marker-angle oracle sweeps passed.")


def joint(rng):
    """Full Fourier transform on all five clocks for sampled matter labels."""
    space = triangulation(boundary())
    j = 2
    cells, _ = star(space, j)
    for n in (7, 9):
        grid = list(np.ogrid[tuple(slice(n) for _ in range(space[2]))])
        charge = sum(grid) % n
        outside = np.maximum.reduce(np.broadcast_arrays(*[np.minimum(x, n - x) for x in grid])) > 2
        tails = []
        for _ in range(8):
            y = rng.integers(n, size=space[2]).tolist()
            q, exponent = local_phase(cells, y, grid, j, n)
            angles = tuple(rng.integers(n, size=space[2]).tolist())
            assert full(space, y, angles, j, n) == (q[angles], exponent[angles])
            assert np.all((np.roll(exponent, -1, axis=tuple(range(5))) - exponent + 3) % n == 0)
            power = abs(np.fft.ifftn(np.exp((2j * np.pi / n) * exponent))) ** 2
            assert abs(power.sum() - 1) < 2e-13 and power[charge != 3].sum() < 1e-25
            tails.append(power[outside].sum())
        print(f"S3 N={n} total Fourier charge 3 mod N, mean joint tail r=2 over 8 y = {np.mean(tails):.8f}")


def hopping(space):
    """Chosen graph Laplacian on the hard-core one-marker basis, no gap inference."""
    _, edges, size = space
    assert size == 27
    lap = np.zeros((size, size), dtype=np.int64)
    for i, j in edges:
        lap[i, i] += 1
        lap[j, j] += 1
        lap[i, j] -= 1
        lap[j, i] -= 1
    directions = [v for v in product(range(2), repeat=3) if any(v)]
    sites = list(product(range(3), repeat=3))
    # Every displacement pair contributes 2-2*cos(2 pi k.v / 3), exactly 0 or 3.
    expected = [3 * sum(bool(sum(a * b for a, b in zip(k, v)) % 3) for v in directions)
                for k in sites]
    assert np.max(abs(np.linalg.eigvalsh(lap) - sorted(expected))) < 1e-12
    # Exact eigenvector test in Z[w]/(1+w+w^2), storing coefficients of 1,w.
    roots = np.array([[1, 0], [0, 1], [-1, -1]], dtype=np.int64)
    waves = roots[(np.array(sites) @ np.array(sites).T) % 3]
    for part in (0, 1):
        assert np.array_equal(lap @ waves[:, :, part], waves[:, :, part] * expected)
    print("T3 chosen one-marker Laplacian, (energy, multiplicity)",
          [(e, expected.count(e)) for e in sorted(set(expected))])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    random = np.random.default_rng(258)
    periodic = triangulation(torus())
    one_axis(periodic, random)
    joint(random)
    hopping(periodic)
