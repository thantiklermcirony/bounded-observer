"""R321 pilot. Three-axis positive sampling. NumPy plus Python 3.
Moments are checked on doubled coordinates with integer weights. Fourier
errors are checked by direct orthogonal projection, no subtraction of 1.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from itertools import product
from math import comb
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

CELLS = [(i, magnetic) for i in range(3) for magnetic in (False, True)]
SIGNS = list(product((-1, 1), repeat=3))


def parity(cell):
    i, magnetic = cell
    return tuple(int((axis == i) != magnetic) for axis in range(3))


def axial(m, cell, symmetric):
    """Rows give integer weight, doubled coordinates and a polynomial frame."""
    i, _ = cell
    bits = parity(cell)
    for n in range(2*m+1):
        t = n-m
        if t % 2 == bits[i]:
            continue
        for s in SIGNS if symmetric else [(1, 1, 1)]:
            phi = []
            for j in range(m):
                if symmetric and j % 2:
                    phi.extend(sign*t**j for sign in s)
                else:
                    phi.append(t**j)
            for a in (-1, 1):
                x = tuple(s[k]*(t+(a if k == i else 0)) for k in range(3))
                assert tuple(u % 2 for u in x) == bits
                yield comb(2*m, n), x, phi


def axial_test(m, symmetric):
    ref = None
    for cell in CELLS:
        rows = list(axial(m, cell, symmetric))
        d = len(rows[0][2])
        assert d == (m+2*(m//2) if symmetric else m)
        grams = [[[0]*d for _ in range(d)] for k in range(4)]
        for w, x, phi in rows:
            for B, a in zip(grams, (1, *x)):
                for i in range(d):
                    for j in range(d):
                        B[i][j] += w*a*phi[i]*phi[j]
        if ref is None:
            ref = grams
        assert ref == grams
        assert max(abs(z) for _, x, _ in rows for z in x) <= m+1
        W = np.array([w for w, _, _ in rows], float)
        V = np.array([phi for _, _, phi in rows], float)
        root = np.sqrt(W/W.sum())
        U, R = np.linalg.qr(root[:, None]*V)
        assert np.min(abs(np.diag(R))) > 1.e-6
        for axis in range(3):
            if axis == cell[0]:
                continue
            t = np.array([x[axis] for _, x, _ in rows])/m
            for j in range(m):
                y = root*t**j
                assert np.linalg.norm(y-U@(U.T@y)) < 1e-11
    return d


def exponents(r):
    return [alpha for alpha in product(range(r+1), repeat=3) if sum(alpha) <= r]


def curve(m):
    """Exact positive residue quadratures, univariate features through 4m-4."""
    power = 8*m-3
    counts = [1]
    for _ in range(power):
        ext = [0]*(len(counts)+7)
        for n, w in enumerate(counts):
            for t in range(8):
                ext[n+t] += w
        counts = ext
    target = None
    for j in range(8):
        nodes = list(range(j, len(counts), 8))
        assert len(nodes) >= 4*m-3
        for n in nodes:
            x = (n, comb(n, 2), comb(n, 4))
            assert tuple(a % 2 for a in x) == tuple((j >> i) % 2 for i in range(3))
        moments = [sum(counts[n]*n**r for n in nodes) for r in range(power)]
        assert moments[0] == 8**(power-1)
        if target is None:
            target = moments
        assert moments == target
    return 4*m-3, comb(7*power, 4)


def product_frames(m):
    """Total-degree compression of the three independent parity laws."""
    polys = exponents(m-1)
    ref = None
    frames = {}
    for c in CELLS:
        offsets, weights = [], []
        for n in product(range(2*m+1), repeat=3):
            x = tuple(a-m for a in n)
            if tuple(a % 2 for a in x) != parity(c):
                continue
            offsets.append(x)
            weights.append(comb(2*m, n[0])*comb(2*m, n[1])*comb(2*m, n[2]))
        x = np.array(offsets, float)/2
        W = np.array(weights, float)
        V = np.array([np.prod(x**a, axis=1) for a in polys]).T
        root = np.sqrt(W/W.sum())
        F = root[:, None]*V
        gram = F.T@F
        if ref is None:
            ref = gram
            change = np.linalg.inv(np.linalg.cholesky(gram).T)
        np.testing.assert_allclose(gram, ref, atol=1e-12, rtol=0)
        U = F@change
        np.testing.assert_allclose(U.T@U, np.eye(len(polys)), atol=1e-12, rtol=0)
        np.testing.assert_allclose(U[:, 0], root, atol=1e-12, rtol=0)
        frames[c] = (x, U)
    return frames


def flux(frames, magnetic, side):
    q = (2*np.pi/side)*np.array([1., 2., 0.])
    t = np.linalg.norm(q)
    b = np.array([2., -1., 0.])/np.sqrt(5)
    p = 2*np.sin(q/2)
    p /= np.linalg.norm(p)
    leakage = 0.
    amplitude = 0.
    for i in range(3):
        x, U = frames[i, magnetic]
        mod = np.exp(1j*(x@q))*U[:, 0]
        column = U.T@mod
        leakage += b[i]**2*np.linalg.norm(mod-U@column)**2
        amplitude = amplitude+p[i]*b[i]*column
    continuum = leakage+np.linalg.norm(amplitude)**2
    return leakage/t**6, continuum/t**4


if __name__ == "__main__":
    print("m   axial   cubic axial   curve   curve doubled radius bound")
    for m in range(2, 7):
        print(m, axial_test(m, False), axial_test(m, True), *curve(m))
    print("Oblique q=(1,2,0)*2pi/L, b=(2,-1,0)/sqrt(5), product m=3")
    print("L, electric leakage / t^6, continuum error / t^4, magnetic same")
    frames = product_frames(3)
    for side in (128, 256, 512, 1024, 2048, 4096, 8192, 16384):
        a, u = flux(frames, False, side)
        b, v = flux(frames, True, side)
        print(f"{side:4d} {a:.9f} {u:.9f} {b:.9f} {v:.9f}")
    assert max(abs(u-.0001), abs(v-.0001)) < 1e-8
    print("All checks passed. Predicted continuum limit 0.0001.")
