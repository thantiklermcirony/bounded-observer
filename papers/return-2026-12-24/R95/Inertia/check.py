"""R95 inertial models. Python + NumPy. Energies in gap units for the driven test."""
from collections import Counter
from fractions import Fraction as Q
from math import pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")

I2 = np.eye(2)
SIG = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def close(a, b, tol=2.e-12):
    np.testing.assert_allclose(a, b, rtol=tol, atol=tol)


def realify(U):
    return np.block([[U.real, -U.imag], [U.imag, U.real]])


def generators(d):
    def lift(H):
        return -1j*realify(1j*H) if d == 4 else np.pad(H, ((0, 1), (0, 1)))
    return [lift(h) for h in [I2]+SIG]


def rotation_test(d, A, B, lam):
    T = generators(d)
    eye = np.eye(d)
    g = eye.flatten()/sqrt(d)
    P = np.eye(d*d)-np.outer(g, g)
    tangent = np.array([P @ np.kron(t, eye) @ g for t in T])
    close(tangent.conj() @ tangent.T, np.diag([A, B, B, B]))
    # Branch holonomies measured by overlaps in the ground line, with closing link.
    def state(x):
        U = np.diag(np.exp(1j*x*np.array([1, 1] if d == 4 else [1, -0.])))
        W = realify(U) if d == 4 else np.diag([U[0, 0], 1, 1])
        return W.flatten()/sqrt(d)
    end = pi if d == 4 else 2*pi
    path = np.array([state(s) for s in np.linspace(0., end, 4097)])
    links = np.sum(np.roll(path, -1, axis=0).conj()*path, axis=1)
    phase = np.prod(links/abs(links))
    close(phase, -1 if d == 4 else np.exp(-2j*pi/3), 3.e-7)
    close(phase**6, 1., 2.e-6)
    # Rotating-frame diagonalization with a central tangent excitation shifted.
    u = tangent[0]/sqrt(A)
    for gap in (1., 2.):
        H = P+(gap-1)*np.outer(u, u.conj())
        inv = np.linalg.pinv(H, hermitian=True)
        J = tangent.conj() @ inv @ tangent.T
        close(J, np.diag([A/gap, B, B, B]))
        close(J[1, 1]/J[0, 0], lam*gap)
        for rates in ([1., 0., 0., 0.], [0., 0., 1., 0.], [.7, .4, -.3, .1]):
            drive = np.kron(np.tensordot(rates, T, axes=1), eye)
            action, work = 0., 0.
            eps = 1.e-4
            for sign in (-1, 1):
                values, vecs = np.linalg.eigh(H+sign*eps*drive)
                action -= values[0]/(2*eps**2)
                work += np.vdot(vecs[:, 0], H @ vecs[:, 0]).real/(2*eps**2)
            expected = np.array(rates) @ J @ rates
            close(action, expected, 2.e-7)
            close(work, expected, 2.e-7)
    print(d, 'PASS tangent metric, ground-line phase, six copies, 12 rotating-frame spectra')
    print('inertia ratio, then doubled central excitation energy', lam, 2*lam)


def exchange(d, A, B):
    T = generators(d)
    centered = [(t-np.eye(d)*np.trace(t)/d)/sqrt(norm) for t, norm in zip(T, [A, B, B, B])]
    F = realify(1j*I2) if d == 4 else np.diag([-1., -1., 1.])

    def project(x):
        y = (x+F @ x @ F.T)/2
        return (y-y.T)/2 if d == 4 else y-np.eye(d)*np.trace(y)/d

    # Project the first leg of the swap, using the complex-linear extension.
    microscopic = np.zeros((d*d, d*d))
    for e in np.eye(d*d).reshape(d*d, d, d):
        microscopic += d*np.kron(project(e), e.T)
    close(microscopic, sum(np.kron(t, t) for t in centered))
    close(microscopic.T, microscopic)
    onsite = sum(t @ t for t in centered)
    close(onsite, 4*np.eye(d) if d == 4 else np.diag([5., 5., 2.]))
    # Decompose N copies recursively, multiplicities included.
    reps = Counter({(0, 0): 1})
    for N in range(1, 13):
        nxt = Counter()
        for (n, l), count in reps.items():
            if d == 3:
                nxt[n, l] += count
            for k in ([n+1, n-1] if d == 4 else [n+1]):
                nxt[k, l+1] += count
                if l:
                    nxt[k, l-1] += count
        reps = nxt
        assert sum(v*(l+1) for (n, l), v in reps.items()) == d**N
        if N == 2:
            # Full two-site exchange spectrum before subtracting the central mean.
            expected = []
            for (n, l), count in reps.items():
                k = n if d == 4 else n-4/3
                selfsum = 8 if d == 4 else 4+3*n
                expected.extend([(k*k/A+l*(l+2)/B-selfsum)/2]*((l+1)*count))
            close(np.linalg.eigvalsh(microscopic), sorted(expected))
    modes = {(n if d == 4 else n-8, l) for n, l in reps}
    a, b = (Q(1), Q(1)) if d == 4 else (Q(2, 9), Q(2, 3))

    def single(k, l):
        assert (k, l) in modes
        return (k*k/a+l*(l+2)/b-48-(3*k if d == 3 else 0))/2

    def pair(k, l):
        return single(k, l)+single(-k, l)+48

    levels = [pair(k, l) for k, l in ((2, 0), (4, 0), (2, 2))]
    ground, high, split = levels
    ratio = (high-ground)/(split-ground)
    assert ratio == 3*b/(2*a)
    common = [(k, l) for k, l in modes if k > 0 and k % 2 == l % 2 == 0 and (-k, l) in modes]
    assert min(pair(k, l) for k, l in common) == ground
    print(d, 'PASS projected swap, full two-site spectrum, 12-site sectors')
    print('relative G A B in exchange units', *levels, 'gap ratio', ratio)


if __name__ == '__main__':
    for d, A, B in ((4, Q(1), Q(1)), (3, Q(2, 9), Q(2, 3))):
        rotation_test(d, float(A), float(B), int(B/A))
        exchange(d, float(A), float(B))
        for N in (1, 6000):
            print('copies', N, 'gaps / Delta', 6/(N*A), 4/(N*B))
