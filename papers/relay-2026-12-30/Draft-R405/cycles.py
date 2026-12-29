"""Cycles.md. Deterministic synthetic checks. Run with Python 3.11 and NumPy."""
from math import cos, factorial, pi, sqrt
import numpy as np
from root import adj, assemble, close, components, eye, flow, frame, kron, squares, star


def wave(C, t):
    """cos(t sqrt(I-C)) via its real entire extension on Hermitian input."""
    x, Q = np.linalg.eigh(eye(len(C))-C)
    return (Q*np.cos(t*np.sqrt(x.astype(complex))))@adj(Q)


def records(C, t):
    W = wave(C, t)
    arrival = np.abs(W)**2
    a = np.sum(arrival, axis=0)
    close(2*a-1, np.diag(wave(C, 2*t)))
    return a, arrival


def gap(C, t):
    a, _ = records(C, t)
    return np.diag(wave(abs(C), 2*t)).real-(2*a-1)


def gauge(C, angles):
    z = np.exp(1j*np.array(angles))
    return z[:, None]*C*z.conj()[None, :]


def triangle(phi):
    H = np.zeros((3, 3), complex)
    H[0, 1], H[1, 2], H[2, 0] = .46, .42, .36*np.exp(1j*phi)
    return H+adj(H)


def chord_floor(C, t, root, tree):
    # Outward-oriented parent/child pairs, each parent visited before its child.
    n = len(C)
    P = np.zeros(n)
    P[root] = 1
    d = np.zeros(n, int)
    phase = np.ones(n, complex)
    known = {root}
    used = set()
    for i, j in tree:
        assert i in known and j not in known and abs(C[i, j]) > 0
        known.add(j)
        used.add(tuple(sorted((i, j))))
        d[j] = d[i]+1
        P[j] = P[i]*abs(C[i, j])
        phase[j] = phase[i]*C[i, j]/abs(C[i, j])
    assert len(known) == n
    result = 0.
    for i in range(n):
        for j in range(i+1, n):
            if (i, j) in used or abs(C[i, j]) == 0:
                continue
            z = phase[i]*C[i, j]*phase[j].conj()/abs(C[i, j])
            k = int(d[i]+d[j]+1)
            assert k >= 3
            coefficient = (2*t)**(2*k)/factorial(2*k)*(1-t*t/(k+.5))
            result += coefficient*P[i]*P[j]*abs(C[i, j])*abs(z-1)**2
    return result


def check_triangles():
    p = .46*.42*.36
    times = (.4, .75, 1.)
    angles = np.linspace(0., pi, 65)
    for t in times:
        old = None
        for phi in angles:
            C = triangle(phi)
            D = gap(C, t)
            close(gap(gauge(C, [.7, .3, -.8]), t), D)
            close(gap(C.conj(), t), D)
            if old is not None:
                change = cos(previous)-cos(phi)
                assert np.min(D-old) >= p*t**6*change/9-1e-13
            old, previous = D, phi
    # Recover the unsigned triangle angle from one return and the magnitudes.
    for phi in (.18, .85, 1.6, 2.97):
        observed = gap(triangle(phi), .86)[0]
        lo, hi = 0., pi
        for _ in range(50):
            mid = (lo+hi)/2
            if gap(triangle(mid), .86)[0] < observed:
                lo = mid
            else:
                hi = mid
        close((lo+hi)/2, phi, 1e-9)
    print("Triangle monotonicity and rephasing passed at 195 settings, all three roots.")
    print("One-time unsigned phase inversion passed at four angles.")


def recover(p, h):
    # Infer the three-port matrix up to diagonal gauge and conjugation.
    # X=I-cos(h sqrt(M)). Its diagonal and off-diagonal magnitudes are known.
    X = np.sqrt(p).astype(complex)
    np.fill_diagonal(X, 1-X.diagonal())
    radius = abs(X[0, 2])
    assert np.min(abs(X[np.triu_indices(3, 1)])) > 1e-8
    lo, hi = -1., 1.
    for _ in range(58):
        c = (lo+hi)/2
        X[0, 2] = radius*(c+1j*sqrt(1-c*c))
        X[2, 0] = X[0, 2].conjugate()
        lam, R = np.linalg.eigh(X)
        # Both determinant tests are affine in c, with opposite slopes.
        if lam[0] < 0:
            lo = c
        elif lam[-1] >= 2:
            hi = c
        elif np.sum(np.arccos(1-lam)**2) < 3*h*h:
            lo = c
        else:
            hi = c
    assert lam[0] > -1.e-10 and lam[-1] < 2.
    return eye(3)-(R*(np.arccos(np.clip(1-lam, -1., 1.))/h)**2)@adj(R)


def check_inversion():
    for phi in (.15, .71, 1.39, 2.2, 2.95):
        C = gauge(triangle(phi), [.7, .2, -.5])
        for h in (.5, .85, 1.):
            _, p = records(C, h)
            reconstructed = recover(p, h)
            close(abs(reconstructed), abs(C), 2e-9)
            for W in (C, reconstructed):
                z = W[0, 1]*W[1, 2]*W[2, 0]
                close(z.real/abs(z), cos(phi), 1e-8)
    print("Three-port inversion from arrivals alone passed at 15 single-time settings.")


def check_chords():
    C = np.zeros((6, 6), complex)
    tree = [(0, 1), (1, 2), (2, 3), (1, 4), (4, 5)]
    edges = tree+[(0, 2), (0, 4), (2, 5), (3, 5)]
    for k, (i, j) in enumerate(edges):
        C[i, j] = (.14+.012*k)*np.exp(.31j*(k+1))
    C += adj(C).copy()
    assert np.max(abs(C).sum(axis=1)) < 1
    worst = np.inf
    for t in np.linspace(.25, 1., 16):
        for scale in (0., .5, 1., 2.):
            W = gauge(abs(C)*np.exp(1j*scale*np.angle(C)), .57*np.arange(len(C)))
            lower = chord_floor(W, t, 0, tree)
            true = gap(W, t)[0]
            assert true >= lower-2e-13
            if scale == 0:
                close(true, 0.)
            else:
                assert lower > 0.
                worst = min(worst, true/lower)
    print(f"Four-chord tree inequality passed at 64 settings. Least positive ratio {worst:.6f}.")


def check_calibration():
    # Use a conservative symmetric interval around each simulated probability.
    C = triangle(.85)
    h, t, eps = .06, 1., 1e-9
    R = np.sum(abs(C)**2, axis=0)
    _, p = records(C, h)
    a, _ = records(C, t)
    sharp = h*h*np.sqrt(np.outer(1+R, 1+R))/12
    low = np.maximum(0., 2*np.sqrt(np.maximum(0., p-eps))/h**2-sharp)
    high = 2*np.sqrt(p+eps)/h**2+sharp
    for X in (low, high):
        np.fill_diagonal(X, 0.)
    assert (low <= abs(C)+1e-14).all() and (abs(C) <= high+1e-14).all()
    lo = np.diag(wave(low, 2*t)).real-(2*(a+eps)-1)
    hi = np.diag(wave(high, 2*t)).real-(2*(a-eps)-1)
    true = gap(C, t)
    assert (lo <= true).all() and (true <= hi).all() and min(lo) > 0
    print(f"Calibration at port zero: {lo[0]:.8f} <= {true[0]:.8f} <= {hi[0]:.8f}.")


def rival(z):
    z = np.array(z)/sqrt(12.)
    B = np.ones((6, 6))/6+.75*np.outer(z, z)
    O = np.zeros_like(B)
    return (2/3)*np.block([[O, B], [B, O]])


def realization(C):
    F, T = frame(2)
    m, n = len(F), len(C)
    lam, Q = np.linalg.eigh(eye(n)-C)
    assert min(lam) > 0
    sqrtM = (Q*np.sqrt(lam))@adj(Q)
    V = np.stack([kron(v, sqrtM) for v in star(m)])
    K = np.zeros_like(V[0])
    roots = eye((m+1)*n)[:, :n]
    mu, delta = squares(K, V, T, roots/sqrt(n))
    R = np.sum(abs(C)**2, axis=0)
    close([mu, delta], [1., (1+1/m)*np.mean(R)])
    H = assemble(F, K, V)
    for t in (.2, .83, 2.5):
        W = flow(H, t)
        B, _ = components(W, F, len(K))
        close(B@roots, roots@wave(C, t))
        close(np.sum(abs(B@roots)**2, axis=0), records(C, t)[0])
    return np.stack([np.sum(abs(Q[:, np.isclose(lam, k)])**2, axis=1)
                     for k in (1/3, 1/2, 1., 3/2, 5/3)])


def check_rivals():
    C = rival([2, 2, -1, -1, -1, -1])
    D = rival([2, -2, 1, 1, -1, -1])
    assert np.min(C[:6, 6:]) > 0
    assert D[0, 7]*D[7, 2]*D[2, 8]*D[8, 0] < 0
    weights = realization(C)
    close(np.sum(weights, axis=0), np.ones(12))
    close(weights, realization(D))
    for t in np.linspace(.05, 9., 39):
        close(records(C, t)[0], records(D, t)[0])
    close(gap(C, 1.), 0.)
    assert np.min(gap(D, 1.)) > 0.
    p, q = records(C, 1.)[1][7, 0], records(D, 1.)[1][7, 0]
    assert abs(p-q) > .001
    print("Connected rivals: all 12 launch spectral measures equal, both Hamiltonians checked.")
    print(f"Port 0 to port 7 joint probabilities at t=1: {p:.8f} and {q:.8f}.")
    print(f"Second rival deficits range from {min(gap(D, 1.)):.10f} to {max(gap(D, 1.)):.10f}.")


if __name__ == "__main__":
    check_triangles()
    check_inversion()
    check_chords()
    check_calibration()
    check_rivals()
    print("Synthetic calculations only.")
