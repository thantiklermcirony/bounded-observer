"""Small deterministic illustrations for Dynamics.md. Run with NumPy.
Floating-point checks, no simulation of sampled trials and no experimental data.
"""

import numpy as np


I = np.eye(2, dtype=complex)
X = I[::-1]
XX = np.kron(X, X)
plus = np.kron(I, (I + X) / 2)
start = np.kron(I[0], I[0])


def assert_close(left, right):
    np.testing.assert_allclose(left, right, atol=2e-12, rtol=0)


def projector(ket):
    return np.outer(ket, np.conjugate(ket))


def source_read(theta):
    """One source slot. The two clock outcomes are signs of X."""
    c, h = np.cos(theta), np.sin(theta)
    u = c * np.eye(4) - 1j * h * XX
    psi = u @ start
    assert_close(u.conj().T @ plus @ u, plus)
    assert_close(np.vdot(psi, plus @ psi), 0.5)

    # All four source matrix units are contractions.
    # Branch vectors are pulled back to the initial picture.
    ops = [np.kron(np.outer(a, b), I) for a in I for b in I]
    words = np.column_stack([u.conj().T @ op @ psi for op in ops])
    basis, sv, _ = np.linalg.svd(words)
    assert_close(sv, [c, c, h, h])
    dim = np.count_nonzero(sv > 1e-12)
    v = basis[:, :dim]
    lam = sv[dim-1] ** 2
    gap = np.linalg.norm(v.conj().T @ plus @ v - 0.5 * np.eye(dim), ord=2)
    assert_close(gap, 0.5 if theta else 0)
    assert dim == (4 if theta else 2)

    # Compute the source states by projection in the clock X basis.
    amp = psi.reshape(2, 2)
    rho_plus, rho_minus = (projector(amp @ ket) for ket in (I[0]+I[1], I[0]-I[1]))
    for rho in (rho_plus, rho_minus):
        assert_close(np.trace(rho), 1)
    values, vectors = np.linalg.eigh(rho_plus - rho_minus)
    assert_close(values, [-2*c*h, 2*c*h])
    guess_plus = np.kron(projector(vectors[:, -1]), I)
    win = guess_plus @ plus + (np.eye(4)-guess_plus) @ (np.eye(4)-plus)
    score = np.vdot(psi, win @ psi).real
    assert_close(score, 0.5+c*h)

    selected = np.kron(projector([h, -1j*c]), I) @ psi
    prob = np.vdot(selected, selected).real
    assert_close(prob, 2*h*h*c*c)
    if theta:
        assert_close(np.vdot(selected, plus @ selected)/prob, 1)
    print(f"{theta:.6f}   {dim}    {lam:.9f}   {gap:.6f}   {prob:.9f}   {score:.9f}")


def multiplicity():
    """One occupied block. At b=4 and r=2 an independent sharp draw fits."""
    # Basis order is source, hidden copy label, hidden Schmidt index.
    p = 0.3
    r = np.sqrt([p, 1-p])
    on_hidden = np.kron(projector(r), I)
    a = np.kron(I, on_hidden)
    b = np.eye(8)-a
    # C consists of both source states and all Schmidt indices at label 0.
    v = np.eye(8)[:, [0, 1, 4, 5]]
    for effect, weight in ((a, p), (b, 1-p)):
        assert_close(effect @ effect, effect)
        assert_close(v.conj().T @ effect @ v, weight*np.eye(4))
        assert np.linalg.matrix_rank(effect) == 4
    print("r=2 b=4    ranks 4 4    compressed probabilities 0.300000 0.700000")


def conditional_body():
    """A fair draw conditionally flips an input qubit."""
    k = [u/np.sqrt(2) for u in (I, X)]
    for op in k:
        assert_close(op.conj().T @ op, 0.5*I)
    z = np.diag([1., -1.])
    # Compare conditional mean Z for a body launched in |0>.
    means = [2*np.vdot(op @ I[0], z @ op @ I[0]).real for op in k]
    assert_close(means, [1, -1])
    print(f"Fair draw    conditional body Z   {means[0]:.6f} {means[1]:.6f}")


if __name__ == "__main__":
    print("angle      dim   frame_min     worst_TV   plus_herald   guess_all")
    for angle in (0., 0.001, 0.01, 0.1, np.pi/8, np.pi/4):
        source_read(angle)
    multiplicity()
    conditional_body()
