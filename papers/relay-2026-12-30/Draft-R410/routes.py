"""Classical equality tests and complex return reconstruction, synthetic."""
from itertools import product
import numpy as np

for m in range(1, 18):
    k = np.eye(m)
    q = np.mean(k*k)
    r = np.mean((k @ k.T / m)**2)
    assert abs(m*q-1) < 1e-13 and abs(m**3*r-1) < 1e-13
print("Both rank inequalities attained for 1 through 17 labels.")

def tr(a):
    return np.trace(a)

for n in range(1, 5):
    units = np.eye(n*n, dtype=complex).reshape(n*n, n, n)
    # Unitary remix of matrix units ensures full rank and tightness.
    j = np.arange(n*n)
    fourier = np.exp(2j*np.pi*np.outer(j, j)/(n*n))/n
    rows = np.einsum("ij,jkl->ikl", fourier, units)
    def gram(g):
        return np.array([[tr(a.conj().T @ g @ b) for b in rows] for a in rows])
    G = gram(np.eye(n))
    p = tr(G).real**4
    q = tr(G@G@G@G).real
    assert p > (n*n-1)**3*q and abs(p/q-n**6) < 1e-7
    gens = [np.roll(np.eye(n), 1, axis=0), np.diag(np.exp(1j*np.arange(n))),
            np.eye(n)+.25j*np.ones((n,n))]
    maps = [np.linalg.solve(G, gram(g)) for g in gens]
    read = np.array([tr(a) for a in rows])
    start = np.linalg.solve(G, read.conj())
    for word in product(range(len(gens)), repeat=5):
        a, b = np.eye(n), start
        for i in reversed(word):
            a, b = gens[i] @ a, maps[i] @ b
        assert abs(tr(a)-read @ b) < 1e-10
    print(f"Dimension {n}: sharp bound and 243 word traces reconstructed.")
