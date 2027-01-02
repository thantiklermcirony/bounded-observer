"""R572. Direct 3D angle derivatives, inertia and the long-wave coefficient.

Run with Python 3 and NumPy, assertions enabled. Independent of the main code.
The numerical tolerances are for the three fixed, well-conditioned meshes below.
"""

from itertools import combinations, permutations, product
import numpy as np


EDGES = list(combinations(range(4), 2))


def tetra_matrix(x):
    """Map squared edge increments to minus the angular change / (2 length)."""
    q = np.zeros((6, 4, 4))
    for j, (a, b) in enumerate(EDGES):
        q[j, a, b] = q[j, b, a] = 1
    dg = (q[:, 1:, :1] + q[:, :1, 1:] - q[:, 1:, 1:]) / 2
    inv = np.linalg.inv(x[1:] - x[0])
    du = inv @ dg @ inv.T
    h = np.zeros((6, 6))
    for j, (a, b) in enumerate(EDGES):
        length = np.linalg.norm(x[b] - x[a])
        t = (x[b] - x[a]) / length
        rays = x[[c for c in range(4) if c not in (a, b)]] - x[a]
        rays -= np.outer(rays @ t, t)
        m, n = rays / np.linalg.norm(rays, axis=1)[:, None]
        c = m @ n
        dc = m @ du @ n - c * (m @ du @ m + n @ du @ n) / 2
        h[j] = dc / (2 * length * np.sqrt(1 - c * c))
    assert np.max(np.abs(h - h.T)) < 2e-13
    return h


class Mesh:
    """Kuhn cubes in a lattice with optional periodic vertex jitter."""

    def __init__(self, L, lattice, jitter=0.0):
        self.N = L ** 3
        self.volume = self.N * np.linalg.det(lattice)
        rng = np.random.default_rng(572)
        offsets = jitter * rng.uniform(-1, 1, (L, L, L, 3))
        edges = {}
        self.blocks = []
        points = []
        for base in product(range(L), repeat=3):
            for order in permutations(range(3)):
                steps = np.eye(3, dtype=int)[list(order)]
                p = base + np.vstack([np.zeros(3, int), np.cumsum(steps, axis=0)])
                origin = p % L
                shift = (p - origin) @ lattice
                x = p @ lattice + offsets[tuple(origin.T)]
                # Relative perturbation with Lipschitz constant < 1 gives a tiling.
                linear = np.linalg.solve((p[1:] - p[0]) @ lattice, x[1:] - x[0])
                assert np.linalg.norm(linear - np.eye(3), 2) < 0.9
                ix = []
                for i, j in EDGES:
                    key = tuple(origin[i]) + tuple(p[j] - p[i])
                    if key not in edges:
                        edges[key] = len(edges)
                        points.append((x[i] - shift[i], x[j] - x[i]))
                    ix.append(edges[key])
                self.blocks.append((ix, shift[[i for i, _ in EDGES]], tetra_matrix(x)))
        self.E = len(edges)
        self.x, self.r = np.array(points).transpose(1, 0, 2)

    def K(self, k):
        K = np.zeros((self.E, self.E), complex)
        for ix, shift, h in self.blocks:
            z = np.exp(1j * (shift @ k))
            K[np.ix_(ix, ix)] += z.conj()[:, None] * h * z
        assert np.max(np.abs(K - K.T.conj())) < 2e-12
        return K

    def I(self, k, tensors):
        """Integrate plane waves along each edge exactly."""
        phase = np.exp(1j * ((self.x + self.r / 2) @ k))
        factor = phase * np.sinc((self.r @ k) / (2 * np.pi))
        return factor[:, None] * np.einsum("ei,aij,ej->ea", self.r, tensors, self.r)


def inertia(K):
    vals = np.linalg.eigvalsh(K)
    tol = 1e-9
    assert np.all((np.abs(vals) < 1e-12) | (np.abs(vals) > 1e-7))
    return tuple(int(x) for x in (sum(vals > tol), sum(abs(vals) <= tol), sum(vals < -tol)))


def verify(name, mesh):
    n, e = mesh.N, mesh.E
    K0 = mesh.K(np.zeros(3))
    first = inertia(K0)
    assert first == (n - 1, 3 * n + 3, e - 4 * n - 2)
    for k in np.random.default_rng(2003).uniform(-1, 1, (12, 3)):
        other = inertia(mesh.K(k))
        assert other == (n, 3 * n, e - 4 * n)
    print(f"{name}  N={n}  E={e}  (+,0,-) periodic={first}, 12 twists={other}")

    # Orthonormal transverse trace, traceless diagonal and traceless off-diagonal.
    nu = np.array([2.0, -1.0, 3.0]) / np.sqrt(14)
    u = np.array([1.0, 2.0, 0.0]) / np.sqrt(5)
    v = np.cross(nu, u)
    a, b, c = np.outer(u, u), np.outer(v, v), np.outer(u, v)
    tensors = np.array([a + b, a - b, c + c.T]) / np.sqrt(2)
    sign = np.diag([1, -1, -1])
    vals, Q = np.linalg.eigh(K0)
    V = Q[:, abs(vals) > 1e-9]
    for tau in (0.1, 0.01, 0.001):
        k = tau * nu
        U = mesh.I(k, tensors)
        K = mesh.K(k)
        H = U.T.conj() @ K @ U
        B = V.T.conj() @ K @ U
        R = B.T.conj() @ np.linalg.solve(V.T.conj() @ K @ V, B)
        scale = 4 / (mesh.volume * tau**2)
        err = np.linalg.norm(scale * H - sign, 2)
        err_s = np.linalg.norm(scale * (H - R) - sign, 2)
        assert err < 1.1 * tau and err_s < 1.1 * tau
        assert np.linalg.norm(B, 2) < 20 * tau**2
        assert np.linalg.norm(R, 2) < 20 * tau**4
        print(f"  tau={tau:5.3f}  normalized error={err:.3e}  after elimination={err_s:.3e}")


if __name__ == "__main__":
    symmetric = np.linalg.cholesky(np.eye(3) - np.ones((3, 3)) / 4)
    shear = np.array([[1, 0, 0], [0.4, 1, 0], [-0.15, 0.2, 1]])
    # The shear makes one diagonal of a unit face non-Delaunay.
    # The fourth point is strictly inside every sphere through 0, a, a+b.
    assert shear[0] @ shear[1] > 0
    verify("symmetric", Mesh(1, symmetric))
    verify("sheared", Mesh(1, shear))
    verify("jittered", Mesh(2, shear, 0.055))
    print("All checks passed.")
