"""Finite passive comparator. Run with Python 3, NumPy and SciPy."""
import math as m

import numpy as np
from scipy.linalg import eigh_tridiagonal


L, T, S = 240, 200.0, m.log(2.0)


def cell_test():
    # Full neutral-cell tensors. V, V*, V, V* in this order.
    for d in range(2, 5):
        pair = np.eye(d).ravel() / np.sqrt(d)
        zero = np.kron(pair, pair)
        swap = np.arange(d**4).reshape((d,)*4).swapaxes(0, 2).ravel()
        proj = np.kron(np.outer(pair, pair), np.eye(d*d))
        raised = proj[swap] - proj @ proj[swap]
        w = np.sqrt(1 - d**(-2))
        one = (zero[swap] - zero/d) / w
        cols = np.column_stack((zero, one))
        np.testing.assert_allclose(cols.T @ cols, np.eye(2), atol=1e-12)
        np.testing.assert_allclose(raised @ cols, w*cols @ [[0, 0], [1, 0]], atol=1e-12)
        np.testing.assert_allclose(raised.T @ cols, w*cols @ [[0, 1], [0, 0]], atol=1e-12)
        np.testing.assert_allclose((np.eye(d**4)-proj) @ zero[swap], w*one, atol=1e-12)
    print("Two-pair cells (d=2,3,4): creation, removal and neutral basis agree.")

    # Logical cells b,+1,+2,-1,-2 with two additional copy cells.
    def raise_at(j):
        return np.kron(np.kron(np.eye(2**j), [[0., 0.], [1., 0.]]), np.eye(2**(6-j)))

    b, p, pp, r, rr, xp, xr = map(raise_at, range(7))
    forward = p @ b @ (xp+xp.T)/2 + r @ b @ (xr+xr.T)/3 + pp @ p.T + rr @ r.T
    embed = np.eye(128)[:, [0, 0b1100010, 0b1010010, 0b1001001, 0b1000101]]
    h = np.zeros((5, 5))
    h[1, 0], h[3, 0], h[2, 1], h[4, 3] = 0.5, 1/3, 1, 1
    np.testing.assert_allclose((forward+forward.T) @ embed, embed @ (h+h.T))
    print("Seven logical cells (L=2): unfiltered all-zero start and copied rails agree.")


def junction_test():
    # Build the extra register directly, changing only the first links.
    length = 5
    d = 1 + 2*length
    h = np.zeros((d, d))
    joint = np.zeros((3*d, 3*d))
    label = np.repeat([0, 1, 2], [1, length, length])
    embed = np.eye(3*d)[:, 3*np.arange(d) + label]
    for j in range(1, d):
        start = j in (1, length+1)
        prev = 0 if start else j-1
        gate = np.eye(3)
        if start:
            gate[[0, label[j]]] = gate[[label[j], 0]]
        h[j, prev] = 1/(1+label[j]) if start else 1
        joint[3*j:3*j+3, 3*prev:3*prev+3] = h[j, prev]*gate
    h, joint = h+h.T, joint+joint.T
    np.testing.assert_allclose(joint @ embed, embed @ h)
    for k in range(3):
        np.testing.assert_allclose((np.arange(3*d) % 3 == k)[:, None] * embed,
                                   embed * (label == k))
    np.testing.assert_allclose(np.linalg.eigvalsh(joint),
                               np.repeat(np.linalg.eigvalsh(h), 3), atol=1e-12)
    print("Junction register (L=5, n=2, m=3): dynamics, labels and spectrum agree.")


def certificate(t0, qlo, qhi):
    """Continuous-time upper bounds for q in [qlo, qhi]."""
    assert 0 < qlo <= qhi <= 0.5 and 0 < t0 <= T
    g = qlo / m.sqrt(1 - qlo)
    z = (2 - qhi) / (2 * (1 - qhi))
    pole = z * m.exp(-g * t0)
    pref = qhi / (m.pi * (2 - qhi)**2)
    delta = 4 * m.exp(2*T*m.sinh(S) - 2*(L+1)*S) / (1 - m.exp(-S))

    def edge(k, integrate):
        coeff = ((2, 0.25), (4, 2.5, 0.25))[k]
        value = 0
        for j, c in enumerate(coeff):
            p = j + 1.5
            f = ((t0**(1-p) - T**(1-p))/(p-1) if integrate else t0**(-p))
            value += c * m.gamma(p) * f
        return pref * value

    blank = (pole + edge(0, False) + delta)**2
    # Bound the integrated pole by integrating to infinity.
    residual = (1 + m.sqrt((1 - qlo)/qlo)) * pole
    residual += m.sqrt(qhi) * edge(0, True) + edge(1, True)
    residual += (T-t0) * (m.sqrt(qhi) + 2*m.exp(S)) * delta
    assert blank < 1
    return blank, residual**2 / (1 - blank)


def test(n, msize, t0):
    # Direct 2L+1 device, ordered +L ... +1, b, -1 ... -L.
    u, v = 1/n, 1/msize
    q = u*u + v*v
    off = np.ones(2*L)
    off[L-1:L+1] = [u, v]
    e, basis = eigh_tridiagonal(np.zeros(2*L+1), off)
    weights = basis[L]**2
    bound, repeat_bound = certificate(t0, q, q)
    grid = np.arange(t0, L+60.01, 0.125)
    phases = np.exp(-1j * np.outer(grid, e))
    a = np.einsum("ti,i->t", phases, weights)
    da = np.einsum("ti,i->t", phases, -1j*e*weights)
    inside = grid <= T
    worst = np.max(abs(a[inside])**2)
    assert worst < bound + 1e-12
    # Cross-check pole remainder and its derivative on the certified grid.
    g = q / np.sqrt(1-q)
    pole = (2-q) / (2*(1-q)) * np.exp(-g*grid[inside])
    for k, coeffs in enumerate(((2, 0.25), (4, 2.5, 0.25))):
        edge = sum(c*m.gamma(j+1.5)*grid[inside]**(-j-1.5)
                   for j, c in enumerate(coeffs)) * q/(np.pi*(2-q)**2)
        assert np.all(abs((a, da)[k][inside] - (-g)**k*pole) < edge + 1e-11)

    def evolve(x, dt):
        vec = np.einsum("ij,i->j", basis, x)
        return np.einsum("ij,j->i", basis, vec*np.exp(-1j*e*dt))

    initial = np.zeros(2*L+1)
    initial[L] = 1
    first = evolve(initial, t0)
    assert np.linalg.norm(n*first[:L][::-1] - msize*first[L+1:]) < 1e-9
    failures = []
    for arm in [slice(0, L), slice(L+1, None)]:
        mask = np.zeros_like(initial)
        mask[arm] = 1
        x = first * mask
        x /= np.linalg.norm(x)
        # Unnormalized trajectory conditioned on every repeat being the same.
        for dt in np.diff(np.linspace(t0, T, 17)):
            x = evolve(x, dt) * mask
        failures.append(1 - np.vdot(x, x).real)
    assert max(failures) < repeat_bound + 1e-12
    echo = np.argmax(np.where(grid > T, abs(a)**2, -1))
    print(f"{n:4d} {msize:3d} {t0:4.0f}  {u*u/q:.6f}  {bound:.3e}  "
          f"{worst:.3e}  {repeat_bound:.3e}  {max(failures):.3e}  "
          f"{grid[echo]:7.3f}  {abs(a[echo])**2:.6f}")


if __name__ == "__main__":
    cell_test()
    junction_test()
    print(f"Rail length {L}, horizon {T:g}, s = ln(2), onward hopping = 1")
    print("Bounds for all read times, then any finite number of ideal repeats")
    for t0, qlo in [(50., 1/8), (100., 1/16)]:
        b, f = certificate(t0, qlo, 0.5)
        print(f"t0={t0:g}  q=[{qlo},0.5]  blank<={b:.7e}  repeat failure<={f:.7e}")
    print("Individual bounds vs samples. Step 1/8, 16 equally spaced repeats "
          "after t0, worst arm. Echo search in (T,L+60].")
    print("   n   m   t0    P(+|r)   blank_bd   blank_max  repeat_bd  repeat_sim"
          "    echo_t   echo_Pb")
    for row in [(2, 2, 50.), (2, 3, 50.), (3, 4, 50.), (4, 4, 50.), (100, 4, 100.)]:
        test(*row)
    print("All cross-checks passed.")
