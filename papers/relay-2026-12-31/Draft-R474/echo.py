"""R474. Point echoes and an internal reference in the full finite walk.

Use W = exp(i*pi/3) U. The removed common phase cancels from all readings.
Only the initial point is prepared. All later propagations are uncontrolled.
Synthetic finite matrices, NumPy only. Numerical tests are not proofs.
"""
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


def check(x, y, tol=1e-11):
    err = np.max(np.abs(x-y))
    assert err < tol, err


# A spin frame in which the forward and backward z sectors are coordinate
# subspaces. This avoids roundoff leakage between adjacent forward hops.
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
G = [np.kron(X, np.eye(2)), np.kron(Y, np.eye(2)),
     np.kron(Z, Z), np.kron(Z, X)]
I = np.eye(4)
CHI = G[0] @ G[1] @ G[2] @ G[3]
plus = [(I+g)/2 for g in G]
v = np.array([2., 1., 1., 1., 1.])/np.sqrt(8)
R = 2*np.outer(v, v)-np.eye(5)
C = (np.eye(5)-1j*R)/2
J = C[:, 3]
r = np.eye(5)[3]


def mat(a, x):
    return (a @ x.reshape(len(a), -1)).reshape(x.shape)


def onsite(u):
    return -CHI @ (u*plus[3]+np.conj(u)*(I-plus[3]))


def reflection(x, field, clock):
    # Shape (route, spin, x, y, z, column). Link phases label departure
    # sites, so the adjoint multiplies by conjugate phase after shifting.
    out = np.empty_like(x)
    out[0] = mat(CHI, x[0])
    for j, g in enumerate(plus[:3]):
        u = x[j+1]
        phase = field[j][:, :, None, None]
        f = np.roll(phase*u, 1, axis=j+1)
        b = phase.conj()*np.roll(u, -1, axis=j+1)
        out[j+1] = mat(-CHI@g, f)+mat(-CHI@(I-g), b)
    out[4] = (clock[:, None]*mat(-CHI@plus[3], x[4])
              + clock.conj()[:, None]*mat(-CHI@(I-plus[3]), x[4]))
    return out


def hop(x, field, clock):
    return mat(C, x+1j*reflection(x, field, clock))


def transverse(field):
    # Independent assembly by matrix entries.
    nx, ny = field[0].shape
    b = 4*np.eye(nx*ny, dtype=complex)
    for j in (0, 1):
        t = np.zeros_like(b)
        for x, y in np.ndindex(nx, ny):
            p = (x+int(j == 0)) % nx
            q = (y+int(j == 1)) % ny
            t[p*ny+q, x*ny+y] = field[j][x, y]
        check(t.conj().T@t, np.eye(len(t)))
        b -= (t+t.conj().T)/2
    return b


def prediction(a, field, left, right, equal_sine):
    b = transverse(field)
    e = np.eye(len(b))
    h = e
    for j in range(1, a):
        z = (b-left[j].real*e)/64
        h = z@z@h
    phase = left[a]-right[a]
    if equal_sine:
        assert phase.imag == 0 and phase.real != 0
        k = (-1j*phase.real/256)*(b@h)[0, 0]
        spin = plus[2]
    else:
        assert phase.imag != 0
        k = (phase.imag/64)*h[0, 0]
        spin = G[3]@CHI@plus[2]
    return k*np.kron(np.outer(J, r), spin), abs(k)/np.sqrt(2)


def anchor(field, clock, sign):
    """Return only the point part of a compact common eigenvector.

    The completion on the four transverse neighbours is proof equipment.
    It never enters the launch. Its squared overlap with the normalized
    point vector is at least 3/5.
    """
    nx, ny = field[0].shape
    u = np.zeros((5, 4, nx, ny, len(clock), 1), complex)
    a = u[:, :, 0, 0, 0, 0]
    def subspace(s):
        val, basis = np.linalg.eigh(sign*s)
        check(val, np.array([-1, -1, 1, 1]))
        return basis[:, 2:]
    f, g = subspace(CHI), subspace(onsite(clock[0]))
    if clock[0] == -1:
        a[0] = f[:, 0]
        a[4] = -2*a[0]
    else:
        link = np.column_stack((2*f, g))
        # The weakest two singular values coincide. Select a fixed
        # direction in that plane to make the printed values reproducible.
        lam, left = np.linalg.eigh(link@link.conj().T)
        check(lam[0], lam[1])
        y = (left[:, :2] @ left[:, :2].conj().T)[:, 0]
        assert np.linalg.norm(y) > 1.e-5
        y /= np.linalg.norm(y)
        def cancel(site, target):
            coeff = np.linalg.solve(link, target)
            site[0] = f @ coeff[:2]
            site[4] = g @ coeff[2:]
        cancel(a, y)
        a[1] = a[2] = -y/2
        u[1:3] += sign*reflection(u, field, clock)[1:3]
        for p, q in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            site = u[:, :, p, q, 0, 0]
            cancel(site, -site[1]-site[2])
    check(v @ u.reshape(5, -1), 0.)
    check(reflection(u, field, clock), sign*u)
    check(hop(u, field, clock), (1j if sign == 1 else 1)*u)
    assert np.linalg.norm(a)**2 >= (3/5-1e-12)*np.linalg.norm(u)**2
    return a.ravel()/np.linalg.norm(a)


def readout(base, diff, predicted, size, u):
    """Local quadratures, with zero assigned to absence at the point."""
    x = np.kron(r, I[:, 0])
    y = predicted@x/size
    check(np.linalg.norm(y), 1.)
    check(np.vdot(u, y), 0.)
    check(np.vdot(u, x), 0.)
    check(diff@u/size, 0., 1.e-8)
    alpha = np.vdot(u, base@u)
    assert abs(alpha) >= .2-1e-11
    def contrast(s):
        w = (x+s*u)/np.sqrt(2)
        b, d = base@w, diff@w
        # Difference of the two complex quadrature means, evaluated
        # without subtracting nearly equal probabilities.
        return 2*(np.vdot(y, d)*np.vdot(b+d, u)
                  + np.vdot(y, b)*np.vdot(d, u))
    got = contrast(1)-contrast(-1)
    check(got/(2*size), alpha.conjugate(), 1.e-8)
    assert abs(got) >= (.4-1.e-10)*size
    return abs(alpha)


def run(a, equal_sine, mu, gauged):
    nx, ny, nz = 3, 4, 2*a+3
    field = np.ones((3, nx, ny), complex)
    if gauged:
        x, y = np.indices((nx, ny))
        field[0] = np.exp(1j*(.23*x-.37*y))
        field[1] = np.exp(1j*(.41*x+.17*x*y))
    right = np.exp(1j*(.23*np.arange(nz)+.31))
    right[0] = mu
    left = right.copy()
    left[a] = -right[a].conjugate() if equal_sine else np.exp(-.37j)
    expected, size = prediction(a, field, left, right, equal_sine)
    n = 4*a if equal_sine else 4*a-1
    w = np.zeros((5, 4, nx, ny, nz, 20), complex)
    w[:, :, 0, 0, 0, :] = np.eye(20).reshape(5, 4, 20)
    d = np.zeros_like(w)
    # Track d = W_left^t - W_right^t acting on the point. The common
    # propagation is not subtracted. Inject the difference at z=a only.
    delta = 1j*onsite(left[a]-right[a])
    for t in range(1, n+1):
        inject = mat(delta, w[4, :, :, :, a, :])
        d = hop(d, field, left)
        d[:, :, :, :, a, :] += C[:, 4, None, None, None, None]*inject
        w = hop(w, field, right)
        if t < 2*a:
            check(d, 0.)
        point = d[:, :, 0, 0, 0, :].reshape(20, 20)
        if t < n:
            check(point/size, 0., 1.e-8)
    for s in (w, w+d):
        m = s.reshape(-1, 20)
        check(m.conj().T @ m, np.eye(20))
    check(point/size, expected/size, 1.e-8)
    check(np.linalg.svd(point/size, compute_uv=False),
          np.array([1., 1.]+[0.]*18), 1.e-8)
    k = w[:, :, 0, 0, 0, :].reshape(20, 20)
    lower = min(readout(k, point, expected, size, anchor(field, left, sign))
                for sign in (-1, 1))
    print("%2d %3d  %-6s  %-5s  %.7e   %.7f" %
          (a, n, "cos" if equal_sine else "sin",
           "flux" if gauged else "plain", size, lower))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization.")
    for j, g in enumerate(G):
        check(g@CHI, -CHI@g)
        for k, f in enumerate(G):
            check(g@f+f@g, 2*I if j == k else 0)
    print("Complete 20 by 20 point echo on a periodic 3 by 4 transverse grid")
    print(" a tick  branch  links  echo norm      smaller reference magnitude")
    for a in (1, 2, 3, 4, 5, 8, 10):
        mu = -1 if a == 2 else np.exp(1j*(.37 if a < 8 else 2.7))
        for equal in (False, True):
            run(a, equal, mu, (a+int(equal))%2 == 1)
    print("Both compact signs, rank two, vanishing earlier echoes and local quadratures passed")
