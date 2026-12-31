"""Reproduce Near.md with python -B near.py and NumPy. No external input."""
from itertools import product
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1]).astype(complex)
E = np.eye(4, dtype=complex)
PAULI = np.array([np.kron(x, y) / 2 for x, y in product([I, X, Y, Z], repeat=2)])
THETA = np.arccos(1 / 3)
ROOT = np.sqrt(3)


def close(x, y, tol=5.e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def op(x):
    return np.linalg.norm(x, ord=2)


def pair(x, y):
    z = np.zeros_like(x)
    return np.block([[x, z], [z, y]])


def axis(angle):
    return np.cos(angle) * Z + np.sin(angle) * X


def lift(angles, change):
    p = pair(*(axis(z) for z in angles))
    return change @ ((E + 1j * ROOT * p) / 2) @ change.conj().T


def conj_map(u):
    """Real superoperator in the Hilbert-Schmidt orthonormal Pauli basis."""
    m = PAULI.reshape(16, 16).conj() @ (u @ PAULI @ u.conj().T).reshape(16, 16).T
    close(m.imag, 0.)
    return m.real


def r(m):
    return np.trace(m) / 16


def scores(a, b):
    c = a @ b
    ca = a @ b @ b
    k = c @ a @ a @ b @ b
    l = ca @ a @ b
    return np.array([r(c), r(c @ c), r(ca), r(k), r(l)])


def recover(z):
    m = .25 + z[0] - z[2]
    w = .25 + z[3] - z[4]
    radius = np.sqrt(max(0., (m + w) / 2 - m * m))
    return np.array([m - radius, m + radius]), m + w


def check(t, change=E):
    t = np.asarray(t, dtype=float)
    theta = np.arccos(np.clip((1 - 4 * t) / 3, -1., 1.))
    u = lift([0., 0.], change)
    v = lift(theta, change)
    a, b = conj_map(u), conj_map(v)
    for mat in (a, b):
        close(mat @ mat @ mat, np.eye(16))
        close(r(mat), .25)
    z = scores(a, b)
    m, nu = np.mean(t), np.mean(t * t)
    w = 2 * nu - m
    close(z, [m**2, (2 * nu - 1)**2, (.5 - m)**2, w**2, (.5 - w)**2])
    recovered, witness = recover(z)
    close(recovered, np.sort(t), 2.e-7)
    close(witness, t @ t)
    close(witness - 2 * z[0], (t[0] - t[1])**2 / 2)
    close(z[1], (1 - witness)**2)
    if z[0] + 1.e-11 < z[1]:
        assert 2 * nu < 1
        close(1 - np.sqrt(z[1]), witness)
        q = abs(m) + np.sqrt(max(0., nu - m**2))
        close(q, np.max(abs(t)), 2.e-7)
    delta = theta - THETA
    worst = np.max(abs(delta))
    pinned = lift([THETA, THETA], change)
    u_mid = lift(delta / 2, change)
    v_mid = lift(THETA + delta / 2, change)
    a_mid, b_mid = conj_map(u_mid), conj_map(v_mid)
    close(scores(a_mid, b_mid), [0., 1., .25, 0., .25])
    close((u_mid @ v_mid) @ (u_mid @ v_mid), -E)
    # Simultaneous change of coordinates leaves the first qubit untouched.
    def ry(angle):
        return np.cos(angle / 2) * I - 1j * np.sin(angle / 2) * Y

    basis = change @ pair(*(ry(x) for x in delta / 2))
    close(basis.conj().T @ u_mid @ basis, lift([0., 0.], E))
    close(basis.conj().T @ v_mid @ basis, lift([THETA, THETA], E))
    fix = ROOT * np.sin(worst / 2)
    both = ROOT * np.sin(worst / 4)
    channel = 2 * both * np.sqrt(1 - both**2 / 4)
    close(op(v - pinned), fix)
    close([op(u_mid - u), op(v_mid - v)], both)
    close([op(a_mid - a), op(b_mid - b)], channel)
    avg = np.mean(theta)
    turn = (theta - avg) / 2
    u_free = lift(turn, change)
    v_free = lift(turn + avg, change)
    free = ROOT * np.sin(abs(theta[0] - theta[1]) / 8)
    close([op(u_free - u), op(v_free - v)], free)
    free_z = scores(conj_map(u_free), conj_map(v_free))
    close(recover(free_z)[1] - 2 * free_z[0], 0.)
    tmax = np.max(abs(t))
    assert fix <= 2 * tmax + 1.e-10
    assert both <= tmax / np.cos(THETA / 4) + 1.e-10
    assert tmax <= np.sqrt(max(witness, 0.)) + 1.e-7
    return z, witness, fix, both, channel


def permutation(*cycle):
    order = np.arange(4)
    order[list(cycle)] = np.roll(cycle, -1)
    return E[:, order]


def main():
    print("Exact cubes and balanced scores")
    print("t1 t2   r(C) r(C^2) W   lift_fixed lift_joint channel_joint")
    for t in [(0., 0.), (-.5, 0.), (-.4, .4), (1., 1.), (-.5, 1.)]:
        z, witness, fix, both, channel = check(t)
        vals = np.array([*t, *z[:2], witness, fix, both, channel])
        print(" ".join(f"{v if abs(v) > 1.e-10 else 0.:.6f}" for v in vals))
        if t == (-.5, 0.):
            close(fix, 2 * np.sqrt(1 - np.sqrt(z[1])))
            close(channel, np.sqrt(9 - 2 * np.sqrt(6)) / 2)
            assert channel > 1
    print("Ambiguous pair of squared returns")
    for nu in [.48, .52]:
        m = .625
        radius = np.sqrt(nu - m * m)
        z, witness, *_ = check((m - radius, m + radius))
        close(z[:2], [.390625, .0016])
        print(f"r(C)={z[0]:.6f} r(C^2)={z[1]:.6f} W={witness:.6f}")
    grid = np.linspace(-.5, 1., 31)
    for t in product(grid, repeat=2):
        check(t)
    print(f"{len(grid)**2} ordered pairs on the principal-angle parameter grid passed")
    rng = np.random.default_rng(519)
    for _ in range(128):
        # Arbitrary independent rank-two projections, no common basis given.
        e, f = [np.linalg.qr(rng.normal(size=(4, 2)) +
                            1j * rng.normal(size=(4, 2)))[0] for _ in range(2)]
        p, q = 2 * e @ e.conj().T - E, 2 * f @ f.conj().T - E
        left, cos, right_h = np.linalg.svd(e.conj().T @ f)
        basis_e, basis_f = e @ left, f @ right_h.conj().T
        other = (basis_f - basis_e * cos) / np.sqrt(1 - cos**2)
        change = np.column_stack((basis_e[:, 0], other[:, 0], basis_e[:, 1], other[:, 1]))
        close(change.conj().T @ change, E)
        t = (1 - 3 * (2 * cos**2 - 1)) / 4
        z, *_ = check(t, change)
        close(z, scores(conj_map((E + 1j * ROOT * p) / 2),
                        conj_map((E + 1j * ROOT * q) / 2)))
    print("128 independent random pairs of rank-two projections passed")
    # With cubes removed the short scores and even W can all match.
    a, b = [conj_map(np.diag(d)) for d in ([1, 1, 1, -1], [1, 1, -1, 1])]
    close([r(a), r(b)], .25)
    close(scores(a, b), [0., 1., .25, 0., .25])
    close(op(a @ a @ a - np.eye(16)), 2.)
    print("Without cubes commuting reflections mimic all five ideal returns")
    # With the balanced scores removed two 3-cycles mimic the product tests.
    a, b = [conj_map(permutation(*c)) for c in ((0, 1, 2), (0, 1, 3))]
    close(a @ a @ a, np.eye(16))
    close(b @ b @ b, np.eye(16))
    close(scores(a, b)[:2], [0., 1.])
    close([r(a), r(b)], 1 / 16)
    print("Without balance two 3-cycles mimic r(C)=0 and r(C^2)=1")


if __name__ == "__main__":
    main()
