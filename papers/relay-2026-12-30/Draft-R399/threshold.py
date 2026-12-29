"""R399. Site-resolved midpoint and return probabilities from finite matrices."""
from itertools import product
from math import comb, cos, pi, sin, sqrt

import numpy as np


def near(x, y):
    np.testing.assert_allclose(x, y, atol=4e-10, rtol=0)


def cube(m):
    a = np.zeros((2**m, 2**m))
    for x, i in product(range(2**m), range(m)):
        a[x, x ^ (1 << i)] = 1
    return a


def twisted_cube():
    # An ordinary cube with two internal states in different local bases.
    a = np.kron(cube(3), np.eye(2))
    w = np.zeros_like(a, dtype=complex)
    for x in range(8):
        i = slice(2*x, 2*x+2)
        c, s = cos(x/3), sin(x/3)
        w[i, i] = np.diag([np.exp(1j*x/5), 1]) @ np.array([[c, s], [-s, c]])
    near(w.conj().T @ w, np.eye(16))
    return w.conj().T @ a @ w


def signed_square():
    r = np.array([[1., 1.], [1., -1.]])/sqrt(2)
    b = np.block([[r, r], [r, r]])
    z = np.zeros_like(b)
    a = np.block([[z, b], [b.T, z]])
    near(a[0, 4]*a[4, 1]*a[1, 5]*a[5, 0], -.25)
    return a


def hidden():
    # Ten sites indexed 0..4 and 5..9. Each physical basis vector also
    # specifies one omitted pair, distinct from its own pair.
    basis = [(x, j) for x in range(10) for j in range(5) if x % 5 != j]
    h = np.array([[float(j == k and x//5 != y//5 and x % 5 != y % 5)
                   for y, k in basis] for x, j in basis])
    for j in range(5):
        ids = [i for i, (_, k) in enumerate(basis) if k == j]
        a = h[np.ix_(ids, ids)]
        near(a[:4, 4:], np.ones((4, 4))-np.eye(4))
        near(a.sum(axis=1), 3)
    return h


def replay(name, h, m, r, min_response, max_variance):
    near(h, h.conj().T)
    d = len(h)
    n = d//r
    assert d == n*r
    ids = [slice(r*x, r*(x+1)) for x in range(n)]
    e, v = np.linalg.eigh(h)
    top = v[:, np.abs(e-m) < 1e-9]
    frame = 2**m * (top @ top.conj().T)
    near(e[0], -m)
    near(e[-1], m)
    for j in range(m+1):
        w = v[:, np.abs(e-(m-2*j)) < 1e-9]
        for i in ids:
            near(w[i] @ w[i].conj().T, comb(m, j)*np.eye(r)/2**m)
    dist = np.full((n, n), n+1)
    for x, y in product(range(n), repeat=2):
        if np.linalg.norm(h[ids[y], ids[x]]) > 1e-9:
            dist[y, x] = 1
    np.fill_diagonal(dist, 0)
    for z in range(n):
        dist = np.minimum(dist, dist[:, z:z+1]+dist[z:z+1, :])
    assert np.max(dist) < n

    def u(t):
        return (v*np.exp(-1j*e*t)) @ v.conj().T

    for t in (.13, .51, pi/4, pi/2, 2.26):
        prop = u(t)
        for x, y in product(range(n), repeat=2):
            k = int(dist[y, x])
            z = (-1j*sin(t))**k * cos(t)**(m-k) if k <= m else 0.
            near(prop[ids[y], ids[x]], z*frame[ids[y], ids[x]])
    at, mid = u(pi/2), u(pi/4)
    response = []
    variance = []
    for x in range(n):
        arrivals = [y for y in range(n)
                    if np.linalg.norm(at[ids[y], ids[x]]) > 1e-9]
        assert len(arrivals) == 1 and dist[arrivals[0], x] == m
        for y in range(n):
            i, j = ids[x], ids[y]
            step = mid[j, i]
            back = mid[i, j] @ step
            a = 2**m * np.linalg.norm(step)**2/r
            b = 4**m * np.linalg.norm(back)**2/r
            block = frame[j, i]
            D = block.conj().T @ block
            near(a, np.trace(D)/r)
            near(b, np.trace(D @ D)/r)
            near(b-a*a, np.linalg.norm(D-a*np.eye(r))**2/r)
            assert np.min(np.linalg.eigvalsh(D)) >= a-sqrt((r-1)*max(0., b-a*a))-1e-9
            if a > 1e-9:
                response.append(a)
                variance.append(b-a*a)
    near(min(response), min_response)
    near(max(variance), max_variance)
    print("%-21s %d %2d %d %9.6f %9.6f" %
          (name, m, n, r, min(response), abs(max(variance))))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    print("case                  m  N r     min a max(b-a^2) (positive responses)")
    replay("cube", cube(3), 3, 1, 1., 0.)
    replay("local unitary bases", twisted_cube(), 3, 2, 1., 0.)
    s = signed_square()
    replay("signed eight sites", s, 2, 1, .5, 0.)
    replay("signed times cube", np.kron(s, np.eye(4)) + np.kron(np.eye(8), cube(2)),
           4, 1, .5, 0.)
    replay("hidden omitted pair", hidden(), 3, 4, .75, 3/16)
    print("All site pairs matched the amplitude and two-measurement laws.")
