"""R168, Wave.md. Finite checks only. Run python -B wavecheck.py."""

from itertools import product

import numpy as np

assert __debug__, "Replay needs assertions."
rng = np.random.default_rng(168)
I = np.eye(2, dtype=complex)
S = np.array([[[0, 1], [1, 0]],
              [[0, -1j], [1j, 0]],
              [[1, 0], [0, -1]]])
SPHERE = (0, 1, 2, 2, 1, 0)
GROUP = (0, 0, 1, 1, 2, 2)


def close(a, b, tol=3e-10):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def step(k, order):
    U = I
    for j in order:
        U = U @ (np.cos(k[j])*I - 1j*np.sin(k[j])*S[j])
    return U


def grad(k, order):
    c, s = np.cos(2*k), np.sin(2*k)
    a = np.prod(c)
    b = s*np.roll(c, 1)*np.roll(c, -1)
    if order == GROUP:
        a -= np.prod(s)
        b += c*np.roll(s, 1)*np.roll(s, -1)
    return 2*b/np.sqrt(1-a*a)


def spectra():
    # Direct product compared with scalar dispersions and exponential bounds.
    for k in rng.uniform(-np.pi, np.pi, (256, 3)):
        for order in (SPHERE, GROUP):
            U = step(k, order)
            close(U.conj().T @ U, I)
            close(np.linalg.det(U), 1)
            v = grad(k, order)
            if order == SPHERE:
                assert v @ v <= 4+1e-10
            else:
                assert max(v*v + np.roll(v*v, 1)) <= 4+1e-10
            for pair in range(3):
                y = rng.uniform(-0.35, 0.35, 3)
                if order == GROUP:
                    y[pair] = 0
                    H = np.arccosh(np.prod(np.cosh(4*y)))/2
                else:
                    H = np.arccosh(np.prod(np.cosh(2*y)))
                    close(np.max(abs(np.linalg.eigvals(step(1j*y, order)))), np.exp(H))
                    b = 2*np.linalg.norm(y)/np.sqrt(3)
                    assert H <= np.arccosh(np.cosh(b)**3)+1e-10
                z = k+1j*y
                V = step(z, order)
                a = np.prod(np.cos(2*z))
                if order == GROUP:
                    a -= np.prod(np.sin(2*z))
                close(np.trace(V)/2, a)
                assert np.max(abs(np.linalg.eigvals(V))) <= np.exp(H)+1e-10
    print("512 unitary and velocity checks, 1536 complex spectral bounds passed")
    for signs in product((-1, 1), repeat=3):
        for order in (SPHERE, GROUP):
            U = I
            for j in order:
                U = U @ ((I+signs[j]*S[j])/2)
            for t in range(1, 9):
                switches = (4*t if order == SPHERE else 3*t-1)
                close(np.linalg.norm(np.linalg.matrix_power(U, t), 2), 2.**(-switches/2))
    print("128 nonzero corner amplitudes agree with the overlap products")


def inverse_group(w):
    """w is half of the desired velocity. Returns k for the three rotations."""
    missing = np.sqrt(np.maximum(0, 1-w@w+w*w))
    if abs(w@w-1) < 1e-12:
        if np.count_nonzero(abs(w)>1e-12) == 1:
            return np.pi*w/8
        missing = w.copy()
        missing[np.argmax(abs(w))] *= -1
    r = np.tile(w, (3, 1))
    np.fill_diagonal(r, missing)
    k = np.empty(3)
    for j in range(3):
        a, b = r[(j+2) % 3], r[(j+1) % 3]
        # X maps vector missing z to vector missing y, and cyclically.
        k[j] = np.arctan2(np.cross(a, b)[j], a@b-w[j]**2)/4
    return k


def rays():
    for i in range(128):
        u = rng.normal(size=3)
        u /= np.linalg.norm(u)
        s = rng.uniform(.1, 5)
        A = (1-np.sum(u**4))/2
        B = np.prod(u**2)
        k = np.arctan(s*u)/2
        close(grad(k, SPHERE), 2*u/np.sqrt(1+A*s*s+B*s**4))
        for w in (u, u*.6, u/np.sqrt(1-min(u*u))):
            k = inverse_group(w)
            v = grad(k, GROUP)
            close(np.sign(v@w)*v, 2*w, tol=5e-8)
    k = np.full(3, np.pi/8)
    v = grad(k, GROUP)
    close(v, np.full(3, np.sqrt(2)))
    close(v@v, 6)
    print("128 spherical and 384 grouped inverse velocities passed")
    print("Grouped ray at k=(pi/8,pi/8,pi/8) has speed squared 6, spherical cap 4")


def fock():
    # Test optimal discrimination on two modes by tracing the other two out.
    # The first two bits of the occupation label form the receiver.
    subsets = [np.flatnonzero(x) for x in product((0, 1), repeat=4)]
    for _ in range(12):
        U, _ = np.linalg.qr(rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4)))
        V = np.array([[np.linalg.det(U[np.ix_(a, b)]) if len(a) == len(b)
                       else 0 for b in subsets] for a in subsets])
        close(V.conj().T@V, np.eye(16))
        q = np.linalg.norm(U[:2, 0])**2
        for p in (0, .1, .5, .93, 1):
            R = []
            for bit in (0, 1):
                a = np.array([1-bit, bit])
                for _ in range(3):
                    a = np.kron(a, [1-p, p])
                rho = (V*a)@V.conj().T
                R.append(np.trace(rho.reshape(4, 4, 4, 4), axis1=1, axis2=3))
            close(np.sum(abs(np.linalg.eigvalsh(R[1]-R[0])))/2, q)
    print("60 full four-mode Fock-space receiver trace distances passed")


def packet(t, W, k0, v, order):
    """Translated-mode probability. Shifted trapezoid rule, Fourier tails bounded."""
    n = np.rint(t*v).astype(int)
    N = 4*t + 2*W + 3
    assert N > 2*t+max(abs(n))+2*W
    x = np.arange(-W, W+1)
    amp = (1-(x/W)**2)**2
    amp /= np.linalg.norm(amp)
    # Keep a central block. 1 minus its mass bounds omitted amplitude.
    J = int(np.ceil(2*N/W))
    assert 2*J+1 <= N
    q = np.arange(-J, J+1)*2*np.pi/N
    p = abs(np.exp(-1j*np.outer(q, x))@amp)**2/N
    tail = max(0., 1-np.sum(p)**3)
    assert tail < .0002
    U = step(k0, order)
    _, C = np.linalg.eigh((U.conj().T-U)/(2j))
    chi = C[:, -1]
    weights = p*np.exp(1j*n[:, None]*q)
    plane = weights[0, :, None]*weights[1, None, :]
    total = 0j
    for q3, weight in zip(q, weights[2]):
        K = [k0[0]+q[:, None], k0[1]+q[None, :], k0[2]+q3]
        a, b = chi
        for j in reversed(order):
            c, s = np.cos(K[j]), -1j*np.sin(K[j])
            a, b = (c*a+s*(S[j, 0, 0]*a+S[j, 0, 1]*b),
                    c*b+s*(S[j, 1, 0]*a+S[j, 1, 1]*b))
        f = np.conj(chi[0])*a+np.conj(chi[1])*b
        # SU(2) power. sinc removes the singularity at zero phase.
        omega = np.arccos(np.clip(f.real, -1., 1.))
        assert np.max(omega) < np.pi-1e-4
        ratio = t*np.sinc(t*omega/np.pi)/np.sinc(omega/np.pi)
        total += weight*np.sum(plane*(np.cos(t*omega)+1j*ratio*f.imag))
    A = abs(total)
    return max(0., A-tail)**2, min(1., A+tail)**2


def transport():
    axis = np.array([1., 0, 0])
    diag = np.ones(3)/np.sqrt(3)
    for name, t, W, k, v, law in [
            ("axial sphere", 64, 20, axis*np.pi/4, axis*2, SPHERE),
            ("diagonal sphere", 64, 52, .26*diag, diag*2, SPHERE),
            ("diagonal grouped", 1024, 96, np.full(3, np.pi/8), diag*np.sqrt(6), GROUP)]:
        lo, hi = packet(t, W, k, v, law)
        assert lo > (.99 if law == GROUP else .7) and hi-lo < .001
        print(f"t={t}, radius {W:2d}, {name}: translated-mode probability {lo:.5f} to {hi:.5f}")
    y = .32/np.sqrt(3)
    H = np.arccosh(np.cosh(2*y)**3)
    n = int(round(t*np.sqrt(2)))
    bound = (2*t*np.exp(6*y + H*t - 3*y*(n-2*W)))**2
    assert bound < 1e-11
    print(f"Same last cubes under sphere, center ({n},{n},{n}): all mode transfer probabilities < 1e-11")
    print("Finite numerical examples, rounded for display. See Wave.md for asymptotics.")


if __name__ == "__main__":
    spectra()
    rays()
    fock()
    transport()
