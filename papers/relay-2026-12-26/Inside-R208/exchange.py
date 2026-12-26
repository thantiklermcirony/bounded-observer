"""Finite algebra checks for Exchange.md. NumPy only. No simulated QFT."""
import numpy as np


def evolve(H, t):
    x, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * x * t)) @ v.T.conj()


def off_shell(tau, delta, strength):
    # Two resonant states and a detuned excitation, in its rotating frame.
    g = np.pi / (2 * tau)
    H = np.array([[0., g, strength * g], [g, 0., 0.], [strength * g, 0., delta]])
    return np.linalg.norm(evolve(H, tau)[:, 0] - np.array([0., -1j, 0.]))


def pulse(d, residue, P, size):
    # In the residue sector the oscillator occupation n fixes the register
    # as (residue-n) mod d. The raising matrix element depends on this label.
    n = np.arange(size - 1)
    step = np.sqrt(n + 1.)
    sign = np.where((residue - n) % d == 1, 1., -1.)
    plus = np.diag(step, 1) + np.diag(step, -1)
    minus = np.diag(step * sign, 1) + np.diag(step * sign, -1)
    exchange = (plus + minus) * .5
    if residue == 0:
        assert np.linalg.norm(exchange[:, 0]) == 0.
    else:
        assert exchange[1, 0] == 1. and exchange[2, 1] == 0.
    alpha = np.pi / (2 * P)
    A = evolve(plus, alpha / 4)
    B = evolve(minus, alpha / 2)
    return np.linalg.matrix_power(A @ B @ A, P)


def errors(d, P, size):
    e = np.eye(size)
    v = pulse(d, 0, P, size)[:, 0]
    w = pulse(d, 1, P, size)[:, :2]
    vacuum = np.linalg.norm(v - e[:, 0])
    transfer = np.linalg.norm(w + 1j * e[:, [1, 0]], ord=2)
    click = np.linalg.norm(v[d-1::d]) ** 2
    assert abs(np.vdot(v, v)-1.) < 1.e-11
    assert np.linalg.norm(w.T.conj() @ w - np.eye(2)) < 1.e-11
    return np.array([vacuum, transfer, click])


def main():
    print("Integrated pulse area pi/2, unwanted detuning +1 and relative coupling 0.7.")
    print("duration   error norm   duration x error")
    for tau in (8., 32., 128., 512., 2048.):
        err = off_shell(tau, 1., .7)
        print(f"{tau:8.0f}   {err:.7f}    {tau*err:.6f}")
        assert tau * err < 3.
    # The same carrier cannot reject a second exactly resonant state.
    assert off_shell(512., 0., .7) > .4
    print("The extra resonant state fails the rejection test, as expected.")
    print("Cyclic register d=9, symmetric drive layers, oscillator cutoffs 32 and 48.")
    print(" P    vacuum error   transfer error   P^3 x max(error)^2")
    for d in (3, 4, 6, 9, 17):
        for P in (1, 2, 4, 8, 16, 32):
            err = errors(d, P, 32)
            err2 = errors(d, P, 48)
            assert np.max(abs(err-err2)) < 1.e-10
            v, w, click = err
            assert max(v, w) * P**2 < 2.
            if d == 9:
                print(f"{P:2d}    {v:.7f}      {w:.7f}        {P**3 * max(v,w)**2:.7f}")
            if d == 17:
                assert click < 1.e-13
    print("30 oscillator comparisons passed. No bound on spacetime hardware cost.")
    # A normal shift pulse can be addressed by diagonal controls on copies
    # of an eigenlabel. Compare two ordered drives on a shared target.
    rng = np.random.default_rng(208)
    for d in (3, 5, 8):
        I = np.eye(d)
        for mode in (0, 1):
            R = np.roll(I, -1, axis=0)
            if mode:
                R = R @ np.diag(np.where(np.arange(d) == 1, 1., -1.))
            z, U = np.linalg.eig(R)
            assert np.linalg.norm(U.T.conj() @ U - I) < 1.e-10
            encode = np.zeros((d*d, d), complex)
            for j in range(d):
                encode[d*j+j] = U[:, j].conj()
            V = np.kron(encode, np.eye(3))
            direct = np.eye(3*d, dtype=complex)
            coded = np.eye(3*d*d, dtype=complex)
            for site, amp in enumerate((.3-.1j, -.5+.6j)):
                M = rng.normal(size=(3,3))
                C = (M + M.T)/2
                D = np.diag(2 * (amp*z).real)
                Z = np.kron(D, I) if site == 0 else np.kron(I, D)
                direct = evolve(np.kron(amp*R+amp.conjugate()*R.T, C), 1.) @ direct
                coded = evolve(np.kron(Z, C), 1.) @ coded
            assert np.linalg.norm(V @ direct - coded @ V) < 1.e-10
    print("Six two-site coherent register controls matched direct time ordering.")


if __name__ == "__main__":
    main()
