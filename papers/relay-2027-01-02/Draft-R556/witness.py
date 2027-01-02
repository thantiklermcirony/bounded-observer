"""Finite contact-transfer checks. Python 3.11+, NumPy and SciPy. No data files."""
from math import cos, pi, sin

import numpy as np
from scipy.linalg import eig_banded, eigh, eigh_tridiagonal, solve_banded


A, M = 2.0, 0.5
REF = 0.0
K_TEST = (-pi/3, pi/6, pi/3, pi/2, 2*pi/3, 5*pi/6)
OFFSETS = (-3+1j, -0.7+0.4j, 0.5j, 1.3+0.25j, 3.4+0.8j)
CAPS = (16, 48, 144)
PULLS = {
    "linear": lambda d: 3*d,
    "log": lambda d: 7*np.log1p(d),
    "falling": lambda d: -14/(1+d),
}
LEVELS, STEP, BETA = 5, 0.001, 0.5
GREEN_TOL, SPEED_TOL = 1e-10, 1e-7


def r2(k):
    return A*A + M*M + 2*A*M*cos(k)


def matrix(diag, k, beta=0.0):
    """Lower bands of H, retaining the complex phase of the first hop."""
    bands = np.zeros((2, len(diag)), dtype=complex)
    bands[0] = diag
    bands[0, 1] += beta*(1-cos(k))
    bands[1, :-1] = A
    bands[1, 0] += M*np.exp(-1j*k)
    return bands


def green(bands, z):
    """Direct complex linear solve, with no eigenvalue or transfer inputs."""
    op = np.zeros((3, bands.shape[1]), dtype=complex)
    op[0, 1:] = -bands[1, :-1].conj()
    op[1] = z - bands[0]
    op[2, :-1] = -bands[1, :-1]
    rhs = np.zeros(bands.shape[1])
    rhs[0] = 1
    return solve_banded((1, 1), op, rhs)[0]


def moments(bands):
    """Apply H three times, independently of the contact moment formulas."""
    state = np.zeros(bands.shape[1], dtype=complex)
    state[0] = 1
    out = []
    for _ in range(3):
        nxt = bands[0]*state
        nxt[1:] += bands[1, :-1]*state[:-1]
        nxt[:-1] += bands[1, :-1].conj()*state[1:]
        out.append(nxt[0])
        state = nxt
    return np.array(out)


def predict(diag):
    """Generate every held-out value before solving any held-out system."""
    v = diag[0]
    ref = matrix(diag, REF)
    assert np.array_equal(ref, matrix(diag, REF, BETA))
    energies, vectors = eig_banded(ref, lower=True)
    weights = abs(vectors[0])**2
    forecasts, velocities = {}, {}
    for shift in OFFSETS:
        z = v + shift
        g_ref = np.sum(weights/(z-energies))
        assert abs(g_ref-green(ref, z)) < GREEN_TOL
        for k in K_TEST:
            rho = r2(k)/r2(REF)
            forecasts[k, shift] = 1 / ((1-rho)*(z-v) + rho/g_ref)
    # Use only the reference eigenvalues, contact weights and known hop law.
    # In the reference eigenbasis, rescale just the contact-to-tail block.
    contact = np.sqrt(weights)
    coupling = (energies-v)*contact
    cross = np.outer(coupling, contact) + np.outer(contact, coupling)
    for k in K_TEST:
        scale = np.sqrt(r2(k)/r2(REF))
        replay = np.diag(energies) + (scale-1)*cross
        e, u = eigh(replay, subset_by_index=(0, LEVELS-1))
        mass = abs(contact @ u)**2
        velocities[k] = 2*A*M*sin(k)*(v-e)*mass/r2(k)
    return forecasts, velocities


def slopes(diag, k, beta):
    """Independent five-point derivative, using the gauged real matrix."""
    def levels(angle):
        b = matrix(diag, angle, beta)
        return eigh_tridiagonal(b[0].real, abs(b[1, :-1]),
                                eigvals_only=True, select="i",
                                select_range=(0, LEVELS-1))
    h = STEP
    return (levels(k-2*h)-8*levels(k-h)+8*levels(k+h)-levels(k+2*h))/(12*h)


def check(diag):
    v = diag[0]
    forecasts, velocities = predict(diag)
    for k in K_TEST:
        fixed, rival = matrix(diag, k), matrix(diag, k, BETA)
        fixed_m, rival_m = moments(fixed), moments(rival)
        assert np.array_equal(fixed_m[:2], rival_m[:2])
        assert abs(fixed_m[0]-v) < GREEN_TOL
        assert abs(fixed_m[1]-v*v-r2(k)) < GREEN_TOL
        delta = BETA*(1-cos(k))
        assert abs(rival_m[2]-fixed_m[2]-r2(k)*delta) < GREEN_TOL

        for shift in OFFSETS:
            z = v + shift
            pred = forecasts[k, shift]
            actual, changed = green(fixed, z), green(rival, z)
            assert abs(pred-actual) < GREEN_TOL
            assert abs(1/pred-1/actual) < GREEN_TOL
            # Direct second-site perturbation of the detached tail.
            tail = green(fixed[:, 1:], z)
            residual = -r2(k)*delta*tail**2/(1-delta*tail)
            assert abs(1/changed-1/pred-residual) < GREEN_TOL
            if k == pi/2 and shift == 0.5j:
                example = pred, changed

        for beta, bands in ((0., fixed), (BETA, rival)):
            energies, u = eig_banded(bands, lower=True)
            contact = (2*A*M*sin(k)*(v-energies[:LEVELS])
                       * abs(u[0, :LEVELS])**2/r2(k))
            fd = slopes(diag, k, beta)
            extra = beta*sin(k)*abs(u[1, :LEVELS])**2
            assert np.max(abs(fd-contact-extra)) < SPEED_TOL
            if beta == 0:
                assert np.max(abs(fd-velocities[k])) < SPEED_TOL
            if k == pi/2:
                if beta == 0:
                    speeds = fd
                else:
                    speed_error = fd[0]-contact[0]
                    forecast_gap = fd[0]-velocities[k][0]
    assert speeds[0] > 0 and min(speeds[1:]) < 0
    assert abs(example[1]-example[0]) > 1e-3
    assert speed_error > 1e-3
    return example, speeds, speed_error, forecast_gap


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    print("K_ref=0. Example K=pi/2 and z=v+0.5i. All quantities synthetic.")
    print("pull     cap      G prediction       G rival              |gap|   extra term   slope miss")
    for kind, pull in PULLS.items():
        for cap in CAPS:
            diag = pull(np.arange(1, cap+1, dtype=float))
            (g, other), speeds, gap, miss = check(diag)
            print(f"{kind:8} {cap:3d}  {g: .6f}  {other: .6f}  "
                  f"{abs(other-g):.6f}   {gap:.6f}    {miss:.6f}")
        print("  largest cap, fixed tail slopes 1-5:", *(f"{s:.7f}" for s in speeds))
    n = len(PULLS)*len(CAPS)*len(K_TEST)
    print(n*len(OFFSETS), "held-out G and 1/G checks below", GREEN_TOL)
    print(n, "matching moment pairs and predicted third-moment differences")
    print(n*LEVELS, "fixed and", n*LEVELS, "corrected rival slope errors below", SPEED_TOL)
    print(n*LEVELS, "reference-only slope forecasts within", SPEED_TOL, "of finite differences")
    print("At pi/2 the rival raises the third moment by 17/8.")


if __name__ == "__main__":
    main()
