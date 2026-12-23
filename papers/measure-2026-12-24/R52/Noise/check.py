"""Finite occupation-basis checks. Python 3, NumPy, no other dependencies.

The independent calculation constructs each Slater state by signed creations
and each many-body observable by creation after annihilation. The state builder
and many-body matrices use neither determinants nor one-particle covariances.
"""

from itertools import combinations, product
from math import comb, pi
import numpy as np

if not __debug__:
    raise RuntimeError("Please enable Python assertions")


def sign(mask, k):
    return -1 if (mask & ((1 << k) - 1)).bit_count() % 2 else 1


def action(B, mask):
    """One column of dGamma(B x I), modes ordered (0+,0-,1+,1-,...)."""
    for j in range(2 * len(B)):
        if not (mask >> j) & 1:
            continue
        rest = mask ^ (1 << j)
        for i in range(j % 2, 2 * len(B), 2):
            z = B[i // 2, j // 2]
            if z and not (rest >> i) & 1:
                yield rest | (1 << i), sign(mask, j) * sign(rest, i) * z


class Sector:
    def __init__(self, d, n):
        self.index = {sum(1 << k for k in bits): i
                      for i, bits in enumerate(combinations(range(2 * d), n))}

    def lift(self, B):
        A = np.zeros((len(self.index),) * 2, complex)
        for mask, j in self.index.items():
            for out, z in action(B, mask):
                A[self.index[out], j] += z
        return A

    def state(self, packets, labels):
        psi = {0: 1}
        for u, flavor in reversed(list(zip(packets.T, labels))):
            new = {}
            for mask, z in psi.items():
                for a, amp in enumerate(u):
                    k = 2 * a + flavor
                    if amp and not (mask >> k) & 1:
                        dest = mask | (1 << k)
                        new[dest] = new.get(dest, 0) + z * amp * sign(mask, k)
            psi = new
        vec = np.zeros(len(self.index), complex)
        for mask, z in psi.items():
            vec[self.index[mask]] = z
        assert abs(np.vdot(vec, vec) - 1) < 1e-12
        return vec


def exponential(B, t):
    ev, U = np.linalg.eigh(B)
    return (U * np.exp(t * ev)) @ U.conj().T


def random_checks():
    rng = np.random.default_rng(52017)
    sector = Sector(6, 3)
    errors = np.zeros(3)
    for trial in range(4):
        def matrix():
            return rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
        U = np.linalg.qr(matrix())[0][:, ::2]
        B, C = matrix(), matrix()
        B, C = (B + B.conj().T) / 4, (C + C.conj().T) / 4
        X, Y = sector.lift(B), sector.lift(C)
        b, c = (U.conj().T @ M @ U for M in (B, C))
        E = exponential(X, 0.21)
        K = U.conj().T @ exponential(B, 0.21) @ U
        outside = np.trace(U.conj().T @ B @ (np.eye(6) - U @ U.conj().T) @ C @ U)
        for labels in product(range(2), repeat=3):
            v = sector.state(U, labels)
            x, y = X @ v, Y @ v
            mean = np.vdot(v, x)
            cov = np.vdot(x, y) - mean * np.vdot(v, y)
            cut = np.not_equal.outer(labels, labels)
            predicted = outside + np.sum(cut * b * c.T)
            mgf = np.linalg.det(K * (~cut))
            errors = np.maximum(errors, [abs(mean - np.trace(b)),
                                         abs(cov - predicted),
                                         abs(np.vdot(v, E @ v) - mgf)])
    assert max(errors) < 2e-12
    print("32 complex Slater tests in dimension 220. Max absolute errors")
    print("mean, ordered covariance, exponential moment:", *(f"{x:.3e}" for x in errors))


def moment(A, psi, power):
    v = psi
    for _ in range(power):
        v = A @ v
    return np.vdot(psi, v).real


def pressure_series(R, H0, H1, v, order):
    """Coefficients of <R^2> from i psi'=(H0+t H1) psi in the Fock sector."""
    terms = [v]
    for k in range(1, order + 1):
        prev = H0 @ terms[k - 1]
        if k >= 2:
            prev += H1 @ terms[k - 2]
        terms.append(prev / (1j * k))
    images = [R @ t for t in terms]
    return np.array([sum(np.vdot(images[j], images[k-j]) for j in range(k+1)).real
                     for k in range(order+1)])


def paths():
    print("Endpoint pairs, unit bonds. Differences from all equal labels")
    print("distance   first moment order   moment gap    t^(2r) pressure numerator gap")
    for r in (1, 2, 3, 4, 5):
        d = r + 1
        edges = np.ones(r)
        J = np.diag(edges, 1) + np.diag(edges, -1)
        S = np.diag([0] + [1] * (r - 1) + [0])
        sec = Sector(d, 2)
        B, M = sec.lift(J), sec.lift(S)
        u, v = [sec.state(np.eye(d)[:, [0, r]], (0, f)) for f in (0, 1)]
        diffs = [moment(B, v, k) - moment(B, u, k) for k in range(1, 2*r+1)]
        assert diffs[:-1] == [0] * (2*r-1) and diffs[-1] == comb(2*r, r)
        if r == 1:
            print(f"{r:8d} {2*r:20d} {diffs[-1]:12.0f}    visible at launch")
            continue
        # A scalar shift of R drops from variance and changes only a global phase.
        # m=1, b(0)=1, 1/b(t)=1-t/3.
        def coefficients(state):
            return pressure_series(B, M+B, -B/3, state, 2*r)
        series = coefficients(v) - coefficients(u)
        target = 8 / np.prod(np.arange(1, r+1))**2 if r % 2 == 0 else 0.0
        assert max(abs(series[:-1])) < 2e-12 and abs(series[-1] - target) < 2e-12
        print(f"{r:8d} {2*r:20d} {diffs[-1]:12.0f} {series[-1]:26.10g}")
        if r == 2:
            a = np.zeros_like(J)
            a[0, 1] = a[1, 0] = 1
            X, Y = sec.lift(a), sec.lift(J-a)
            for z, result in ((u, 0), (v, 2)):
                assert abs(np.linalg.norm(X @ Y @ z)**2 - result) < 1e-12


def mirror():
    bonds = np.sqrt(np.arange(1, 6) * np.arange(5, 0, -1))
    J = np.diag(bonds, 1) + np.diag(bonds, -1)
    sec = Sector(6, 3)
    B = sec.lift(J)
    initial = np.eye(6)[:, ::2]
    all_equal = sec.state(initial, (0, 0, 0))
    ref = moment(B, all_equal, 4)
    print("Six-orbital chain. All eight launch variances = 35")
    for labels in product(range(2), repeat=3):
        v = sec.state(initial, labels)
        assert abs(moment(B, v, 2) - 35) < 1e-12
        diff = moment(B, v, 4) - ref
        target = 240 * (labels[0] != labels[1]) + 432 * (labels[1] != labels[2])
        assert abs(diff - target) < 1e-9
        if labels[0] == 0:
            print(" ", "".join("+-"[k] for k in labels), "fourth cumulant gap", round(diff))
    print("Local parity test on output modes 5 and 3, fair independent signs")
    for t in (1.36, pi / 2):
        packets = exponential(J, -1j*t)[:, ::2]
        eta = abs(packets[5, 0] * packets[3, 1])**2
        score = theory = 0.0
        for phase in (1, 1j, -1, -1j):
            w = (np.eye(6)[5] + phase * np.eye(6)[3]) / np.sqrt(2)
            N = sec.lift(np.outer(w, w.conj()))
            weights = abs(w.conj() @ packets)**2
            theory += (0.5 + weights[0]*weights[1]) / 4
            for labels in product(range(2), repeat=3):
                v = sec.state(packets, labels)
                # The projector on N=1 is N(2-N).
                nv = N @ v
                odd = (2*np.vdot(v, nv) - np.vdot(nv, nv)).real
                score += (odd if labels[0] == labels[1] else 1-odd) / 32
        lower = .5 + eta / 4
        assert abs(score - theory) < 2e-12 and lower-2e-12 <= score <= .75+2e-12
        print(f"  angle {t:.9f}, success {score:.10f}, lower bound {lower:.10f}")


def ring():
    n = 8
    R = np.diag(np.full(n, 3.0))
    for i in range(n):
        j = (i + 1) % n
        R[i, j] = R[j, i] = .5
    for labels in product(range(2), repeat=n):
        mask = sum(1 << (2*i + s) for i, s in enumerate(labels))
        y = {}
        for dest, weight in action(R, mask):
            y[dest] = y.get(dest, 0) + weight
        assert y.pop(mask) == 3*n
        walls = sum(labels[i] != labels[i-1] for i in range(n))
        assert sum(abs(t)**2 for t in y.values()) == walls / 2
    print("Eight-site ring, all 256 strings. Var(total R) = domain walls / 2.")

    # Three periodic cells, each with L,S. Include the positive scalar shift.
    sec = Sector(6, 3)
    R = 2 * np.eye(6)
    for i in range(6):
        R[i, i-1] = R[i-1, i] = 1
    B = sec.lift(R)
    H = B + sec.lift(np.diag([0, 1] * 3))
    inputs = np.eye(6)[:, ::2]
    base = sec.state(inputs, (0, 0, 0))
    base4 = moment(B, base, 4)
    baseline = pressure_series(B, H, -B/3, base, 4)
    for labels in product(range(2), repeat=3):
        walls = sum(labels[i] != labels[i-1] for i in range(3))
        v = sec.state(inputs, labels)
        assert moment(B, v, 4) - base4 == 6 * walls
        gap = pressure_series(B, H, -B/3, v, 4) - baseline
        assert np.max(abs(gap - [0, 0, 0, 0, 2*walls])) < 1e-9
    print("Three periodic L,S cells. Fourth moment gap = 6 per wall.")
    print("Pressure numerator variance gap at order four = 2 per wall.")


if __name__ == "__main__":
    random_checks()
    paths()
    mirror()
    ring()
