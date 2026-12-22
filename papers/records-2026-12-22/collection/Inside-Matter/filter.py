"""Offline coherent filter audit for the two-arm model in Filter.md. NumPy only."""
import math
import numpy as np

p = 1/9
omega, eta = .3, .7
z = omega + 1j*eta
B = 5.0
T = 24.
I = np.eye(5)
start = I[:, 0]


def check(H, m):
    # Order: source, yes gate, no gate, yes output, no output.
    d, V = np.linalg.eigh(H-omega*I)
    assert max(abs(d)) < B
    target = 1j*eta*np.linalg.inv(z*I-H)
    N = 2**m
    h = T/N
    q = math.exp(-eta*h)
    mu = 1/eta - h/math.expm1(eta*h)
    assert 0 < mu < h

    def U(t):
        return (V*np.exp(-1j*d*t)) @ V.T

    # Contract each prepared clock bit with itself after conditional evolution.
    A = U(mu)
    for j in range(m):
        a = q**(2**j)
        A = ((I + a*U(h*2**j))/(1+a)) @ A

    # Compare with the direct sum over all 2**m coherent branches.
    weight = q**np.arange(N)
    weight /= weight.sum()
    times = mu + np.arange(N)*h
    direct = (V*(np.exp(-1j*np.outer(d, times))@weight))@V.T
    assert np.linalg.norm(A-direct, 2) < 1e-11
    err = np.linalg.norm(A-target, 2)
    eps = B**2*h**2/8 + 2*math.exp(-eta*T)
    assert err < eps

    # Same clock distribution with the branch labels irreversibly recorded.
    states = V @ (V[0,:,None]*np.exp(-1j*np.outer(d, times)))
    incoherent = np.sqrt((abs(states[-2:])**2)@weight)
    return abs((target@start)[-2:]), abs((A@start)[-2:]), incoherent, err, eps


def p_hat(arr):
    yes, no = np.prod(arr, axis=0)
    return yes/(yes+no)


def estimate(m):
    H = np.zeros_like(I)
    H[0, 1:3] = np.sqrt([p, 1-p])
    H[1, 3] = H[2, 4] = 1
    H = H + H.T
    a = check(H + np.diag([0., 0., 0., 3., 0.]), m)
    b = check(H + np.diag([0., 0., 0., 0., 3.]), m)
    target, filtered, recorded, err, bounds = map(np.asarray, zip(a, b))
    assert abs(p_hat(target)-p) < 1e-13
    eps = max(bounds)
    lower, upper = np.maximum(filtered-eps, 0), filtered+eps
    lo = p_hat(np.column_stack([lower[:, 0], upper[:, 1]]))
    hi = p_hat(np.column_stack([upper[:, 0], lower[:, 1]]))
    assert lo <= p <= hi
    yield1, yield2 = (filtered**2).sum(axis=1)
    assert 0 < min(yield1, yield2) <= max(yield1, yield2) <= 1
    print(f"{m:2d} {max(err):.3e} {eps:.3e} {p_hat(filtered):.9f}"
          f" [{lo:.7f},{hi:.7f}] {yield1:.7f} {yield2:.7f} {p_hat(recorded):.7f}")
    if m == 12:
        assert abs(p_hat(recorded)-p) > .01
        print("Expected launches per accepted terminal", round(1/yield1, 3),
              round(1/yield2, 3))


print("p=1/9, bias=3 swapped, z=0.3+0.7i, T=24, B=5")
print(" m max_error bound     corrected_p    deterministic_band    joint_1   joint_2   recorded_p")
for m in (8, 10, 12):
    estimate(m)
print("PASS: sum, contraction, norm bound, exact identity, brackets and loss of coherence.")
