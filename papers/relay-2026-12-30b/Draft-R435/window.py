"""R435. Independent checks of the finite lower bounds and their domains."""
from math import exp, log, log2
import numpy as np

rng = np.random.default_rng(435)


def f(p, q):
    return sum(v * log2(2*v/(p+q)) for v in (p, q) if v > 0)


def formula(p, q):
    return max(f(p, q), f(1-p, 1-q))


def entropy_deficit(w):
    return sum(x * log2(len(w)*x) for x in w if x > 0)


def unitary(d):
    return np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]


def check():
    total = 0
    for d in range(2, 17):
        for k in range(1, d+1):
            w = rng.dirichlet(np.ones(k)/2)
            r = np.r_[w, np.zeros(d-k)]
            J = entropy_deficit(r)
            V = unitary(d)
            p = (abs(V)**2 @ r) @ (rates := rng.random(d))
            q = (abs(unitary(d))**2 @ r) @ rates
            assert J + 1e-12 >= formula(p, q)
            U = np.eye(d, dtype=complex)
            survival = []
            for j in range(1, 17):
                U = V @ U
                survival.append(np.linalg.norm(U[:k, :k])**2/k)
                assert 1+j*max(survival)+1e-11 >= (j+1)*k/d
            total += 1
    print(total, "random contrast examples and", total * 16, "finite schedules passed")
    count = 0
    for i in range(101):
        for j in range(101-i):
            p, q = i/100, j/100
            w = [p/(i+j)]*(i+j)+[q/(i+j)]*(i+j) if i+j else []
            w += [1/200]*(200-2*(i+j))
            assert abs(formula(p, q)-entropy_deficit(w)) < 1e-12
            count += 1
    print(count, "sharp mixed preparations checked (complements exchange the two terms)")
    assert abs(formula(.95, 0)-.95) < 1e-13
    rho = np.diag([.9, .1, 0])
    V = np.roll(np.eye(3), 1, axis=0)
    weights = [np.trace((op @ rho @ op.T)[:2, :2]) for op in [V, V.T]]
    assert weights == [.9, .1]
    print("Forward and backward support masses %.1f %.1f" % tuple(weights))
    alpha = .05
    print("L       general floor    uniform floor     upper limit on infimum (bits)")
    for L in [2, 10, 100, 1000, 65535, 1000000]:
        b = (L-1)/log(L)
        outside = 1-exp(-1/b)+exp(-L/b)
        general = -log2(alpha+(1-alpha)*outside)
        uniform = log2((L+1)/(1+alpha*L))
        assert general <= uniform < -log2(alpha)
        print(f"{L:<8}  {general:.9f}      {uniform:.9f}      {-log2(alpha):.9f}")
    assert exp(-4) < .05 and general > 1
    print("Non-unital reset at rate 4 beats the closed one-bit limit.")
    print("Inputs are synthetic. The window guarantee is proved on paper.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check()
