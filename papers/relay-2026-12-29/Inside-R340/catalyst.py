"""R340. Autonomous exchange with two marked ports. Python 3 and NumPy."""
from math import pi, sqrt

import numpy as np

Z = np.diag([1., -1.])
X = np.array([[0., 1.], [1., 0.]])
tol = 2e-11


def block(e, k):
    return np.kron(e*Z, np.eye(len(k))) + np.kron(np.eye(2), k)


def read(h, t, d, e, name=None, check=True):
    # Order is ready(+,-), done(+,-), optional bridge. Each sign has d levels.
    n = 2*d
    vals, vecs = np.linalg.eigh(h)
    u = (vecs*np.exp(-1j*t*vals)) @ vecs.conj().T
    w = u[n:2*n, :n]
    x, y = w[d:, :d], w[:d, d:]
    r = (np.linalg.norm(x)**2+np.linalg.norm(y)**2)/n
    other = np.r_[0:n, 2*n:len(h)]
    loss = np.linalg.norm(u[other, :n])**2/n
    gamma = np.vdot(y, x)/d
    assert abs(gamma) <= r+tol and r+loss <= 1+tol
    # Difference of the two Bell projection probabilities, all launches counted.
    for phase in [1, 1j]:
        plus = np.linalg.norm(x + phase.conjugate()*y)**2/(4*d)
        minus = np.linalg.norm(x - phase.conjugate()*y)**2/(4*d)
        assert abs(plus-minus-(phase*gamma).real) < tol
    c = np.linalg.norm(h[n:, :n], 2)+np.linalg.norm(h[other, n:2*n], 2)
    left, right = 2*abs(e*gamma), c*sqrt(r*loss)
    if check:
        residual = h[n:2*n, n:2*n]@w-w@h[:n, :n]
        assert np.linalg.norm(residual) <= c*sqrt(n*loss)+tol
        assert left <= right+tol
    if name:
        print(f"{name:19} {d:2}   {loss:.6f}  {r:.6f}  {abs(gamma):.6f}  {left:.6f}  {right:.6f}")
    return loss, r, abs(gamma), left, right, x, y


def main():
    print("case                 D   leakage   exchange  |Gamma|   LHS       RHS")
    # A real noncommuting intermediate: both bridge states have carrier energy 1.
    bare = np.diag([0., 0., 0., 0., 1., 1.])
    v = np.zeros_like(bare)
    for i, j in [(0, 4), (3, 4), (1, 5), (2, 5)]:
        v[i, j] = v[j, i] = sqrt(3/8)
    assert abs(np.linalg.norm(v@bare-bare@v)-sqrt(3)) < tol
    loss, r, witness, *_ = read(bare+v, 2*pi, 1, 0, "bridge")
    assert loss < tol and abs(witness-1) < tol and abs(r-1) < tol

    # Detuned direct exchange. The leakage inequality is attained exactly.
    for e in [.25, 1., 3.]:
        h = np.block([[e*Z, X], [X, e*Z]])
        loss, r, witness, lhs, rhs, *_ = read(h, pi/(2*sqrt(1+e*e)), 1, e, f"detuned e={e}")
        assert abs(r-1/(1+e*e)) < tol and abs(witness-r) < tol
        assert abs(lhs-rhs) < tol and abs(loss+r-1) < tol

    # Mixed battery. Resonant exchange at all but the extremal battery labels.
    for d in [1, 2, 3, 5, 8, 16]:
        k = np.diag(2*np.arange(d))
        b = block(1., k)
        perm = np.arange(2*d)
        for i in range(d-1):
            perm[i], perm[d+i+1] = d+i+1, i
        swap = np.eye(2*d)[perm]
        h = np.block([[b, swap.T], [swap, b]])
        loss, r, witness, _, _, x, y = read(h, pi/2, d, 1, "mixed ladder")
        assert loss < tol and abs(r-(1-1/d)) < tol and witness < tol
        if d == 5:
            psi = np.ones(d)/sqrt(d)
            coherent = abs(np.vdot(y@psi, x@psi))
            assert abs(coherent-3/5) < tol
    print(f"Same five-level ladder with a coherent battery: |Gamma|={coherent:.6f}")
    # Wrong endpoint assumption: a static counterterm cancels the entire bare splitting.
    spoof = np.kron(X, X)
    loss, r, witness, *_ = read(spoof, pi/2, 1, 1, check=False)
    assert loss < tol and abs(witness-1) < tol
    print(f"Invalid endpoint compression with bare e=1: leakage={loss:.6f}, |Gamma|={witness:.6f}")

    rng = np.random.default_rng(340)

    def hermitian(n):
        z = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
        return (z+z.conj().T)/2

    for j in range(512):
        d = j % 5+1
        e = rng.uniform(-2., 2.)
        h = hermitian(4*d+3)
        h[:2*d, :2*d] = block(e, hermitian(d))
        h[2*d:4*d, 2*d:4*d] = block(e, hermitian(d))
        read(h, rng.uniform(.1, 4.), d, e)
    print("512 random Hermitian devices passed the port and interference inequalities.")


if __name__ == "__main__":
    main()
