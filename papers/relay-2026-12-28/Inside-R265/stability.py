"""Coherent first-contact tests for the diamond stability estimate."""

from math import cos, sin, sqrt

import numpy as np


X = np.array([[0, 1], [1, 0]], complex)
Z = np.diag([1., -1.])


def coin(c):
    s = sqrt(1 - c*c)
    return np.array([[c, s], [s, -c]])


def turn(pauli, angle):
    return cos(angle) * np.eye(2) + 1j * sin(angle) * pauli


def random_unitary(d, rng):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return np.linalg.qr(z)[0]


def lattice(n):
    for t in range(n):
        for r in range(t + 1):
            yield r, t - r


def varying_links(T, d, angle):
    """Noncommuting rotations and independently scrambled endpoint frames."""
    rng = np.random.default_rng(26400 + d)
    g = {k: random_unitary(d, rng) for k in lattice(T + 1)}
    g[0, 0] = np.eye(d)
    axes = [random_unitary(d, rng) for _ in range(T)]
    A, B = {}, {}
    for r, l in lattice(T):
        phases = np.exp(1j * angle * l * np.linspace(-1, 1, d))
        twist = (axes[r] * phases) @ axes[r].conj().T
        A[r, l] = g[r + 1, l] @ twist @ g[r, l].conj().T
        B[r, l] = g[r, l + 1] @ g[r, l].conj().T
    return A, B


def constant_links(T, angle):
    A, B = turn(X, angle), turn(Z, angle)
    return {k: A for k in lattice(T)}, {k: B for k in lattice(T)}


def measure_links(T, A, B):
    d = len(A[0, 0])
    g = {(0, 0): np.eye(d)}
    for r, l in lattice(T):
        if l == 0:
            g[r + 1, 0] = A[r, 0] @ g[r, 0]
        g[r, l + 1] = B[r, l] @ g[r, l]
    eps = max(np.linalg.norm(B[r + 1, l] @ A[r, l] - A[r, l + 1] @ B[r, l], 2)
              for r, l in lattice(T - 1))
    for r, l in lattice(T):
        assert np.linalg.norm(A[r, l] @ g[r, l] - g[r + 1, l], 2) <= l*eps + 1e-12
        assert np.linalg.norm(B[r, l] @ g[r, l] - g[r, l + 1], 2) < 1e-12
    return g, eps


def records(T, L, d, schedule, links=None):
    """All 4d columns, with distinct output blocks for every event or survivor."""
    size = 4*d
    active = {(-L, L): np.eye(size, dtype=complex).reshape(4, d, size)}
    out = {}
    for t in range(T):
        rotation = np.kron(*map(coin, schedule(t)))
        nxt = {}
        for (x, y), data in active.items():
            r = (x + L + t) // 2
            mixed = (rotation @ data.reshape(4, -1)).reshape(data.shape)
            for j, step in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
                a, b = x + step[0], y + step[1]
                row = mixed[j]
                if links is not None:
                    row = links[j // 2][r, t - r] @ row
                if a == b:
                    assert j == 1 and (t + 1, a, b) not in out
                    out[t + 1, a, b] = row[None, ...]
                else:
                    assert a < b
                    if (a, b) not in nxt:
                        nxt[a, b] = np.zeros_like(data)
                    nxt[a, b][j] = row
        active = nxt
    out.update({(T, a, b): mat for (a, b), mat in active.items()})
    for_gram = np.vstack([mat.reshape(-1, size) for mat in out.values()])
    np.testing.assert_allclose(for_gram.conj().T @ for_gram, np.eye(size),
                               rtol=0, atol=2e-12)
    return out


def compare(T, L, d, schedule, links):
    g, eps = measure_links(T, *links)
    actual = records(T, L, d, schedule, links)
    ideal = records(T, L, d, schedule)
    assert actual.keys() == ideal.keys()
    lhs = np.zeros((4*d, 4*d), complex)
    rhs = np.zeros_like(lhs)
    raw, aligned, tags = [], [], []
    for k, ref in ideal.items():
        t, a, b = k
        r = (a + L + t) // 2
        w = r * (t - r)
        frame = g[r, t - r]
        err = (frame.conj().T @ actual[k] - ref).reshape(-1, 4*d)
        raw.append((actual[k] - ref).reshape(-1, 4*d))
        aligned.append(err)
        if a == b:
            tags.append(err)
        if w:
            lhs += err.conj().T @ err / w
            base = ref.reshape(-1, 4*d)
            rhs += w * (base.conj().T @ base)
        else:
            assert np.linalg.norm(err) < 1e-12
    assert np.linalg.eigvalsh(eps**2 * rhs - lhs)[0] >= -1e-12
    norm = lambda rows: np.linalg.norm(np.vstack(rows), 2)
    cap = min(2., eps * (T*T // 4))
    assert norm(tags) <= norm(aligned) + 1e-12 <= cap + 2e-12
    return eps, norm(raw), norm(aligned), norm(tags), cap


def free_witness(T, c):
    """The second walker factors out when L>T. Follow only the first."""
    angle = 0.5 / T**1.5
    A, B = turn(X, angle), turn(Z, angle)
    eps = 2 * sin(angle)**2
    C = coin(c)
    ideal = np.array([[1, 1j]]) / sqrt(2)
    wave = ideal[:, :, None] * np.array([1., 0.])
    count = 0.
    for t in range(T):
        moved = ideal @ C.T
        count += (t - np.arange(t + 1)) @ np.abs(moved[:, 0])**2
        ideal = np.zeros((t + 2, 2), complex)
        ideal[1:, 0] = moved[:, 0]
        ideal[:-1, 1] = moved[:, 1]
        packet = C @ wave
        wave = np.zeros((t + 2, 2, 2), complex)
        wave[1:, 0] = packet[:, 0] @ A.T
        wave[:-1, 1] = packet[:, 1] @ B.T
    for r in range(T + 1):
        frame = turn(Z, (T - r)*angle) @ turn(X, r*angle)
        wave[r] = wave[r] @ frame.conj()
    prob = np.sum(np.abs(ideal)**2, axis=1)
    r = np.arange(T + 1)
    np.testing.assert_allclose(count, prob @ (r * (T - r)) / 2, rtol=1e-11)
    projection = -np.vdot(ideal, wave[:, :, 1]).real / (eps*T*T)
    error = np.linalg.norm(wave - ideal[:, :, None] * np.array([1., 0.]))
    assert projection * eps*T*T <= error + 1e-12 <= eps * (T*T // 4) + 2e-12
    return count / T**2, projection, error / (eps*T*T)


def main():
    print("First contacts plus survivors, T=10 and L=2")
    print(" d     epsilon         raw       aligned      tags        bound")
    for d, angle in [(2, 0.), (2, .001), (3, .005), (5, .02)]:
        vals = compare(10, 2, d, lambda _: (.5, .6), varying_links(10, d, angle))
        print(f"{d:2d}  " + "  ".join(f"{x:10.7f}" for x in vals))
        if not angle:
            assert vals[1] > 1 and vals[2] < 1e-12
    print("PASS  canonical links, isometries and weighted matrix inequality")
    print("Homogeneous fixed coin, L>T and c=1/2, normalized by epsilon T^2")
    print("    T     mean/T^2    projection    norm error")
    for T in (16, 64, 256, 512):
        stats = free_witness(T, .5)
        print(f"{T:5d}    " + "    ".join(f"{x:.8f}" for x in stats))
    target = sqrt(.75) / 8
    print(f"Projection limit  {target:.8f}")
    assert max(abs(x-target) for x in stats[:2]) < 0.0005
    print("Scheduled control with one turn, T=9 and L=5")
    for angle in (.02, .002, .0002):
        vals = compare(9, 5, 2, lambda t: (0. if t == 4 else 1., 1.),
                       constant_links(9, angle))
        predicted = 2 * abs(sin(4*angle)*sin(5*angle))
        assert abs(vals[3] - predicted) < 1e-12
        print(f"angle {angle:.4f}    tag error / bound {vals[3]/vals[4]:.8f}")
    print("PASS  fixed-coin scaling and scheduled sharpness checks")


if __name__ == "__main__":
    main()
