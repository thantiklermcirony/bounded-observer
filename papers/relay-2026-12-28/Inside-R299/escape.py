"""Passive vacuum survival. See Escape.md for the proofs.
Run with Python and NumPy. No data files or private inputs are used.
"""
from fractions import Fraction as F
from math import exp, pi, sqrt

import numpy as np


def close(x, y, tol=2e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0.)


def gram(a):
    idx = np.arange(len(a))
    lags = idx[None, :] - idx[:, None]
    vals = np.asarray(a)[abs(lags)]
    return np.where(lags >= 0, vals, vals.conj())


def verify_missing(a):
    """Factor the singular Gram matrix and evolve using the induced step."""
    ev, vec = np.linalg.eigh(gram(a))
    keep = ev > 2e-11
    assert abs(ev[0]) < 1e-10 and keep.sum() < len(a)
    orbit = np.sqrt(ev[keep, None]) * vec[:, keep].conj().T
    step = orbit[:, 1:] @ np.linalg.pinv(orbit[:, :-1])
    close(step.conj().T @ step, np.eye(keep.sum()))
    pos = origin = orbit[:, 0]
    for value in a:
        close(origin.conj() @ pos, value)
        pos = step @ pos


def wave(n, r):
    U = np.zeros((n+1, n+1), complex)
    s = sqrt(1-r*r)
    U[:2, 0] = r, s
    U[2:, 1:n] = np.eye(n-1)
    U[:2, n] = np.exp(.4j)*np.array([s, -r])
    close(U.conj().T @ U, np.eye(n+1))
    psi = np.eye(n+1)[:, 0]
    for j in range(1, n+1):
        psi = U @ psi
        close(psi[0], r**j)
        close(psi[1:j+1], s*r**np.arange(j-1, -1, -1))
        close(psi[j+1:], 0)
    close((U@psi)[0] - r**(n+1), np.exp(.4j)*(1-r*r))


def crossing(f, lo, hi):
    assert f(lo) >= -1.e-12 and f(hi) <= 1.e-12
    for _ in range(60):
        mid = .5*(lo+hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return .5*(lo+hi)


def thresholds(n, r):
    base = r**np.arange(n+1)
    T = gram(base)
    s = (-1.)**np.arange(n+1)
    eye = np.eye(n+1)
    def secular(h):
        return 1-h*s@np.linalg.solve(T+h*eye, s)
    h = crossing(secular, 0., 1.)
    alt = base.copy()
    alt[1:] -= h*s[1:]
    verify_missing(alt)
    if n >= 2:
        beta = r*h/(1-r*r+h)
        assert beta <= 1/6 and 4*beta*(1+beta**2)/(1-beta**2)**3 < 1
        A = np.linalg.inv(eye+h*np.linalg.inv(T))
        for i in range(n+1):
            for j in range(i+1, n+1):
                assert A[i, j] <= beta*min(A[i+1, j], A[i, j-1])+1.e-12

    def phase_test(eps=0., angle=pi):
        a = np.r_[1., np.exp(1j*angle)*np.sqrt(base[1:]**2+eps)]
        return np.linalg.eigvalsh(gram(a))[0]
    if phase_test() > 0:
        eps = crossing(phase_test, 0., 1.)
        angle = pi
    else:
        eps = 0.
        angle = crossing(lambda f: phase_test(0., f), 0., pi)
    witness = np.r_[1., np.exp(1j*angle)*np.sqrt(base[1:]**2+eps)]
    verify_missing(witness)
    close(max(abs(abs(witness)**2-base**2)), eps)
    if r == 0:
        close([h, eps], [1/n, 1/n**2])
    if r <= 1/3:
        assert eps > 0
    z = np.ones(n+1)
    close(z @ np.linalg.solve(gram(base**2), z), 1+n*(1-r*r)/(1+r*r))
    return h, eps


def weak_loss(k, delta=.001):
    """Solve the smooth loss equations after division by delta."""
    angles = (2*np.arange(k)+1)*pi/(2*k)
    v = np.full(k, 1/k)
    j = np.arange(1, 2*k+1)
    target = -np.expm1(j*np.log1p(-delta))/delta
    for _ in range(8):
        z = np.exp(1j*j[:, None]*angles)
        den = 1 - np.cos(angles)
        u = v/(2*den)
        S = (1-z) @ u
        loss = 2*S.real-delta*abs(S)**2
        Dv = (1-z)/(2*den)
        Da = u*(-1j*j[:, None]*z - (1-z)*np.sin(angles)/den)
        J = 2*((1-delta*S.conj())[:, None]*np.hstack((Dv, Da))).real
        if max(abs(loss-target)) < 1.e-11:
            break
        dv, da = np.split(np.linalg.solve(J, target-loss), 2)
        v += dv
        angles += da
    weights = np.r_[1-delta*sum(u), delta*u]
    assert min(weights) > 0 and min(angles) > 0 and max(angles) < pi
    a = np.exp(1j*np.outer(j, np.r_[0., angles])) @ weights
    close(abs(a)**2, (1-delta)**j, 1.e-12)
    close(np.linalg.matrix_rank(gram(np.r_[1., a]), tol=1.e-10), k+1)


def check_path():
    """Three spectral points implemented by a static three-site path."""
    w, t, u, v = (.53344679256469, .35182527705761,
                  -.45479632776363, 1.31669651151050)
    e = np.sqrt([w, t, 1-w-t])
    energies = -2*np.arctan([0., u, v])
    Q, _ = np.linalg.qr(np.column_stack([e, energies*e, energies**2*e]))
    K = Q.T @ np.diag(energies) @ Q
    close(K[0, 2], 0.)
    energies, V = np.linalg.eigh(K)
    a = np.exp(-1j*np.outer(np.arange(5), energies)) @ (V[0]**2)
    close(abs(a)**2, .75**(2*np.arange(5)), 1.e-12)
    assert abs(a[2]-a[1]**2) > .1
    print("Three-site example, static generator in tick units")
    for row in K:
        print(" ".join(f"{x if abs(x)>1.e-12 else 0.:11.7f}" for x in row))
    print("Four populations", " ".join(f"{p:.9f}" for p in abs(a[1:])**2))


def rational_example():
    """Banach fixed point certificate. Complex rationals are pairs."""
    w, t, u, v = map(F, (".53344679256469", ".35182527705761",
                         "-.45479632776363", "1.31669651151050"))
    C = np.array([[26508533, 52704896, 20722691, 81424526],
                  [5973043, -26770058, -42850502, -71057412],
                  [10234942, -17266162, 41821484, -44513218],
                  [-233418792, 484713341, -127119431, 162378251]],
                 dtype=object) * F(1, 10**8)
    one = np.array([F(1), F(0)], dtype=object)

    def power(x, n):
        a, b = (1-x*x)/(1+x*x), 2*x/(1+x*x)
        step = np.array([[a, -b], [b, a]], dtype=object)
        y = np.linalg.matrix_power(step, n) @ one
        deriv = np.array([-y[1], y[0]], dtype=object)*(2*n/(1+x*x))
        return y, deriv

    loss, J = [], []
    for j in range(1, 5):
        z, dz = power(u, j)
        y, dy = power(v, j)
        amp = w*one + t*z + (1-w-t)*y
        loss.append(amp@amp-F(9, 16)**j)
        J.append([2*(amp@p) for p in (one-y, z-y, t*dz, (1-w-t)*dy)])
    assert all(isinstance(x, F) for x in np.array(J).flat)
    assert all(isinstance(x, F) for x in loss)
    norm = lambda A: max(np.sum(abs(A), axis=1))
    radius = F(1, 10**8)
    assert min(w, t, 1-w-t) > 2*radius
    assert norm(C) < 11
    assert max(abs(C @ loss)) < radius/10
    assert norm(np.eye(4, dtype=int)-C@J) < F(1, 10**4)
    assert F(1, 10**4) + 11*4096*radius < F(1, 1000)

    def pd(h):
        # Schur elimination at the alternating perturbation.
        M = [[F(3, 4)**abs(i-j) - (h*(-1)**(i+j) if i != j else 0)
              for i in range(5)] for j in range(5)]
        for k in range(5):
            if M[k][k] <= 0:
                return False
            for i in range(k+1,5):
                for j in range(k+1,5):
                    M[i][j] -= M[i][k]*M[k][j]/M[k][k]
        return True

    assert pd(F(43, 1000)) and not pd(F(44, 1000))
    print("Rational contraction and amplitude bracket verified")


def main():
    rational_example()
    check_path()
    print(" N        r    amplitude floor    population floor")
    for n in (1, 2, 4, 8, 16):
        for r in (0., .2, 1/3, .75, .93):
            wave(n, r)
            amp, pop = thresholds(n, r)
            if n == 4 and r == .75:
                assert .043 < amp < .044 and pop == 0
            if n in (4, 16):
                print(f"{n:2d}  {r:7.4f}       {amp:.9f}         {pop:.9f}")
    for k in range(1, 9):
        weak_loss(k)
    print("Weak loss 0.001, half-cost fits through 2,4,...,16 ticks checked")
    fail = exp(-70000*.015**2/2)
    assert .043/sqrt(2) > .030 and fail < .0004 and 16*fail < .0061
    print(f"Prospective bounds   false acceptance {fail:.8f}   rejection {16*fail:.8f}")


if __name__ == "__main__":
    main()
