"""R501. Forward-only tests for one recurrent binary observable.

Run: python forward.py   (Python 3.10+ and NumPy)
All probabilities are computed on synthetic finite matrices. No finite-shot
inference is attempted. The numerical rank threshold is for these examples.
"""

from dataclasses import dataclass

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1.0, -1.0])
SIGNS = -1, 1
TOL = 2e-10


def check(actual, expected, what):
    np.testing.assert_allclose(actual, expected, atol=TOL, rtol=0,
                               equal_nan=False, err_msg=what)


def adj(M):
    return M.conj().T


@dataclass
class Device:
    A: np.ndarray
    rho: np.ndarray
    kraus: tuple

    def advance(self, state):
        """One forward Schrodinger step, including any spectator noise."""
        return sum(K @ state @ adj(K) for K in self.kraus)

    def validate(self):
        eye = np.eye(len(self.A))
        check(self.A, adj(self.A), "Hermitian probe")
        check(self.A @ self.A, eye, "sharp sign")
        check(sum(adj(K) @ K for K in self.kraus), eye, "trace preservation")
        check(self.rho, adj(self.rho), "Hermitian reference")
        check(np.trace(self.rho), 1, "normalization")
        if np.linalg.eigvalsh(self.rho).min() <= TOL:
            raise ValueError("The reference must be faithful.")
        check(self.advance(self.rho), self.rho, "stationarity")

    def trial(self, end, discard=None, pulse=False):
        """Start fresh. Record the first and last signs. Sum all middle branches.

        With pulse=True use a fair signed quarter turn at time 1 and score
        the product of the first sign, pulse sign and last sign.
        """
        if discard is not None and not 0 < discard < end:
            raise ValueError("The discarded measurement must be strictly inside.")
        if pulse and (discard is not None or end != 2):
            raise ValueError("Only the two-step pulse trial is used here.")
        eye = np.eye(len(self.A))
        projectors = {s: (eye + s * self.A) / 2 for s in SIGNS}
        commands = SIGNS if pulse else (1,)
        mass = score = 0.0
        for command in commands:
            for first, P in projectors.items():
                state = P @ self.rho @ P / len(commands)
                for t in range(1, end + 1):
                    state = self.advance(state)
                    if t == discard:
                        state = sum(Q @ state @ Q for Q in projectors.values())
                    if pulse and t == 1:
                        V = (eye - 1j * command * self.A) / np.sqrt(2)
                        state = V @ state @ adj(V)
                for last, Q in projectors.items():
                    p = np.trace(Q @ state @ Q)
                    if abs(p.imag) > TOL or p.real < -TOL:
                        raise ValueError("Invalid forward probability.")
                    mass += p.real
                    score += first * command * last * p.real
        check(mass, 1, "total forward probability")
        return score


def first_relation(g):
    """Recover the shift in the ordered basis X_0,...,X_{r-1} from pair data."""
    indices = np.arange(len(g))
    gram = g[np.abs(indices[:, None] - indices[None, :])]
    for r in range(1, len(g)):
        eigen = np.linalg.eigvalsh(gram[:r + 1, :r + 1])
        if eigen[0] < -TOL:
            raise ValueError("The measured pair table is not positive semidefinite.")
        if eigen[0] <= TOL:
            # The preceding principal submatrix is positive definite.
            G = gram[:r, :r]
            S = np.zeros((r, r))
            S[:, :-1] = np.eye(r)[:, 1:]
            S[:, -1] = np.linalg.solve(G, gram[:r, r])
            check(S.T @ G @ S, G, "isometry of the recovered shift")
            return S
    return None


def recover(device, g, S):
    """Use only the forward trial interface and the inferred shift."""
    r = len(S)
    moments = []
    for j in range(1, r + 1):
        # The columns of S^(j+1) represent X_{j+1},...,X_{j+r}.
        # This small real linear solve does not run the physical clock backward.
        coefficients = np.linalg.solve(np.linalg.matrix_power(S, j + 1), np.eye(r)[0])
        discarded = [device.trial(m, discard=j) for m in range(j + 1, j + r + 1)]
        moments.append(coefficients @ discarded)
    residuals = np.array(moments) - g[1:r + 1]**2
    if min(residuals) < -TOL:
        raise ValueError("Negative reconstructed variance.")
    return residuals, device.trial(2, pulse=True)


def audit(device, g, S, residuals, pulse):
    """Independent matrix checks. The forward reconstruction sees none of these."""
    A, rho = device.A, device.rho
    r = len(S)
    orbit = [A]
    for _ in range(len(g) - 1):
        orbit.append(sum(adj(K) @ orbit[-1] @ K for K in device.kraus))
    for n, probe in enumerate(orbit):
        check(probe @ probe, np.eye(len(A)), "the recurrent orbit consists of signs")
        coeff = np.linalg.matrix_power(S, n)[:, 0]
        check(probe, sum(c * B for c, B in zip(coeff, orbit[:r])), "operator forecast")
        check(g[n], np.trace(rho @ A @ probe).real, "uninterrupted pair")
    for j in range(1, r + 1):
        half = (A @ orbit[j] + orbit[j] @ A) / 2
        check(residuals[j - 1] + g[j]**2, np.trace(rho @ half @ half),
              "discarded-read recovery of the squared anticommutator")
    B, C = orbit[1:3]
    comm = B @ C - C @ B
    check(pulse, 0.25j * np.trace(rho @ (A @ comm + comm @ A)), "pulse score")
    if np.allclose(rho, np.eye(len(A)) / len(A), atol=TOL, rtol=0):
        check(pulse, -np.trace(A @ B @ C).imag / len(A), "tracial orientation")
        if max(residuals) <= TOL and abs(pulse) > TOL and r != 3:
            raise AssertionError("Oriented tracial Clifford span must have dimension 3.")


def rotation(theta):
    axis = (X + Y + Z) / np.sqrt(3)
    return np.cos(theta / 2) * I - 1j * np.sin(theta / 2) * axis


def reset_example(biased):
    """Oblique rotation on the sign factor. The other qubit is erased each tick."""
    U = rotation(np.arccos(0.25))
    factor = (I + (0.45 if biased else 0) * (X + Y + Z) / np.sqrt(3)) / 2
    weights = (0.7, 0.3) if biased else (0.5, 0.5)
    kraus = tuple(np.kron(adj(U), np.sqrt(weights[i]) * np.outer(I[i], I[j]))
                  for i in range(2) for j in range(2))
    device = Device(np.kron(X, I), np.kron(factor, np.diag(weights)), kraus)
    check(device.advance(np.kron(factor, Z)), np.zeros((4, 4)), "spectator erasure")
    return device


def classical_cycle():
    # Shift three independent fair bits. All reachable observables commute.
    U = np.zeros((8, 8))
    for i in range(8):
        U[(i >> 1) + 4 * (i & 1), i] = 1
    return Device(np.kron(Z, np.eye(4)), np.eye(8) / 8, (adj(U),))


def four_axes(biased):
    """An order-four Clifford cycle with an optional invariant odd bias."""
    axes = [np.kron(X, I), np.kron(Y, I), np.kron(Z, X), np.kron(Z, Y)]
    chirality = np.linalg.multi_dot(axes)
    U = np.eye(4)
    for a, b in zip(axes, axes[1:]):
        # Adjacent swaps compose to the cycle 0 -> 1 -> 2 -> 3 -> 0.
        U = U @ chirality @ (a - b) / np.sqrt(2)
    for j, A in enumerate(axes):
        check(U @ A @ adj(U), axes[(j + 1) % 4], "four-axis cycle")
    triples = [-1j * axes[j] @ axes[(j + 1) % 4] @ axes[(j + 2) % 4]
               for j in range(4)]
    odd = sum(triples) / 2
    check(odd @ odd, np.eye(4), "odd invariant")
    rho = (np.eye(4) + (0.6 if biased else 0) * odd) / 4
    return Device(axes[0], rho, (adj(U),))


def fmt(value):
    return f"{0 if abs(value) < TOL else value:.6f}"


def main():
    U = rotation(2 * np.pi / 3)
    cases = [
        # name, device, order, largest variance, pulse score
        ("two axes", Device(X, I / 2, ((X + Z) / np.sqrt(2),)), 2, 0, 0),
        ("oriented", Device(X, I / 2, (adj(U),)), 3, 0, -1),
        ("classical", classical_cycle(), 3, 1, 0),
        ("balanced", Device(np.kron(Z, X), np.eye(4) / 4, (np.kron(I, adj(U)),)), 3, 0, 0),
        ("reset", reset_example(False), 3, 0, -np.sqrt(5) / 4),
        ("reset biased", reset_example(True), 3, 0, -np.sqrt(5) / 4),
        ("four axes", four_axes(False), 4, 0, 0),
        ("four biased", four_axes(True), 4, 0, -0.3),
    ]
    tables = {}
    print("Forward probabilities. Fresh stationary input on every trial.")
    print("case            r         g1         g2         g3    max var      pulse")
    for name, device, order, variance, expected_pulse in cases:
        device.validate()
        g = np.array([device.trial(j) for j in range(13)])
        tables[name] = g
        S = first_relation(g)
        if S is None or len(S) != order:
            raise AssertionError(f"Wrong recurrence order for {name}.")
        residuals, pulse = recover(device, g, S)
        audit(device, g, S, residuals, pulse)
        check(max(residuals), variance, name + " variance")
        check(pulse, expected_pulse, name + " pulse")
        values = (*g[1:4], max(residuals), pulse)
        print(f"{name:15s} {order}" + "".join(f"{fmt(x):>11s}" for x in values))

    for left, right in (("oriented", "classical"), ("oriented", "balanced"),
                        ("reset", "reset biased"), ("four axes", "four biased")):
        check(tables[left], tables[right], f"{left} and {right} agree through lag 12")

    noisy = Device(Z, I / 2, (np.sqrt(0.8) * I, np.sqrt(0.2) * X))
    noisy.validate()
    g = np.array([noisy.trial(j) for j in range(13)])
    check(g, 0.6**np.arange(13), "contracting counterexample")
    if first_relation(g) is not None:
        raise AssertionError("A contracting table should not trigger this reconstruction.")
    print("PASS  Recovered variances match direct operator calculations.")
    print("PASS  Classical and oriented records agree through lag 12 before intervention.")
    print("PASS  Balanced orientations cancel. A biased four-axis state gives a pulse.")
    print("PASS  No singular extension through lag 12 for the contracting example.")
    print(f"Absolute tolerance {TOL:g}. Synthetic probabilities, no sampling noise.")


if __name__ == "__main__":
    main()
