"""R396. Deterministic reader-only exchange checks. Python 3 and NumPy."""
from math import comb, cosh, factorial, log1p, sin, sinh, sqrt
import numpy as np

I = np.eye(2, dtype=complex)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
LADDER = (X + 1j * Y) / 2
G = .73


def word(n, sites, letters):
    a = [I] * n
    for i, letter in zip(sites, letters):
        a[i] = letter
    out = np.array([[1.]])
    for p in a:
        out = np.kron(out, p)
    return out


def run(a, i, t, x, p):
    """Direct unitary on source and one reader. No approximation in coupling."""
    d = len(a)
    n = d.bit_length() - 1
    f = word(n, [i], [LADDER])
    joint = np.kron(a, I) - G * np.kron(np.eye(d), Z)
    exchange = np.kron(f, LADDER.conj().T)
    joint += x / t * (exchange + exchange.conj().T)
    w, v = np.linalg.eigh(joint)
    u = (v * np.exp(-1j * t * w)) @ v.conj().T
    prob = np.sum(abs(u[1::2, :])**2 * np.tile([1+p, 1-p], d)) / (2*d)
    ref = (1-p)/2 + p * sin(x)**2 / 2
    w, v = np.linalg.eigh(a)
    gap = w[:, None] - w[None, :] + 2*G
    wt = abs(v.conj().T @ f @ v)**2 / d
    h2 = (wt * gap**2).sum()
    q = (wt * (1 - np.sinc(gap*t/(2*np.pi))**2)).sum()
    err = 2*(cosh(2*x) + sinh(2*x)/(2*x) - 2)
    assert abs(ref-prob-p*x*x*q) <= err*p*x*x*q+4e-13
    return ref-prob, q, h2


def arbitrary():
    rng = np.random.default_rng(396)
    ratios = []
    for n in range(1, 5):
        d = 2**n
        a0 = -G * sum(word(n, [j], [Z]) for j in range(n))
        for scale in [0, .2, 4, 100]:
            a = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
            a = a0 + scale * (a+a.conj().T) / sqrt(d)
            for i in range(n):
                for x in [.08, .25]:
                    for p in [.03, .6, 1.]:
                        diff, q, h = run(a, i, .8, x, p)
                        if scale:
                            assert h > 0 and q > 0
                            ratios.append(diff/(p*x*x*q))
                        else:
                            assert abs(diff) < 1e-13 and abs(q) < 1e-13
    print("Dense matrix checks 240 including 60 references")
    print("deficit / (p x^2 Q) range %.6f to %.6f" % (min(ratios), max(ratios)))


def bounded():
    rng = np.random.default_rng(397)
    n = 4
    a0 = -G * sum(word(n, [j], [Z]) for j in range(n))
    worst = 0.
    for k in [1, 2, 3, 4]:
        for _ in range(8):
            coeff = {}
            for j in range(15):
                sites = rng.choice(n, rng.integers(1, k+1), replace=False)
                key = np.zeros(n, dtype=int)
                key[sites] = rng.integers(1, 4, len(sites))
                coeff[tuple(key)] = rng.uniform(-.2, .2)
            added = np.zeros(n)
            expected = np.zeros(n)
            a = a0.copy()
            for labels, value in coeff.items():
                a += value * word(n, range(n), [[I, X, Y, Z][j] for j in labels])
                added += abs(value) * (np.array(labels) > 0)
                expected += value**2 * np.array([[0, 1, 1, 2][j] for j in labels])
            J = G + added.max()
            b = 2*G + 2*J*sqrt(k*(2*k-1))
            for i in range(n):
                for t in [.35, 2.5]:
                    diff, q, h = run(a, i, t, .25, .2)
                    worst = max(worst, abs(h-expected[i]))
                    assert t*t*h/(20*(1+(b*t)**2))-1e-12 <= q <= t*t*h/12+1e-12
                    assert abs(h-expected[i]) < 1e-12
    print("Bounded-order checks 256, weighted coefficient identity passed",
          "(absolute tolerance 1e-12)")


def dense_family():
    x, t, p, theta = .25, 1., .2, .15
    q0 = (1-p)/2 + p*sin(x)**2/2
    print("Exact sign counts at x=.25, t=1, p=.2, theta=.15")
    print("k   n    deficit n^(k-1)/p    KL n^(2k-2)/p^2")
    for k in [2, 3, 4]:
        for n in [16, 64, 256, 1024]:
            out = 0.
            for j in range(n):
                esym = sum((-1)**m*comb(j, m)*comb(n-1-j, k-1-m)
                           for m in range(k))
                field = theta*factorial(k)*esym/n**(k-1)
                v = np.hypot(x, t*field)
                val = p*(sin(x)**2 - (x*sin(v)/v)**2)/2
                if n == 16:
                    assert abs(run((-G+field)*Z, 0, t, x, p)[0]-val) < 1e-13
                out += (comb(n-1, j)/2**(n-1))*val
            # Stable series for KL(Ber(q0-out) || Ber(q0)).
            r = out/q0
            s = out/(1-q0)
            kl = sum((q0*r**m+(1-q0)*(-s)**m)/(m*(m-1)) for m in range(2, 21))
            assert abs(kl-((q0-out)*log1p(-r)+(1-q0+out)*log1p(s))) < 1e-14
            assert kl > 0 and out > 0
            factor = n**(k-1)/p
            print("%d %4d     %.9g         %.9g" %
                  (k, n, out*factor, kl*factor**2))


if __name__ == "__main__":
    arbitrary()
    bounded()
    dense_family()
