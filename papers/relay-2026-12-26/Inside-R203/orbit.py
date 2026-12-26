"""Synthetic checks of Orbit sections 2-4 and the forward difference in Local section 2."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from math import comb, cosh, erf, exp, factorial, log, sinh, sqrt
import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=2e-10, rtol=2e-10)


J = np.diag([1., -1., -1., -1.])


def pair(x, y):
    return x @ J @ y


def boost(t, u):
    u = np.array(u, dtype=float) / np.linalg.norm(u)
    B = np.eye(4)
    B[0, 0] = cosh(t)
    B[0, 1:] = B[1:, 0] = sinh(t) * u
    B[1:, 1:] += (cosh(t) - 1) * np.outer(u, u)
    return B


tau = 0.5
S = boost(0.73, [2, -3, 1])
e0, e1, e2, e3 = S.T
L = S @ boost(tau, [1, 0, 0]) @ J @ S.T @ J
check(L.T @ J @ L, J)
check(np.linalg.det(L), 1)
check(L @ (e0 + e1), exp(tau) * (e0 + e1))
check(L @ (e0 - e1), exp(-tau) * (e0 - e1))


def U(r):
    return e0 * cosh(r) + e1 * sinh(r)


# Form both axial rays exactly in the moving basis. Use the known zero
# coefficient instead of amplifying roundoff by exp(r) at large r.
rays = []
for x in [e0 + e1, e0 - e1, e0 + e2, e0 - 0.6 * e1 + 0.8 * e3]:
    N = x / x[0]
    check(pair(N, N), 0)
    a, d = [pair(e0 + s * e1, N) / 2 for s in (1, -1)]
    if len(rays) == 0:
        check(a, 0)
        a = 0.
    if len(rays) == 1:
        check(d, 0)
        d = 0.
    rays.append((a, d))
    for n in range(-8, 9):
        r = n * tau
        check(L @ U(r), U(r + tau))
        check(pair(U(r), N), a * exp(r) + d * exp(-r))


def h(b, q):
    return q * (1 - log(q)) if b == 1 else q**b / (1 - b)


def sym(b, ray, r):
    a, d = ray
    return h(b, a * exp(r) + d * exp(-r)) + h(b, a * exp(-r) + d * exp(r))


def scaled(r, terms, offset):
    return exp(-r) * (2 * cosh(r) * pair(e0, offset) +
                      sum(c * sym(b, rays[i], r) for c, b, i in terms))


A = 0.7 * e0 - 0.3 * e1 + e2
ends = [(0.5, 1, 0), (1.1, 1, 1), (0.9, 1, 3)]
inside = [(0.6, -0.75, 1), (1.2, 0.8, 2), (1., 0., 3), (1.4, -0.3, 3)]
limit = -sum(c * sum(rays[i]) for c, _, i in ends)
# Difference of scaled sums cancels the constant part of the asymptote.
R = 160
slope = (scaled(2 * R, ends + inside, A) - scaled(R, ends + inside, A)) / R
check(slope, limit)
check(scaled(R, inside, A), 0.7)
print("Synthetic orbit checks in a tilted boost plane")
print(f"Endpoint slope {slope:.8f}  predicted {limit:.8f}")
print(f"Without endpoints  scaled offset {scaled(R, inside, A):.8f}")

# Check the growth or decay rate, including awkward interior exponents.
counts = [0, 0, 0]
for ray in rays:
    for b in [-0.999, -0.4, -0.001, 0., 0.001, 0.4, 0.999]:
        rate = abs(b) if min(ray) == 0 else b
        measured = log(sym(b, ray, R + 1) / sym(b, ray, R))
        # Axial pairs scale as cosh(b*r). Tiny b need much longer than R.
        if min(ray) == 0:
            check(measured, log(cosh(b * (R + 1)) / cosh(b * R)))
        else:
            check(measured, rate)
        assert np.sign(measured) == np.sign(rate)
        counts[1 + int(np.sign(rate))] += 1
print("Decaying, constant, growing pairs", *counts)
print(f"Axial b=0.001  log growth over [160,161] {log(cosh(0.161)/cosh(0.160)):.8f}")
# A transverse shift survives one boost but violates global cone positivity.
check(L @ e2, e2)
check(pair(U(tau), e2), 0)
check(pair(U(tau), e1), -sinh(tau))
p = 100 * e2[1:] / np.linalg.norm(e2[1:])
margin = e2[0] + sqrt(4 + np.sum((p - e2[1:])**2)) - np.linalg.norm(p)
assert margin < 0
print(f"Shifted mass-2 graph  sampled cone margin {margin:.8f}")


m, c = 1.2, 0.7


def energy(p):
    x, y = p[0], p[1:]
    W = sqrt(m*m + y @ y)
    D = W + c
    E = sqrt(x*x + D*D)
    v = np.r_[x, D*y/W] / E
    z = np.r_[D, -x*y/W]
    Hess = np.outer(z, z) / E**3
    Hess[1:, 1:] += D / (E * W) * (np.eye(2) - np.outer(y, y) / W**2)
    return E, v, Hess


masses = []
for v in map(np.array, [[0., 0., 0.], [0.9, 0., 0.], [-0.4, 0.5, 0.7], [0., 0., 0.99]]):
    y = m * v[1:] / sqrt(1 - v @ v)
    x = (sqrt(m*m + y @ y) + c) * v[0] / sqrt(1 - v[0]**2)
    p = np.r_[x, y]
    E, grad, Hess = energy(p)
    check(grad, v)
    assert np.linalg.eigvalsh(Hess)[0] > 0
    for row, dp in zip(Hess, np.eye(3) * 1.e-5):
        check(row, (energy(p + dp)[1] - energy(p - dp)[1]) / 2.e-5)
    masses.append(E**2 - p @ p)
    for t in [-2., -tau, tau, 2.]:
        out = boost(t, [1, 0, 0]) @ np.r_[E, p]
        check(out[0], energy(out[1:])[0])
assert max(masses) > min(masses) > 0
print("Axial counterexample  sampled mass squared", *(f"{x:.6f}" for x in masses))

# Gaussian bin mass for density exp(-theta^2)/sqrt(pi). On the complex
# strip its modulus is bounded by exp(rho^2) after bin integration.
# This checks the Cauchy estimate only, without a field realization.
rho, step, eps = 0.8, 0.075, 1.e-6
ratios = []
for n in range(1, 9):
    w = [(-1)**(n-j) * comb(n, j) for j in range(n+1)]
    f = [0.5 * (erf(0.7 + j*step) - erf(-0.3 + j*step)) for j in range(n+1)]
    delta = sum(x*y for x, y in zip(w, f))
    bound = factorial(n) * (step/rho)**n * exp(rho**2)
    assert abs(delta) < bound
    check(sum(abs(x)*eps for x in w), 2**n * eps)
    ratios.append(abs(delta) / bound)
print(f"Gaussian bin  orders 1-8  maximum difference/bound {max(ratios):.8f}")
print("All checks passed.")
