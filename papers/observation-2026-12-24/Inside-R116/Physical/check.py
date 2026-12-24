"""R116. Independent two-copy density matrix and mode checks."""
from math import pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def near(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-11, atol=2e-11)


def speeds(K):
    d = len(K)
    I = np.eye(d)
    J = np.roll(I, d // 2, axis=1)
    D, R = np.linalg.eigh(K)
    assert D.min() > 0
    T = R @ np.diag(np.sqrt(D)) @ R.T
    signed, U = np.linalg.eigh(T @ J @ T)
    W = np.linalg.solve(T, U)
    near(W.T @ K @ W, I)
    near(J @ K @ W, W @ np.diag(signed))
    near(W.T @ K @ J @ K @ W, np.diag(signed))
    assert np.count_nonzero(signed < 0) == d // 2
    # Annihilators take the momentum with the opposite sign to lambda.
    momentum = -np.sign(signed)
    near(-momentum * signed / abs(signed), np.ones(d))
    return abs(signed)


def test(v, beta, kappa, a=14.0):
    assert abs(kappa) < a
    d = len(v)
    p = np.exp(-beta * v)
    p /= p.sum()
    tau = np.diag(p)
    I = np.eye(d * d)
    S = I.reshape(d, d, d, d).transpose(1, 0, 2, 3).reshape(I.shape)
    F = np.diag((v[:, None] + v[None, :]).ravel())
    near(S @ F, F @ S)
    P = [(I + S) / 2, (I - S) / 2]
    inputs = [Q @ np.kron(tau, tau) @ Q for Q in P]
    near([np.trace(x) for x in inputs], [(1 + p @ p) / 2, (1 - p @ p) / 2])

    # Both rates are forward in time, with B evolving in both arms.
    arms = [np.kron(np.diag(np.exp(-1j * (a + sign * kappa) * v)),
                    np.diag(np.exp(-1j * a * v))) for sign in [1, -1]]
    ports = [(arms[0] + arms[1]) / 2, (arms[0] - arms[1]) / 2]
    near(sum(U.conj().T @ U for U in ports), I)
    flip = 0.0
    variation = 0.0
    for U in ports:
        outputs = [U @ x @ U.conj().T for x in inputs]
        delta = outputs[0] - outputs[1]
        near(delta @ F, F @ delta)
        variation += abs(np.linalg.eigvalsh(delta)).sum()
        for i in [0, 1]:
            flip += np.trace(P[1-i] @ outputs[i]).real
    optimal = (1 - variation) / 2
    near(flip, (1 - abs(p @ np.exp(1j * kappa * v))**2) / 2)
    near(optimal, (1 - (p @ abs(np.cos(kappa * v)))**2
                   - (p @ abs(np.sin(kappa * v)))**2) / 2)
    assert -2e-12 <= optimal <= flip + 2e-12
    if kappa >= 0 and kappa * max(v) <= pi / 2 + 1e-14:
        near(flip, optimal)
    return max(flip, 0), max(optimal, 0)


def report(name, result):
    print(f"{name}    swap flip {result[0]:.9f}    optimal error {result[1]:.9f}")


def thermal():
    # An explicit four-mode inversion using the purity measurements only.
    from numpy.polynomial import Polynomial as Poly
    target = np.array([0.1, 0.2, 0.3, 0.4])
    v = -np.log(target)
    Q = []
    S = np.eye(16).reshape(4, 4, 4, 4).transpose(1, 0, 2, 3).reshape(16, 16)
    s = {1: 1.0}
    for k in [1, 2, 4]:
        p = np.exp(-k * v)
        tau = np.diag(p / p.sum())
        q = np.trace(S @ np.kron(tau, tau))
        Q.append(q)
        s[2 * k] = q * s[k]**2
        near(s[2 * k], np.sum(target**(2*k)))
    assert Q[0] < Q[1] < Q[2]
    e2 = (1 - s[2]) / 2
    e3 = Poly([0, 1])
    e4 = e3 + (s[2] - e2 - e2 * s[2] - s[4]) / 4
    t = {1: 1, 2: s[2], 3: s[2] - e2 + 3 * e3, 4: s[4]}
    for k in range(5, 9):
        t[k] = t[k-1] - e2 * t[k-2] + e3 * t[k-3] - e4 * t[k-4]
    feasible = []
    for y in (t[8] - s[8]).roots():
        if abs(y.imag) > 1e-9:
            continue
        roots = np.roots([1, -1, e2, -y.real, e4(y.real)])
        if max(abs(roots.imag)) < 1e-9 and min(roots.real) > 0:
            feasible.append(np.sort(roots.real))
    assert len(feasible) == 1
    near(feasible[0], target)
    print("Thermal swap means at x = 1, 2, 4  " + "  ".join(f"{q:.9f}" for q in Q))
    print("Recovered mode weights  " + "  ".join(f"{p:.6f}" for p in feasible[0]))


def main():
    thermal()
    counter = speeds(np.diag([1.0, 0.25, 1.0, 1.0]))
    near(counter, [1, 0.5, 0.5, 1])
    U = np.diag(np.exp(-1j * counter[:2]))
    V = np.diag(np.exp(-1j * counter[3:1:-1]))
    near((U + V).conj().T @ (U + V) / 4, np.eye(2))
    print("Two reciprocal species with speeds 1 and 1/2, equal-time opposite momenta always bright")
    report("Two forward rates, same species", test(counter, 0, pi / 2))
    alias = test(np.array([1., 3.]), 0, pi / 2)
    near(alias, [0.5, 0.0])
    report("Correctable alias", alias)
    for eta in [0, 1, 6, 12]:
        v = sqrt(1 - eta / 48)
        result = test(np.array([1., v, 1., v]), 0, pi / 2)
        near(result, [(1 - np.sin(pi * v / 2)) / 4] * 2)
        report(f"Uniform two-species eta={eta}", result)
    report("Thermal two-species eta=12", test(np.array([1., v, 1., v]), 3, pi / 2))

    count = 0
    rng = np.random.default_rng(116)
    for d in [2, 4, 6]:
        for _ in range(5):
            R = rng.standard_normal((d, d)) / sqrt(d)
            v = speeds(R.T @ R + 0.4 * np.eye(d))
            for beta in [0, 0.8, 2.0]:
                for kappa in [0, pi / (2 * max(v)), pi / 2, 3.5, 12.7]:
                    test(v, beta, kappa)
                    count += 1
    print(f"{count} further comparisons of full density matrices with both formulas passed")


if __name__ == "__main__":
    main()
