"""R573. Retain selected sites in the strict four-dimensional grid of Hidden.md.

Run python hidden.py with NumPy and assertions enabled. Exact fractions
check a two-site inverse. Direct Schur reduction checks the visible mode,
its phase and its quartic term. A folded sum probes larger refinements.
"""

from fractions import Fraction as F
from itertools import product

import numpy as np

if not __debug__:
    raise RuntimeError("Enable Python assertions")

steps = np.array([z for z in product((0, 1), repeat=4) if any(z)])
weights = np.where(np.isin(steps.sum(axis=1), (1, 4)), 16, 3)/25
T = np.eye(4) + 1
np.testing.assert_allclose(steps.T @ (weights[:, None]*steps), T)


def exact_fit():
    # Double the first period. Observe site 0 in the second direction.
    # The lifted waves have symbols at (0,t,0,0) and (pi,t,0,0).
    table = []
    for c in (F(1, 2), F(-1, 2), F(-1)):
        bands = []
        for sign in (1, -1):
            val = F(0)
            for z in steps.tolist():
                w = F(16 if sum(z) in (1, 4) else 3, 25)
                val += 2*w*(1-sign**z[0] * c**z[1])
            bands.append(val)
        y = 2 / sum(1/x for x in bands)
        u = 1-c
        table.append([u, u*u, -u*y, y])
    print("Three exact nonzero samples", *(row[3] for row in table))
    # Fit (a u + b u^2)/(1 + d u) without assuming the answer.
    for i in range(3):
        table[i] = [x/table[i][i] for x in table[i]]
        for j in range(3):
            if i != j:
                table[j] = [x-table[j][i]*y for x, y in zip(table[j], table[i])]
    a, b, d = (row[3] for row in table)
    assert (a, b, d) == (8, 0, F(1, 2))
    print("Rational fit", a, b, d, "quadratic coefficient", a/2)
    lower = []
    for q in (2, 4, 8, 16, 32):
        x = 1-np.cos(2*np.pi*np.arange(q)/q)
        y = 8*x/(1+x/2)
        gamma = -np.fft.fft(y).real/q
        lo = sum(gamma[r]*min(r, q-r)**2 for r in range(1, q))/2
        lower.append(lo)
    assert np.all(np.diff(lower) > 0) and abs(lower[-1]-4) < 1.e-8
    print("Nested grid lower bounds", *(f"{x:.8f}" for x in lower))


def grid(m):
    # m^4 sites in a period of fixed physical size.
    coords = np.indices((m,)*4).reshape(4, -1).T
    i = np.repeat(np.arange(len(coords)), len(steps))
    y = coords[i] + np.tile(steps, (len(coords), 1))
    j = np.ravel_multi_index((y % m).T, (m,)*4)
    jump = y // m
    displacement = (y-coords[i])/m
    w = np.tile(weights, len(coords)) / m**2

    def symbol(k):
        H = np.zeros((len(coords), len(coords)), complex)
        phase = np.exp(1j*(jump @ k))
        np.add.at(H, (i, i), w)
        np.add.at(H, (j, j), w)
        np.add.at(H, (i, j), -w*phase)
        np.add.at(H, (j, i), -w*phase.conj())
        return H

    return coords/m, displacement, w, symbol


def reduced(H, A):
    B = np.setdiff1d(np.arange(len(H)), A)
    S = H[np.ix_(A, A)]
    if len(B):
        C = H[np.ix_(B, A)]
        S -= C.conj().T @ np.linalg.solve(H[np.ix_(B, B)], C)
    return S


def folded(m, k):
    # Average the inverse without constructing an m^4 by m^4 matrix.
    grid = np.indices((m,)*4, dtype=float).reshape(4, -1).T
    angles = (2*np.pi*grid+k)/m
    ell = np.zeros(len(grid))
    for z, w in zip(steps, weights):
        phase = sum(angles[:, j] for j in np.flatnonzero(z))
        ell += 4*w*np.sin(phase/2)**2
    return m**2 / np.sum(1/ell)


def direct():
    X, p, w, symbol = grid(2)
    n = len(X)
    Lplus = np.linalg.pinv(symbol(np.zeros(4)).real, hermitian=True)
    readings = []
    xi = np.array([1., 1., 0., -1.])
    alpha = xi @ T @ xi
    beta = np.sum(w * (p @ xi)**4)/12
    for A in (np.array([0]), np.array([0, 3, 5, 9]), np.arange(n)):
        # This particular grid is transitive, so m_i = alpha/n.
        r = np.full(n, alpha/n)
        r[A] -= alpha/len(A)
        predicted = beta + r @ Lplus @ r
        ratios = []
        for t in (0.04, 0.02):
            eig = np.linalg.eigvalsh(reduced(symbol(t*xi), A))[0]
            ratios.append((alpha*t**2 - len(A)*eig)/t**4 / predicted)
        assert abs(ratios[1]-1) < 0.002
        assert abs(ratios[1]-1) < 0.3*abs(ratios[0]-1)+1.e-6
        print("Retained", len(A), "quartic magnitude %.8f"%predicted,
              "observed/predicted at 0.02 %.8f"%ratios[1])
        if len(A) == 4:
            for u in np.eye(4):
                _, v = np.linalg.eigh(reduced(symbol(0.003*u), A))
                readings.append(np.angle(v[:, 0]/v[0, 0])/0.003)
            np.testing.assert_allclose(np.array(readings).T, X[A]-X[A[0]], atol=1.e-5)
    ks = np.eye(4).tolist() + [(np.eye(4)[i]+np.eye(4)[j]).tolist()
                             for i in range(4) for j in range(i)]
    measured = np.zeros((4, 4))
    for k in map(np.array, ks):
        def slope(t):
            value = reduced(symbol(t*k), np.array([0]))[0, 0].real
            return value/t**2
        a = (4*slope(0.005)-slope(0.01))/3
        i, j = np.flatnonzero(k)[[0, -1]]
        if i == j:
            measured[i, i] = a
        else:
            measured[i, j] = measured[j, i] = (a-measured[i, i]-measured[j, j])/2
    np.testing.assert_allclose(measured, T, atol=2.e-7)
    k = 0.3*xi
    np.testing.assert_allclose(folded(2, k), reduced(symbol(k), [0])[0, 0],
                               rtol=1.e-11)
    # Change the period marking by a shear invisible on the sixth roots.
    shear = np.eye(4)
    shear[0, 1] = -6
    k = 2*np.pi*np.array([1, 2, -1, 0])/6
    np.testing.assert_allclose(symbol(k), symbol(shear.T @ k), atol=1.e-12)
    print("Fractional offsets, ten directional slopes, folding and shear passed")


def refinement():
    print("m    fixed-period ratio     enlarged-period response")
    k = np.array([0.5, 0., 0., 0.])
    ratios = []
    for m in (1, 2, 4, 8, 16, 32):
        s = folded(m, k)
        ratios.append(s/(k @ T @ k))
        print("%2d      %.8f                %.8f"%(m, ratios[-1], m*m*s))
    assert ratios[-1] < 0.02 and ratios[0] > 0.97


if __name__ == "__main__":
    exact_fit()
    direct()
    refinement()
