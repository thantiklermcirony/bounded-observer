"""R192. Synthetic boost congruences with finite errors, operator norm throughout."""
import numpy as np
from math import sqrt

def norm(x):
    return np.linalg.norm(x, 2)


def coeff(q, e, sign):
    h = (q-1/q)/2
    delta, v = e/h, q**sign
    k = (delta/v + 2*e)/(2-delta) * sqrt((v+e)/(1-q*e))
    d = q-1-2*e-k*k if sign > 0 else 1-1/q-2*e
    assert d > 0
    return 2/d, 2*delta+2*(2*sqrt(v+2*e)*k+k*k)/d


def anticomm_bound(q, e, eta, size):
    return max(a*eta+b*size for a, b in (coeff(q, e, s) for s in (-1, 1)))


for q, ax, transverse in [(2, 2.69, 18), (4, 1.07, 8)]:
    e = .01
    h = (q-1/q)/2
    if q == 2:
        for sign in (-1, 1):
            a, b = coeff(q, e, sign)
            assert a < 4.2 and b < 14*e
    x = (2+e/h)/h
    y = anticomm_bound(q, e, e, 1+e/h)/e
    assert x < ax and y < transverse
    print(f"q={q} slope-square and transverse coefficients, rounded {x:.6f}, {y:.6f}")

rng = np.random.default_rng(632)


def noise(n):
    z = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
    return z/norm(z)


def herm(n):
    z = noise(n)
    return (z+z.conj().T)/2


def errors(A, S, q):
    c, h = (q+1/q)/2, (q-1/q)/2
    I = np.eye(len(A))
    return norm(S.conj().T@S-c*I-h*A), norm(S.conj().T@A@S-h*I-c*A)


for trial in range(300):
    n = rng.integers(2, 12)
    q = rng.uniform(1.1, 6.)
    c, h = (q+1/q)/2, (q-1/q)/2
    w = rng.uniform(-1.3, c/h-.01, size=n)
    A = np.diag(w)
    S = np.diag(np.sqrt(np.where(w >= 0, q, 1/q)))
    assert abs(max(errors(A, S, q))-h*max(abs(abs(w)-1))) < 1e-11
    S = np.eye(n)+noise(n)
    d, f = errors(A, S, q)
    assert np.all(h*abs(1-w*w) <= f+d*abs(w)+1e-11)
    A0 = np.diag([-1., 0., 0., 1.])
    S0 = np.eye(4)+noise(4)
    assert errors(A0, S0, 2)[1] >= .75-1e-12
print("300 sharpness, arbitrary mixing and zero-channel checks passed.")

for trial in range(250):
    n = 2*rng.integers(1, 7)
    q = rng.uniform(1.5, 5.)
    h = (q-1/q)/2
    w = np.array([1., -1.]*(n//2))
    z = 10**rng.uniform(-8, -4)
    A = np.diag(w)+z*herm(n)
    S = np.diag(q**(w/2))+z*noise(n)
    T = herm(n)*np.not_equal.outer(w, w)+z*herm(n)
    e = max(errors(A, S, q))
    eta = norm(S.conj().T@T@S-T)
    assert norm(A@A-np.eye(n)) <= (2+e/h)*e/h+1e-12
    assert norm(A@T+T@A) <= anticomm_bound(q, e, eta, norm(T))+1e-12
print("250 perturbed joint-current and invariant-form checks passed.")
