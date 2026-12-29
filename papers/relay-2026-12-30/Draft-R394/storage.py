"""R394 warm reader. Deterministic synthetic checks with Python 3 and NumPy."""
from math import exp, lgamma, log, sqrt
import numpy as np


def h(p):
    return -p * log(p) - (1 - p) * log(1 - p)


def log_count(n, j):
    return lgamma(n + 1) - lgamma(j + 1) - lgamma(n - j + 1)


def memory():
    # G = w = r = 1. Capacity and the maximum deposit at q = 0.4.
    q = 0.4
    v = 1 / (1 + exp(1))
    b, rate = log(2) - h(v), log(2) - h((1 + q) / 2)
    lo, hi = 0.5, 1.0
    for _ in range(50):
        z = (lo + hi) / 2
        if h(z) - h(v) >= rate:
            lo = z
        else:
            hi = z
    assert h(v + q) - h(v) < rate < b
    print("Independent gaps, G = w = r = 1, q = 0.4 (nats per source site)")
    print(f"nominal {log(2):.9f}   effective {b:.9f}   price {1-2*v-b:.9f}")
    print(f"required gain {rate:.9f}   at deposit 0.4 {h(v+q)-h(v):.9f}")
    print(f"maximum deposit for required gain {lo-v:.9f}")
    print(f"pure blank floor, product {log(1+exp(-1)):.9f}"
          f"   quantum bound {log(1+exp(-1.5)):.9f}")

    # Check every typical count at the endpoints. Concavity gives interiors.
    n = 1000000
    m = n - 2
    need = n * log(2) - log_count(n, 7*n//10)
    radius = int(m ** (2/3)) + 1
    center = round(m * v)
    for shift in (210000, 250000, 400000):
        slack = [(log_count(m, j + shift) - log_count(m, j) - need) / n
                 for j in range(center - radius, center + radius + 1)]
        print(f"n = {n}, shift {shift/n:.2f}, log fit margin/site"
              f" [{min(slack):+.7f}, {max(slack):+.7f}]")
        assert (min(slack) > 0.001 if shift < 400000 else max(slack) < -0.001)


def phase():
    # Exact two-level amplitude at nonresonant shift chi = 0.23.
    # Factor the slow eigenfrequency to avoid large phase cancellation.
    eta, lam, det = 0.7, 0.2, 0.23 - 0.4
    target = np.exp(1j * lam * eta**2 / det)
    print("Real detuning, paired states, t = 0.2 n")
    for n in (40, 400, 4000):
        d = n * det
        omega = sqrt(d*d + 4*eta**2)
        slow = 2*eta**2 / (omega - d)
        fast = d - slow
        p = slow / omega
        amp = (1-p)*np.exp(-1j*slow*lam*n) + p*np.exp(-1j*fast*lam*n)
        assert abs(amp - target) < 100/n**2
        print(f"n = {n:4d}   overlap error {abs(amp-target):.3e}"
              f"   transfer {1-abs(amp)**2:.3e}")


def complex_test():
    # Noncommuting rival. The isometry embeds the four input labels into
    # a rank-two reference layer times two reader labels.
    rng = np.random.default_rng(394)
    n, d, eta, lam, gq = 2, 4, 0.6, 0.35, 0.4
    v = np.eye(2*d, d)
    bound = eta**2/n**2 + exp(eta**2*lam) - 1 - eta**2*lam
    residuals = []
    for width in (1, 10, 100, 1000):
        a = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
        a = width*(a+a.conj().T)/2
        e, u = np.linalg.eigh(a)
        output = np.kron(a, np.eye(2)) + n*(gq-1j)*np.eye(2*d)
        joint = np.block([[a, eta*v.T], [eta*v, output]])
        vals, vec = np.linalg.eig(joint)
        evol = (vec*np.exp(-1j*lam*n*vals)) @ np.linalg.inv(vec)
        free = (u*np.exp(1j*lam*n*e)) @ u.conj().T
        f = np.trace(free @ evol[:d, :d]) / d
        probs = abs(np.kron(u.conj().T, np.eye(2)) @ v @ u)**2 / d
        x = (np.repeat(e, 2)[:, None] - e) / n
        assert abs(probs.sum()-1) < 1e-12 and abs(f) <= 1 + 1e-10
        kernel = (probs / (1 + 1j*(x+gq))).sum()
        residuals.append(abs(f - 1 + eta**2*lam*kernel))
    assert max(residuals) < bound
    print(f"Equation (6), 4 noncommuting rivals, max residual"
          f" {max(residuals):.7f}   bound {bound:.7f}")


if __name__ == "__main__":
    memory()
    phase()
    complex_test()
