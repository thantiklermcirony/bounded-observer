"""Direct linear algebra for the reservoir in Reservoir.md. Requires NumPy."""
from math import pi
import numpy as np
from numpy import kron
from check import X, Z, I, X1, X2, Z1, Z2, response, close


def evaluate(s, t, coupled, beta=5., g=.2):
    """Construct the adjoint generator and solve its stationary projection."""
    d = len(s)
    n = 4*d
    unit = np.eye(n)
    hidden = np.eye(d)
    left = kron(X1, hidden)
    h = (kron(Z1, s+t) + kron(Z2, s-t))/4 + g*left
    contacts = [kron(v, hidden) for v in (X1, X2, Z1, Z2)]
    if coupled:
        contacts += [kron(np.eye(4), v) for v in (X1, X2, Z1, Z2)]

    energies, vec = np.linalg.eigh(h)
    gaps = (energies[None, :] - energies[:, None]).round(9)
    # Column-major vectorization of A -> L(A).
    generator = -2j*pi*(kron(unit, h) - kron(h.T, unit))
    for contact in contacts:
        resolved = vec.conj().T @ contact @ vec
        for gap in np.unique(gaps):
            parts = np.where(gaps == gap, resolved, 0)
            if np.linalg.norm(parts) < 1e-11:
                continue
            jump = vec @ parts @ vec.conj().T
            prod = jump.conj().T @ jump
            term = (kron(jump.T, jump.conj().T)
                    - (kron(unit, prod)+kron(prod.T, unit))/2)
            generator += term/(1 + np.exp(-beta*gap))

    # Project -X1 onto the fixed operators along the range of L.
    lvec, sv, rvec = np.linalg.svd(generator)
    fixed = sv < 1e-8
    left_null, right_null = lvec[:, fixed], rvec.conj().T[:, fixed]
    overlap = left_null.conj().T @ right_null
    start = (-left).reshape(-1, order="F")
    output = right_null @ np.linalg.solve(overlap, left_null.conj().T @ start)
    output = output.reshape((n, n), order="F")
    eig = np.linalg.eigvals(generator)
    moving = eig[np.abs(eig) > 1e-8]
    if len(moving) != n*n-fixed.sum() or np.max(moving.real) >= -1e-8:
        raise AssertionError("unexpected non-decaying eigenvalue")

    u = hidden/2-(s@t+t@s)/4
    vals, v = np.linalg.eigh(u)
    fs, gs = np.array([response(x, beta, g) for x in vals]).T
    goal = (gs.sum()/fs.sum()*unit if coupled else
            kron(np.eye(4), (v*(gs/fs)) @ v.conj().T))
    close(output, goal, 2e-8)
    return fixed.sum(), -np.max(moving.real), np.trace(output).real/n


def main():
    print("beta=5 g=.2. Positive decay gaps use the selected rates and model units.")
    for name, s, t, expected in [
        ("separate", X1, X2, 4),
        ("shared", X1, Z1, 4),
        ("angled", X1, .6*kron(X, Z) + .8*Z1, 2),
    ]:
        for coupled in (False, True):
            fixed, decay, avg = evaluate(s, t, coupled)
            if fixed != (1 if coupled else expected):
                raise AssertionError("unexpected stationary space")
            label = "all sites" if coupled else "visible"
            print(f"{name:8} {label:9} fixed={fixed} gap={decay:.7f} m={avg:.7f}")
    print("PASS: six stationary operator predictions, including nontrivial hidden sectors")


if __name__ == "__main__":
    main()
