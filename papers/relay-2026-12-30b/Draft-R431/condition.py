"""R431. Five incident axes and a shared hidden tensor. Python 3.11, NumPy."""
from fractions import Fraction
from itertools import combinations
import numpy as np


def exact_rank(rows):
    a = [[Fraction(int(x)) for x in row] for row in rows]
    count = 0
    for j in range(len(a[0])):
        k = next((i for i in range(count, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[count], a[k] = a[k], a[count]
        pivot = a[count][j]
        a[count] = [v/pivot for v in a[count]]
        for i in range(count+1, len(a)):
            q = a[i][j]
            a[i] = [v-q*w for v, w in zip(a[i], a[count])]
        count += 1
    return count


def edge_data(j):
    # Oriented frame x,z,w in order. The witness is measured along x and y.
    a = np.linalg.norm(j[0])
    y = j[0] / a
    b = j[1:] @ y
    rows = j[1:] - np.outer(b, y)
    s, t = rows
    omega = y @ np.cross(s, t)
    lift = rows.T / omega
    response = np.column_stack([np.cross(y, t), -np.cross(y, s)])
    assert np.allclose(lift.T @ response, -np.eye(2))
    assert np.allclose(lift.T @ y, 0)
    return a, y, b, lift


def cofactor(m):
    return np.cross(np.roll(m, -1, axis=0), np.roll(m, -2, axis=0), axis=1)


def weight(j, P, f):
    a, _, b, lift = edge_data(j)
    return np.linalg.norm(lift @ (P @ b - a*f))


def matching(n):
    # Vertex n-1 fixed, remaining vertices labelled modulo n-1.
    assert n % 2 == 0
    names = {}
    for c in range(n-1):
        pairs = [(c, n-1)] + [((c-j) % (n-1), (c+j) % (n-1))
                              for j in range(1, n//2)]
        for i, j in pairs:
            edge = tuple(sorted((i,j)))
            assert edge not in names
            names[edge] = c
    assert set(names) == set(combinations(range(n), 2))
    return names


def example(n, scale):
    # Multiply all Gram blocks by scale for exact integer rank checks.
    unit = np.eye(3, dtype=int)
    directions = [np.zeros((3,3), dtype=int), np.diag([1,-1,0])]
    for i, j in combinations(range(3), 2):
        a = np.zeros((3,3), dtype=int)
        a[i,j] = a[j,i] = 1
        directions.append(a)
    blocks = [scale*unit + a for a in directions]
    # Entries flatten symmetric matrices. Frobenius orthogonality then uses
    # the ordinary dot product of these nine-component rows.
    assert exact_rank([m.ravel() for m in blocks]) == 5
    normal = np.diag([1,1,-2])
    assert all(np.sum(m * normal) == 0 for m in blocks)
    assert exact_rank(normal) == 3

    roots = []
    for block in blocks:
        values, vectors = np.linalg.eigh(block/scale)
        assert min(values) > 0
        j = (vectors*np.sqrt(values)) @ vectors.T
        assert np.allclose(j @ j.T, block/scale)
        roots.append(j)
    colors = {k: (v if v < 5 else 0) for k, v in matching(n).items()}
    for i in range(n):
        assert {color for edge, color in colors.items() if i in edge} == set(range(5))
    costs = [weight(j, np.eye(2), np.zeros(2)) for j in roots]
    assert np.allclose(costs, [0,0,1/scale,1/scale,0])
    sums = [sum(costs[c] for e,c in colors.items() if i in e) for i in range(n)]
    remaining = [sum(costs[c] for e,c in colors.items() if i == e[0])
                 for i in range(n)]
    assert np.allclose(sums, 2/scale)
    assert max(remaining) <= 1 + 1e-12
    print("K%d  perturbation 1/%d  first cost %.6f  later maximum %.6f" %
          (n, scale, sums[0], max(remaining[1:])))
    return roots


def shared_tensor(roots):
    # One common tensor, with all five neighbours and two orthogonal hidden
    # labels. Each neighbour index runs through I,X,Y,Z.
    rng = np.random.default_rng(431)
    weights = [np.eye(2), np.array([[2.,.4],[.4,.5]]),
               np.array([[1.,-1.],[-1.,1.]])]
    checks = 0
    for _ in range(12):
        R = rng.normal(size=(2, 4,4,4,4,4, 2))
        flat = R.reshape(2, -1)
        G = flat @ flat.T
        for e, j in enumerate(roots):
            a, y, b, lift = edge_data(j)
            sl = np.moveaxis(R, e+1, 1)[:, 1:].reshape(2,3,-1)
            C = np.cross(sl[0].T, sl[1].T).sum(axis=0)
            # Realise the same cofactor by a direct sum of 3 by 3 slices.
            direct = np.vstack((C, np.zeros((2,3))))
            assert np.allclose(cofactor(np.concatenate(
                [np.zeros((1,3,sl.shape[-1])), sl], axis=0)).sum(axis=2),
                direct)
            # Arbitrary shifts check the response, including its sign.
            u = rng.normal(size=2)
            moved = j.copy()
            moved[1:] += np.outer(u, y)
            delta = cofactor(moved) - cofactor(j)
            assert np.allclose(delta[1:], 0)
            assert np.allclose(lift.T @ delta[0], -u)
            for P in weights:
                f = rng.normal(size=2)
                g = lift @ (P @ b - a*f)
                lhs = 2*np.sqrt(max(0,np.linalg.det(P))) * abs(g @ C)
                rhs = np.linalg.norm(g) * np.trace(P @ G)
                assert lhs <= rhs + 1e-10
                checks += 1
    print("Shared-tensor contraction checks", checks)


def realise(C, G):
    """Real rows with Gram G and prescribed hidden cofactor vectors."""
    scale = np.sqrt(np.linalg.det(G))
    Z = np.ones((), dtype=complex)
    for desired in C:
        w = desired / scale
        size = np.linalg.norm(w)
        assert size <= 1 + 1e-12
        local = np.zeros(4, dtype=complex)
        local[0] = np.sqrt(max(0, 1-size))
        if size:
            direction = w / size
            u = np.cross(direction, np.eye(3)[np.argmin(abs(direction))])
            u /= np.linalg.norm(u)
            v = np.cross(direction, u)
            local[1:] = np.sqrt(size/2)*(u + 1j*v)
        Z = np.multiply.outer(Z, local)
    X = np.stack((Z.real, Z.imag), axis=-1)
    Y = np.stack((Z.imag, -Z.real), axis=-1)
    R = np.stack((X,Y))
    return (np.linalg.cholesky(G) @ R.reshape(2,-1)).reshape(R.shape)


def local_failure():
    # Match just the chosen vertex, including all its incident cofactor blocks.
    shifts = np.array([[1,0],[-1,0],[0,1],[0,-1]], dtype=float)
    target, rival, C = [], [], []
    for b in shifts:
        j = np.eye(3)
        j[1:, 0] = b
        v = j.copy()
        v[1:, 0] -= b/2
        target.append(j)
        rival.append(v)
        C.append((cofactor(j)-cofactor(v))[0])
    G = sum(j@j.T-v@v.T for j, v in zip(target, rival))
    assert np.allclose(G, np.diag([0,1.5,1.5]))
    R = realise(C, G[1:,1:])
    flat = R.reshape(2,-1)
    assert np.allclose(flat@flat.T, G[1:,1:])
    for i, (j, v) in enumerate(zip(target, rival)):
        assert j[0,0] == v[0,0] == 1
        sl = np.moveaxis(R, i+1, 1)[:,1:].reshape(2,3,-1)
        hidden = np.concatenate([np.zeros((1,3,sl.shape[-1])), sl], axis=0)
        assert np.allclose(cofactor(v)+cofactor(hidden).sum(axis=2), cofactor(j))
    print("Fixed-axis rival matches the central budget and four incident cofactors")
    print("Other vertices unconstrained in this last test")


if __name__ == "__main__":
    print("Every vertex spans five symmetric Gram directions")
    print("Exact annihilator generator diag(1,1,-2) has rank three")
    first = example(6, 4)
    example(6, 2)
    example(12, 4)
    shared_tensor(first)
    local_failure()
