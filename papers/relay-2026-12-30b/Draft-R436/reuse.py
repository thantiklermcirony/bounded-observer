"""R436: exact counts and general maps for tests that reuse a hidden system."""
from math import ceil, log, log1p
import numpy as np


def exposure(eps, lam, n):
    a = eps*eps/4
    return (1-a)*(1-(1-lam)*a)**(n-1)


def counts():
    eps, alpha = .1, .05
    a = eps*eps/4
    print("Prediction tolerance 0.1 at one known time. Miss ceiling 5 percent.")
    print("lambda    least probes    miss at n    miss at n-1")
    for lam in (0, .5, .9, .99, .999):
        n = 1+ceil((log(alpha)-log1p(-a))/log1p(-(1-lam)*a))
        r = exposure(eps, lam, n)
        s = exposure(eps, lam, n-1)
        assert r <= alpha < s
        print(f"{lam:5.3f}   {n:12,}   {r:.10f}   {s:.10f}")
    print("1.000     impossible     %.10f at any positive count" % (1-a))
    for n in [1197, 1500, 2500, 5000]:
        r = exposure(eps, 0., n)
        if r >= alpha:
            continue
        q = (alpha-r)/(1-r)
        print(f"fresh n {n:5}: allowed fraction <= {q:.9f}, "
              f"label order at boundary {-log(q, 2):.7f} bits")
    print("Single shared half flag, 8 probes. True miss %.6f, naive %.6f." %
          (.5, .5**8))


def unitary(rng, d):
    return np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]


def random_map(rng, h):
    # Given a unitary and two complementary projectors on the active system,
    # Kraus blocks of an unchanged sector for a maximally mixed active input.
    d = int(rng.integers(2, 6))
    size = int(rng.integers(1, d))
    v = unitary(rng, h*d).reshape(d, h, d, h)
    ks = [v[i, :, j, :]/np.sqrt(d) for i in range(d) for j in range(d)
          if (i < size) == (j < size)]
    def apply(x):
        return sum(k@x@k.conj().T for k in ks)
    I = np.eye(h)
    a = apply(I)
    b = sum(k.conj().T@k for k in ks)
    assert max(np.linalg.eigvalsh(a)) <= 1+1e-12
    assert max(np.linalg.eigvalsh(b)) <= 1+1e-12
    return apply, np.trace(a).real/h


def check():
    rng = np.random.default_rng(436)
    runs = 0
    for h in [2, 3, 5]:
        I = np.eye(h)
        for lam in (0., .4, .8, 1.):
            for _ in range(12):
                x = I
                limit = 1.
                loose = 1.
                prev = 1.
                exponential = 1.
                for j in range(9):
                    apply, q = random_map(rng, h)
                    if j:
                        u = unitary(rng, h)
                        x = lam*(u@x@u.conj().T)+(1-lam)*np.trace(x)/h*I
                    x = apply(x)
                    g = lam+(1-lam)*q
                    limit *= np.sqrt(q*g)*prev if j else q
                    prev = np.sqrt(g/q)
                    loose *= g
                    exponential *= np.exp(-(1-lam)*(1-q))
                    value = np.trace(x).real/h
                    assert -1e-12 <= value <= limit+1e-12 <= loose+2e-12 <= exponential+3e-12
                    if not lam:
                        assert abs(limit-value) < 1e-12
                    runs += 1
    print(runs, "multi-Kraus prefix tests passed including both endpoints.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    counts()
    check()
