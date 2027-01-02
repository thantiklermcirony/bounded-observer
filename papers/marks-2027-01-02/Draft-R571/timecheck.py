"""R571. Phase-sector checks of the open wedge clock, NumPy only.

Run with python timecheck.py. Powers at a collision can make the columns of
T^(L/2) E_- ill-conditioned. Use positive exterior weights from all 70
four-particle eigenstates instead. These are deterministic sector tests.
"""
import os
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations
from math import exp, log, pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

b = 0.75
m = -log(b)
fast = log(10 + b)
spin = np.array([np.eye(2), [[0, 1j], [1j, 0]], [[0, 1], [-1, 0]],
                 np.diag([1j, -1j])])
frame = np.zeros((5, 4))
for j in range(1, 5):
    frame[:j, j-1] = 1
    frame[j, j-1] = -j
    frame[:, j-1] *= sqrt(5 / (4*j*(j+1)))
G = np.einsum("ai,ijk->ajk", frame, spin)
choices = np.array(list(combinations(range(8), 4)))


def adj(x):
    return x.conj().swapaxes(-1, -2)


def sector(theta):
    """Transfer diagonalization for one or several four-angle sectors."""
    z = np.exp(1j * np.asarray(theta))
    z = np.concatenate((z, np.ones_like(z[..., :1])), axis=-1)
    B = np.broadcast_to((5 + b) * np.eye(4, dtype=complex), z.shape[:-1] + (4, 4)).copy()
    B[..., :2, 2:] = -z.sum(axis=-1)[..., None, None] * np.eye(2)
    B[..., 2:, :2] = adj(B[..., :2, 2:])
    C = np.zeros_like(B)
    C[..., :2, 2:] = np.einsum("...j,jrs->...rs", z, G)
    C[..., 2:, :2] = -np.einsum("...j,jrs->...rs", z.conj(), G)
    E = np.concatenate([np.broadcast_to(np.eye(4), B.shape), -C], axis=-1)
    T = adj(E) @ np.linalg.solve(B, E)
    T[..., 4:, 4:] += B
    v, R = np.linalg.eigh(T)
    return np.log(v), R


def wedge(theta, length):
    e, R = sector(theta)
    totals = e[choices].sum(axis=1)
    minors = np.linalg.det(adj(R)[choices, 4:])
    weights = abs(minors)**2 * np.exp(length * (totals - totals.max()))
    weights /= weights.sum()
    var = weights @ ((totals - weights @ totals)**2)
    return (lambda t: abs(weights @ np.exp(1j * t * totals))**2), var


def effective(theta, length):
    # Evaluate K by chords, avoiding subtraction of nearly equal numbers.
    z = np.exp(1j * np.append(theta, 0.))
    K = sum(abs(z[i] - z[j])**2 for i, j in combinations(range(5), 2))
    p = K / (4*(1-b*b)**2*b**(2*length))
    return 4*p/(1+p)**2


def crossing():
    print("Near-coincidence sector, maximum absolute errors over eight directions")
    print(" L     return      variance   return at one period")
    rng = np.random.default_rng(571)
    directions = rng.standard_normal((8, 4))
    directions /= np.linalg.norm(directions, axis=1, keepdims=True)
    for L in (9, 16, 25, 32, 41, 48):
        errors = np.zeros(3)
        for direction in directions:
            for scale in (.08, .35, 1., 3.):
                theta = direction * scale * b**L
                exact, var = wedge(theta, L)
                w = effective(theta, L)
                err = max(abs(exact(t) - (1 - w*np.sin(m*t)**2)**2)
                          for t in np.linspace(0, 2*pi/m, 27))
                errors = np.maximum(errors, [err, abs(var - 2*m*m*w),
                                              abs(1-exact(pi/m))])
        print(f"{L:2d}   " + "   ".join(f"{v:.3e}" for v in errors))
    assert max(errors) < 1.e-6


def boundary():
    print("Boundary at t = 1/q, cyclic commuting test lists")
    print("     q      c_q      E[count]   P[zero]   exp(-c_q)    P[one]")
    for ell in (2, 3, 5, 8, 12, 16):
        q = ell**4 + 1
        slope = ell**np.arange(4)
        cq = mean = log_return = ratio = 0.
        for start in range(0, q, 2048):
            a = np.arange(start, min(q, start + 2048))
            theta = (2*pi/q) * ((a[:, None] * slope) % q)
            e, R = sector(theta)
            # Each difference occurs q times, so one list suffices.
            def block(y):
                return (R[:, :4] * y[:, None, :]) @ adj(R[:, 4:])
            cq += np.sum(abs(block(e))**2) / q
            D = block(np.expm1(1j * e / q))
            p = np.linalg.svd(D, compute_uv=False)**2
            mean += q * p.sum()
            log_return += q * np.log1p(-p).sum()
            ratio += q * np.sum(p/(1-p))
        zero = exp(log_return)
        one = zero * ratio
        print(f"{q:6d}   {cq:.7f}  {mean:.7f}  {zero:.7f}  {exp(-cq):.7f}  {one:.7f}")
        assert abs(zero - exp(-cq)) < 10/q**2
        assert abs(mean - cq) < 10/q**2
        assert abs(one - cq*exp(-cq)) < 10/q**2


def marked():
    e, R = sector(np.zeros(4))
    omega = m + fast
    def traveler(t):
        v = R @ (np.exp(1j*t*e) * R[0].conj())
        # Upper, spin one, on sites A and B
        assert abs(abs(v[0])**2 - np.cos(omega*t/2)**2) < 5.e-10
        return v[[0, 2]]
    worst = 0.
    for s, t in ((0., 0.), (0., pi/omega), (-.67, .41), (11., 17.)):
        for shift in (0., .6, 137., 1.e4):
            u, v = traveler(s + shift), traveler(t + shift)
            p = .5 * abs(u[0]*v[1] - u[1]*v[0])**2
            worst = max(worst, abs(p - .5*np.sin(omega*(s-t)/2)**2))
    print(f"Marked upper spin, angular frequency {omega:.9f}")
    print(f"Relative spin-pair test, maximum absolute error {worst:.3e}")
    assert worst < 5.e-10


if __name__ == "__main__":
    crossing()
    boundary()
    marked()
