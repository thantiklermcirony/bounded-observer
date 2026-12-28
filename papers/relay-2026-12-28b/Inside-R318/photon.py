"""R318. Weak-source photon response of the pinned corner spins.
Python 3 and NumPy. No other project files needed.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

pi = np.pi


def check(a, b, tol=2e-10):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)


def lam(L):
    return 4*np.sin(pi/L)**2


def free(L, q):
    # The twist is placed on axis zero. The trace is invariant under
    # permutation of axes. The probed cosine itself is kept on axis zero.
    p = 2*pi*np.arange(L)/L
    d = 4*np.sin(p/2)**2
    return (4*np.sin((p+q)/2)**2)[:, None, None]+(d[:, None]+d)


def constant(L):
    return 1+np.sum(1/free(L, 0.).ravel()[1:])/L**3


def response(L, M, axis):
    assert M >= 3 and L >= 3
    q = 2*pi/(M*L)
    omega = 2*np.sin(q/2)
    d = free(L, q)
    probes = (d[1, 0, 0], d[-1, 0, 0]) if axis == 0 else (d[0, 1, 0],)*2
    terms = []
    for z in (omega, -omega):
        b = .5*sum(1/(x-z) for x in probes)
        denom = L**3 + np.sum(1/(d-z))
        terms.append(b-2*b*b/denom)
    return lam(L)*sum(terms)/2


def matrix(side, period, axis, q):
    # Real periodic larger box for q=0 or complex periodic part of a
    # single Bloch block for q nonzero. Same physical pin in every copy.
    coords = np.indices((side,)*3).reshape(3, -1)
    out = np.diag(np.all(coords % period == 0, axis=0)).astype(
        complex if q else float)
    I = np.eye(side)
    for j in range(3):
        shifted = np.roll(I, -1, axis=0)
        if j == axis and q:
            shifted = shifted*np.exp(1j*q)
        diff = shifted-I
        part = diff.conj().T@diff
        out += np.kron(np.eye(side**j), np.kron(part, np.eye(side**(2-j))))
    return out, coords


def direct_block(L, M, axis):
    q = 2*pi/(L*M)
    h, xyz = matrix(L, L, axis, q)
    w = 2*np.sin(q/2)
    u = np.sqrt(2/L**3)*np.cos(2*pi*xyz[0]/L)
    spec, vec = np.linalg.eigh(h)
    amp = abs(vec.conj().T@u)**2
    answer = lam(L)*np.sum(amp*spec/(spec**2-w*w))
    check(answer, response(L, M, axis))
    return answer


def supercell():
    # 27 pins in a real periodic array of side 9. One tangential magnetic
    # orientation couples to four of the twelve states on the lowest shell.
    L = M = 3
    side = L*M
    vol = side**3
    h, xyz = matrix(side, L, 0, 0.)
    en, vecs = np.linalg.eigh(h)
    q = 2*pi/side
    w = 2*np.sin(q/2)
    g = lam(L)/4
    f = np.sqrt(2)*np.cos(2*pi*xyz[0]/L)
    assert 0 < en[0] < w and np.min(abs(en-w)) > 1e-8
    S = np.zeros((4, 4), complex)
    for dr in (0, 1):
        for ds in (0, 1):
            phase = np.array([sgn*q*(xyz[j]-shift+.5)
                              for j, shift in ((0, dr), (2, ds))
                              for sgn in (1, -1)]).T
            b = vecs.T@(g*np.sqrt(w/(4*vol))*f[:, None]*np.exp(1j*phase))
            # Intermediate states with one flip and either zero photons
            # or a normalized pair. Spectator frequencies cancel on
            # subtracting the disconnected vacuum contribution.
            W = np.zeros((vol, 11, 4), complex)
            W[:, 0] = b
            row = 0
            for i in range(4):
                for j in range(i, 4):
                    row += 1
                    if i == j:
                        W[:, row, i] = np.sqrt(2)*b[:, i].conj()
                    else:
                        W[:, row, i] = b[:, j].conj()
                        W[:, row, j] = b[:, i].conj()
            denom = en[:, None, None] + w*np.array([-1]+[1]*10)[None, :, None]
            S -= W.reshape(-1, 4).conj().T@(W/denom).reshape(-1, 4)
            S += np.eye(4)*np.sum(abs(b)**2/(en[:, None]+w))
    coeff = np.array([response(L, M, a) for a in (0, 0, 2, 2)])
    check(S, -w*g/2*np.diag(coeff))
    print("27 pins per spin copy. Four-state shell block matches. "
          f"Parallel {S[0,0].real:.8f}, transverse {S[2,2].real:.8f}")


def static_matrix(L, M):
    """Three branches of static harmonic Maxwell, dense matrices."""
    g = lam(L)/4
    q = 2*pi/(L*M)
    z = 4*np.sin(q/2)**2
    I = np.eye(L)
    S = np.roll(I, -1, axis=0)
    D = S-I
    A = np.exp(1j*q)*S-I
    f = np.sqrt(2)*np.cos(2*pi*np.arange(L)/L)
    def roots(p):
        N = 1+p*f
        adj = np.roll(N, -1)
        n = (N+adj)/2
        h = N*adj/n
        N, n, h = map(np.diag, (N, n, h))
        def branch(K, W):
            return np.linalg.eigvalsh(np.sqrt(W)@K@np.sqrt(W))[0]/z
        return np.array([branch(A.conj().T@h@A, N),
                         branch(D.T@h@D+z*N, N),
                         branch(D@N@D.T+z*n, h)])
    def second(p):
        return (roots(p)+roots(-p)-2*roots(0))/(2*p**2)
    estimate = (4*second(1/128)-second(1/64))/3
    rem = z*(g-(1-g/2)*z)/(4*(g-z+z*z/4))
    target = np.array([-2-rem, -1-z/g, -1-(1-g)*z/g])
    check(estimate, target, 3e-7)


def low_photon():
    supercell()
    for L in (3, 4, 5):
        for M in (3, 4, 7):
            static_matrix(L, M)
        h, xyz = matrix(L, L, 0, 0.)
        f = np.sqrt(2)*np.cos(2*pi*xyz[0]/L)
        check(lam(L)*(f@np.linalg.solve(h, f))/L**3, 1.)
        gap = np.linalg.eigvalsh(h)[0]
        assert 1/((2*constant(L)-1)*L**3) <= gap <= 1/L**3
        for axis in (0, 1):
            for M in (3, 5, 13, 111):
                direct_block(L, M, axis)
    print("Nine static Maxwell fits, three branches each, within 3e-7.")
    L = 4
    gap = np.linalg.eigvalsh(matrix(L, L, 0, 0.)[0])[0]
    print("Fixed L=4 below the pin gap. M, photon / gap, parallel R, transverse R")
    for M in (256, 1024, 4096, 16384):
        ratio = 2*np.sin(pi/(L*M))/gap
        assert ratio < 1
        print(f"{M:5d} {ratio:.8f} {direct_block(L,M,0):.10f} "
              f"{direct_block(L,M,1):.10f}")


def moving_scales():
    print("Photon near lambda/2 and 3 lambda/2. L, M, photon / lambda, "
          "transverse R, 1/(1-ratio^2)")
    for L in (32, 64, 128):
        for r in (.5, 1.5):
            M = round(pi/(L*np.arcsin(r*lam(L)/2)))
            value = response(L, M, 1)
            ratio = 2*np.sin(pi/(L*M))/lam(L)
            print(f"{L:3d} {M:3d} {ratio:.8f} {value:.8f} {1/(1-ratio**2):.8f}")
            if L == 128:
                assert abs(value-1/(1-ratio**2)) < .1
    print("Near first nonzero unpinned band. L, M below, R below, M above, R above")
    for L in (48, 64, 96, 128):
        a = int(np.ceil(L/(2*pi)))+3
        b = int(np.floor(L/(2*pi)))-3
        below, above = (response(L, M, 1) for M in (a, b))
        assert below > 1 and above < 0
        print(f"{L:3d} {a:3d} {below:.8f} {b:3d} {above:.8f}")
    print("Near pinned mode. L, target detuning, M, photon / lambda, R, limiting R")
    for L in (16, 32, 64, 128):
        A = constant(L)
        for xi in (-1., 1.):
            M = round(2*pi*L**2*(A-xi/(lam(L)*L**3)))
            ratio = 2*np.sin(pi/(L*M))/lam(L)
            value = response(L, M, 0)
            print(f"{L:3d} {xi:+.0f} {M:7d} {ratio:.8f} {value:.8f} {1-1/xi:.1f}")
            if L == 128:
                assert abs(value-(1-1/xi)) < .1


if __name__ == "__main__":
    low_photon()
    moving_scales()
