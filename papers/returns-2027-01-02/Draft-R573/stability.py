"""R573. Synthetic seam experiments. Python 3.11+, NumPy, SciPy."""
from fractions import Fraction as F
from itertools import product, combinations
from math import ceil, factorial

import numpy as np
from scipy.spatial import HalfspaceIntersection, ConvexHull

if not __debug__:
    raise RuntimeError("Use assertions for the certificate.")


def mesh(d):
    # A_d* lattice, a period doubled along the first generator.
    # The chain-simplex proof in R572 Global section 2 works for either d.
    p = np.linalg.cholesky(np.eye(d)-np.ones((d, d))/(d+1))
    unit = np.array(list(product(range(2), repeat=d))[1:])
    pts = unit @ p
    normals = np.vstack([pts, -pts])
    b = np.sum(normals**2, axis=1)/2
    cell = HalfspaceIntersection(np.c_[normals, -b], np.zeros(d))
    vertices = cell.intersections
    assert len(vertices) == factorial(d+1)
    weights = []
    for x, u in zip(pts, b):
        face = vertices[np.abs(vertices @ x - u) < 1e-10]
        tangent = np.linalg.svd(x[None, :])[2][1:]
        weights.append(ConvexHull(face @ tangent.T).volume / np.linalg.norm(x))
    # Pin site 0. Each oriented edge has base difference D and shift h.
    h, D = [], []
    for i in (0, 1):
        for t in unit:
            j = (i+t[0]) % 2
            shift = t.copy()
            shift[0] = (i+t[0])//2
            h.append(shift)
            D.append(j-i)
    D = np.array(D)[:, None]
    h = np.array(h)
    w = np.tile(weights, 2)
    period = p.copy()
    period[0] *= 2
    return D, h, w, period @ period.T


def response(d):
    D, h, w, G = mesh(d)
    kappa = {3: 2, 4: 6}[d]
    # The uncut periodic model with affine boundary differences.
    J = np.c_[D, h]
    joint = np.linalg.inv(kappa * J.T @ (w[:, None]*J))
    C = joint[1:, 1:]
    V = np.sqrt(np.linalg.det(G))
    np.testing.assert_allclose(C, G/(V*kappa), atol=1e-13, rtol=0)
    # Cut each edge carrying a nonzero winding. Coordinates are the
    # remaining base value and each fresh leaf minus its original target.
    keep = np.any(h, axis=1)
    E = np.c_[D, np.eye(len(h))[:, keep]]
    U = h[keep]
    S = np.linalg.inv(kappa * E.T @ (w[:, None]*E))[1:, 1:]
    def compress(A):
        return np.linalg.inv(U.T @ np.linalg.solve(A, U))
    np.testing.assert_allclose(compress(S), C, atol=1e-13, rtol=0)
    # A noncommuting perturbation within a known relative interval.
    L = np.linalg.cholesky(S)
    S2 = (L * np.linspace(.8, 1.1, len(S))) @ L.T
    C2 = compress(S2)
    assert np.linalg.eigvalsh(C2-.8*C).min() > -1e-13
    assert np.linalg.eigvalsh(1.1*C-C2).min() > -1e-13
    print(f"d={d}, edges={len(w)}, cut contrasts={len(U)}, free jumps={d}")
    return C, G, kappa


def neglog(x):
    """Rational lower and upper bounds for -log(x), including x=1."""
    assert F(0) < x <= 1
    k = 0
    while x < F(1, 2):
        x *= 2
        k += 1
    def series(y):
        t = (1-y)/(1+y)
        val = sum(2*t**i/i for i in range(1, 26, 2))
        return val, val+2*t**27/(27*(1-t*t))
    lo, hi = series(x)
    a, b = series(F(1, 2))
    return lo+k*a, hi+k*b


N = 50_000_000
GAP = F(3, 10000)
BIAS = F(1, 20000)
VIS = F(49, 50)
UNIT = 10**9


def interval(count, gain):
    """Outward bounds in units of 1/UNIT for the directional variance."""
    y = 2*F(int(count), N)-1
    r = 2*(GAP+BIAS)
    lo, hi = (y-r)/VIS, (y+r)/VIS
    if hi <= 0 or lo >= 1:
        return "reject"
    if lo <= 0 or hi >= 1:
        return "unresolved"
    a = 2*neglog(hi)[0]/gain**2
    b = 2*neglog(lo)[1]/gain**2
    return int(UNIT*a), ceil(UNIT*b)


def matrix(v, d):
    """Integer matrix equal to twice the reconstructed covariance in units."""
    out = 2*np.diag(v[:d])
    for x, (i, j) in zip(v[d:], combinations(range(d), 2)):
        out[i,j] = out[j,i] = x-v[i]-v[j]
    return out


def positive(A):
    """Exact positive-definiteness test with integer Schur complements."""
    A = A.astype(object)
    while len(A):
        if A[0,0] <= 0:
            return False
        A = A[0,0]*A[1:, 1:] - A[1:, :1]*A[:1, 1:]
    return True


def certificate(box, d):
    center = matrix([a+b for a,b in box], d)
    assert positive(center)
    radii = [b-a for a,b in box]
    # Only half the corners. The opposite corner has the negative error.
    errors = [matrix([s*r for s,r in zip((1,)+signs, radii)], d)
              for signs in product((-1, 1), repeat=len(box)-1)]
    P = np.linalg.inv(np.linalg.cholesky(center))
    # Floating point only suggests a radius. Check both signs exactly below.
    q = ceil(1000*abs(np.linalg.eigvalsh(P @ np.array(errors) @ P.T)).max())+1
    assert q < 1000
    for E in errors:
        for s in (-1, 1):
            assert positive(q*center.astype(object) + s*1000*E.astype(object))
    return center/(4*UNIT), q/1000


def holdout(box, test, d):
    # v(e1-e2) = 2*v(e1)+2*v(e2)-v(e1+e2)
    a = 2*(box[0][0]+box[1][0])-box[d][1]
    b = 2*(box[0][1]+box[1][1])-box[d][0]
    return max(a, test[0]) <= min(b, test[1])


def run(d):
    C, G, kappa = response(d)
    basis = np.eye(d)
    probes = np.array([*basis, *(x+y for x,y in combinations(basis, 2)),
                       basis[0]-basis[1]])
    v = np.diag(probes @ C @ probes.T)
    gain = F(7, 5) if d == 3 else F(11, 5)
    # Simulate independent aggregate click counts, with alternating biases.
    p = (1+float(VIS)*np.exp(-float(gain)**2*v/2))/2
    p += float(BIAS)*(-1.)**np.arange(len(p))
    counts = np.random.default_rng(730+d).binomial(N, p)
    print("counts", *counts)
    # Union bound below 1% per experiment, certified with e^9's partial sum.
    assert 2*N*GAP**2 == 9
    assert sum(F(9**j, factorial(j)) for j in range(17)) > 200*len(p)
    box = [interval(n, gain) for n in counts]
    assert all(isinstance(b, tuple) for b in box)
    assert all(a <= UNIT*z <= b for (a,b), z in zip(box, v))
    assert holdout(box, box[-1], d)
    assert not holdout(box, interval(4*N//5, gain), d)
    assert interval(N, gain) == "reject"
    assert interval(N//2, gain) == "unresolved"
    estimate, r = certificate(box[:-1], d)
    G0 = kappa**(-2/(d-2))*np.linalg.det(estimate)**(-1/(d-2))*estimate
    a, b = 1-r, 1+r
    lower = (a**(d-3)/b**(d-1))**(1/(d-2))
    upper = (b**(d-3)/a**(d-1))**(1/(d-2))
    assert np.linalg.eigvalsh(G-lower*G0).min() >= 0
    assert np.linalg.eigvalsh(upper*G0-G).min() >= 0
    print(f"{len(p)-1} settings plus holdout, covariance radius {r:.3f}")
    print(f"Gram multipliers {lower:.6f} and {upper:.6f} (rounded)")
    print("held-out check consistent, changed counts rejected, saturation unresolved")


if __name__ == "__main__":
    run(3)
    run(4)
