"""Independent finite-dimensional checks for the detuning integral, duration one.

Run py -3.11 -B detune.py. The real-axis integrals are finite quadratures,
not certified enclosures. Their convergence does not prove the infinite bound.
"""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from numpy import pi
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm
from scipy.optimize import brentq


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def close(x, y, tol, label):
    require(np.max(np.abs(np.asarray(x)-y)) <= tol, label)


class Model:
    def __init__(self, A, B, D, psi):
        self.A, self.B, self.D, v = (np.asarray(x, complex) for x in (A, B, D, psi))
        self.n, self.m = len(self.A), len(self.D)
        self.v = v / np.linalg.norm(v)
        require(self.B.shape == (self.m, self.n), "coupling size")
        self.H = np.block([[self.A, self.B.conj().T], [self.B, self.D]])
        close(self.H, self.H.conj().T, 1e-14, "Hermitian launch")
        self.Q = np.diag(np.r_[np.zeros(self.n), np.ones(self.m)])
        self.launch = np.r_[self.v, np.zeros(self.m)]
        self.free = expm(-1j*self.A) @ self.v

        # If B exp(-it A) psi = sum_j w_j exp(-it E_j), integrate the
        # cross terms analytically and check against time quadrature.
        energies, V = np.linalg.eigh(self.A)
        w = (self.B @ V) * (V.conj().T @ self.v)
        delta = energies[:, None] - energies[None, :]
        integral = np.exp(.5j*delta) * np.sinc(delta/(2*pi))
        b = np.sum((w.conj().T @ w)*integral)
        t, weights = leggauss(32)
        direct = sum(wt*np.linalg.norm(self.B @ expm(-.5j*(1+s)*self.A) @ self.v)**2
                     for s, wt in zip(t, weights))/2
        close(b, direct, 1e-12, "free-orbit coupling integral")
        self.b = float(b.real)

    def complex_amplitude(self, z):
        # Negative imaginary detuning must damp, not amplify, the lower block.
        state = expm(-1j*(self.H + z*self.Q)) @ self.launch
        if np.imag(z) < 0:
            require(np.linalg.norm(state) <= 1+3e-10, "lower half-plane contraction")
        return np.vdot(self.free, state[:self.n])

    def real_batch(self, detuning):
        H = self.H + detuning[:, None, None] * self.Q
        e, V = np.linalg.eigh(H)
        coeff = V.conj().swapaxes(-1, -2) @ self.launch
        state = np.einsum("nij,nj->ni", V, coeff*np.exp(-1j*e))
        F = state[:, :self.n] @ self.free.conj()
        survival = np.sum(abs(state[:, :self.n])**2, axis=1)
        p = np.sum(abs(state[:, self.n:])**2, axis=1)
        close(p+survival, 1., 2e-12, "real-axis norm")
        require(np.all(abs(F)**2 <= survival+1e-12), "projection onto free orbit")
        # Avoid subtracting nearly equal numbers near perfect transfer.
        loss = np.empty_like(p)
        small = (p < .5)
        loss[small] = -np.log1p(-p[small])
        loss[~small] = -np.log(survival[~small])
        require(np.isfinite(loss).all(), "finite quadrature values")
        return p, F, loss


def two_level(g):
    return Model([[0]], [[g]], [[0]], [1])


def quadrature(model, order, radii, y=4.):
    # Integrate over [-R,R] on unit panels. On [0,1] and [-1,0], use
    # |a|=t^3 to resolve the integrable logarithmic singularity at g=pi/2.
    x, w = leggauss(order)
    t, wt = leggauss(4*order)
    t = (t+1)/2
    a = np.r_[t**3, (np.arange(1, radii[-1])[:, None]+(1+x)/2).ravel()]
    weights = np.r_[1.5*wt*t**2, np.tile(w/2, radii[-1]-1)]
    raw = np.zeros_like(a)
    log_f = np.zeros_like(a)
    for sign in (-1., 1.):
        for k in range(0, len(a), 2048):
            chunk = slice(k, k+2048)
            _, F, loss = model.real_batch(sign*a[chunk])
            raw[chunk] += loss
            log_f[chunk] += -np.log(abs(F))
    # Finite-window Jensen check, including the sign and the 1/pi factor.
    poisson = y/(pi*(y*y+a*a))
    budget = -np.log(abs(model.complex_amplitude(-1j*y)))
    require(weights @ (poisson*log_f) <= budget+1e-8, "Jensen direction")
    return np.array([np.sum(weights[a<R]*raw[a<R]) for R in radii])


def check_model(name, model, radii):
    samples = np.array([-3.1, -.37, .25, 2.7])
    p, f, _ = model.real_batch(samples)
    close(f, [model.complex_amplitude(a) for a in samples], 1e-12, "real amplitudes")
    if model.n == model.m == 1:
        g = abs(model.B[0, 0])
        r = np.hypot(g, samples/2)
        close(p, (g*np.sin(r)/r)**2, 1e-13, "two-level departure")
        close(f, np.exp(-.5j*samples)*(np.cos(r)+.5j*samples*np.sin(r)/r),
              1e-13, "two-level phase convention")
        close(model.b, g*g, 1e-13, "two-level b")
    else:
        require(np.max(1-p-abs(f)**2) > 1e-3, "strict multilevel projection")
    for z in (-3.-.2j, 2.-5j, -23j):
        require(abs(model.complex_amplitude(z)) <= 1.+1e-11, "contractive F")
    damped = [y*(1-model.complex_amplitude(-1j*y)) for y in (100., 1000., 10000.)]
    require(abs(damped[-1]-model.b) < .002*model.b, "damped leading term")
    fine = quadrature(model, 16, radii)
    coarse = quadrature(model, 10, radii)
    close(fine, coarse, 2e-8, "panel refinement")
    bound = 2*pi*model.b
    require(np.all(np.diff(fine) >= 0) and fine[-1] <= bound+2e-8, "finite integral")
    print(f"{name:15s} {model.b:10.6f} {damped[-1].real:10.6f} "
          f"{abs(damped[-1].imag):10.6f} {bound:11.6f}  " +
          "  ".join(f"{x:11.6f}" for x in fine))
    return fine[-1]


def main():
    radii = [8, 64, 512, 2048]
    multilevel = Model(
        [[1., .8j, .25], [-.8j, -.5, .4-.6j], [.25, .4+.6j, 2.]],
        [[.45j, 1.05, -.35], [.22, -.31j, .28+.5j]],
        [[-1.3, .6-.7j], [.6+.7j, .9]],
        [1., -.2+.5j, .6j])
    A, B, D = multilevel.A, multilevel.B, multilevel.D
    G, J = B.conj().T @ B, B @ B.conj().T
    require(np.linalg.norm(A@G-G@A) > .1 and np.linalg.norm(D@J-J@D) > .1,
            "noncommuting fixture")
    require(abs(multilevel.b-np.linalg.norm(B @ multilevel.v)**2) > .01,
            "time averaging essential")
    print("Unit time. Upper launch, lower detuning +a. Natural logarithms.")
    print("c = y(1-F(-iy)) at y = 10000. I(R) integrates -log(1-p) over [-R,R].")
    print("case                     b      Re(c)    |Im(c)|      2 pi b"
          "         I(8)        I(64)       I(512)      I(2048)")
    for g in (.35, 1.25, pi/2, 2.30):
        model = two_level(g)
        value = check_model(f"g={g:.7f}", model, radii)
        if g <= pi/2:
            require(value > .999*2*pi*g*g, "near saturation at wide range")
        else:
            strong = model
            measured = value
    check_model("3 plus 2", multilevel, radii)

    # For g=2.30 there is a zero of F in the damped half-plane. Removing
    # that one Blaschke factor reduces the coefficient at infinity by 2*y0.
    y0 = brentq(lambda y: strong.complex_amplitude(-1j*y).real, .01, 10.)
    close(strong.complex_amplitude(-1j*y0), 0., 1e-11, "damped zero")
    sharper = 2*pi*(strong.b-2*y0)
    require(measured < sharper and sharper-measured < .02, "zero loss")
    print(f"g=2.30 zero at -i {y0:.7f}. One-zero bound {sharper:.6f}.")
    print("Time quadrature, complex damping, real-axis unitarity, Jensen sign,")
    print("two-level formula and panel agreement within 2e-8 passed.")

    # Negative control. D(a)=-a cancels the test detuning in each separate
    # trial. There is no single fixed source for the entire scan.
    x,w = leggauss(48)
    g = pi/4
    p = [Model([[0]], [[g]], [[-a]], [1]).real_batch(np.array([a]))[0][0]
         for a in 4*x]
    close(p, .5, 1e-12, "detuning compensated")
    changed = 4*w @ (-np.log1p(-np.array(p)))
    close(changed,8*np.log(2.),1e-12,"compensated integral")
    require(changed > 2*pi*g*g, "counterexample to changing source")
    print(f"Changing D(a)=-a gives p=0.5, I(4)={changed:.6f} > {2*pi*g*g:.6f}.")
    print("Fixed-source premise intentionally violated. Synthetic checks only.")


if __name__ == "__main__":
    main()
