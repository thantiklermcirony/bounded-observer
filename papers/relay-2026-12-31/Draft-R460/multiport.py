"""R460. Synthetic Fourier multiports and exact finite decisions.

Python 3.11 and NumPy. The Fock-space simulation adds creation operators
directly. It uses no trace identities to calculate the histogram. The grid
enumeration, multiplicity check and binomial tails use exact arithmetic.
"""

import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial, sqrt
import numpy as np


def histogram(states):
    """Add one boson per input rail, with unobserved internal components."""
    m, d = len(states), len(states[0])
    omega = np.exp(2j*np.pi/m)
    mixtures = []
    for rho in states:
        lam, V = np.linalg.eigh(rho)
        assert lam.min() > -1e-13 and abs(lam.sum()-1) < 1e-13
        mixtures.append([(p, v) for p, v in zip(lam, V.T) if p > 1e-14])
    out = defaultdict(float)
    for draws in product(*mixtures):
        amps = {(0,)*(m*d): 1.}
        weight = 1.
        for j, (p, vector) in enumerate(draws):
            weight *= p
            nxt = defaultdict(complex)
            for k, a in product(range(m), range(d)):
                coeff = omega**(k*j)*vector[a]/sqrt(m)
                r = k*d+a
                for word, amp in amps.items():
                    dest = word[:r]+(word[r]+1,)+word[r+1:]
                    nxt[dest] += amp * coeff * sqrt(word[r]+1)
            amps = nxt
        for word, amp in amps.items():
            counts = tuple(sum(word[k*d:(k+1)*d]) for k in range(m))
            out[counts] += weight*abs(amp)**2
    assert abs(sum(out.values())-1) < 1e-11
    return out


def read(out):
    return sum(p*np.exp(2j*np.pi*sum(k*x for k, x in enumerate(n))/len(n))
               for n, p in out.items())


def cyclic(states):
    A = np.eye(len(states[0]))
    for rho in states:
        A = rho @ A
    return np.trace(A)


def check_rail_measurement():
    X = np.array([[0., 1.], [1., 0.]])
    Y = np.array([[0., -1j], [1j, 0.]])
    Z = np.diag([1., -1.])
    mixed = [(np.eye(2)+r*P)/2 for P, r in zip((X, Y, Z), (.8, .6, .7))]
    c = read(histogram(mixed))
    assert abs(c-cyclic(mixed)) < 1e-12 and c.imag < -.08
    print(f"Three different states, measured cyclic moment {c.real:.9f}{c.imag:+.9f}i")
    aux = [rho.conj() for rho in mixed]
    joint = [np.kron(r, s) for r, s in zip(mixed, aux)]
    assert abs(read(histogram(joint))-c*cyclic(aux)) < 1e-11
    print("Different rail modes multiply the moment by their complex cyclic trace.")
    rho = mixed[2]
    print("Identical inputs, eigenvalues 0.85, 0.15")
    print(" rails    cyclic moment   all in rail 0")
    for m in (2, 3, 4):
        out = histogram([rho]*m)
        phase = read(out)
        bunched = out[(m,)+(0,)*(m-1)]
        h = sum(.85**k*.15**(m-k) for k in range(m+1))
        assert abs(phase-(.85**m+.15**m)) < 1e-12
        assert abs(bunched-factorial(m)*h/m**m) < 1e-12
        print(f"{m:5d}    {phase.real:13.9f}   {bunched:13.9f}")


def check_polarization():
    # Model two record amplitudes per input with K0* K0 + K1* K1 = I.
    rng = np.random.default_rng(460)
    rho = np.diag([.7, .3])
    paths = []
    for _ in range(3):
        W, _ = np.linalg.qr(rng.normal(size=(4, 2))+1j*rng.normal(size=(4, 2)))
        paths.append((W[:2], W[2:]))
    exact = cyclic([V @ rho @ W.conj().T for V, W in paths])
    phases = (1, 1j, -1, -1j)
    estimate = 0j
    for z in product(phases, repeat=3):
        states = []
        scale = 1.
        for u, (V, W) in zip(z, paths):
            K = (V+u*W)/sqrt(2)
            R = K @ rho @ K.conj().T
            p = np.trace(R).real
            scale *= u*p/2
            states.append(R/p)
        estimate += scale*read(histogram(states))
    assert abs(exact-estimate) < 1e-12 and abs(exact.imag) > 1e-5
    print(f"Three complex insertions, 64 settings, {estimate.real:.9f}{estimate.imag:+.9f}i")


def newton_rank(spectrum):
    powers, e = [F(0)], [F(1)]
    for k in range(1, len(spectrum)+2):
        powers.append(sum(x**k for x in spectrum))
        next_e = sum((-1)**(i-1)*powers[i]*e[k-i] for i in range(1, k+1))/k
        if next_e == 0:
            return k-1
        assert next_e > 0
        e.append(next_e)
    raise AssertionError("No stopping zero")


def check_rank():
    ranks = []
    for count in (1, 3, 3, 1):
        # Two spectator levels with arbitrary conditional weights and a
        # common independent nuisance mode of rank two.
        d = 2*count
        spectrum = [F(2*i, d*(d+1))*x for i in range(1, d+1) for x in (F(3,4), F(1,4))]
        ranks.append(newton_rank(spectrum))
    assert ranks == [4, 12, 12, 4]
    print("Newton ranks", ranks, "give bin multiplicities", [r//ranks[0] for r in ranks])


def grids(weights=(), counts=(1,)):
    # counts already spans a gapless grid 0,...,len(counts)-1.
    if len(counts) == 16:
        yield weights, counts
        return
    start = weights[-1] if weights else 1
    for w in range(start, min(len(counts), 16-len(counts))+1):
        updated = tuple(a+b for a, b in zip(counts+(0,)*w, (0,)*w+counts))
        yield from grids(weights+(w,), updated)


def check_grid():
    cases = dict(grids())
    assert cases.pop((1, 2, 4, 8)) == (1,)*16
    assert len(cases) == 99 and all(len(w) > 4 for w in cases)
    choices = (2, 5, 7)
    assert min(sum(c[i] >= 2 for i in choices) for c in cases.values()) == 2
    assert tuple(cases[1, 1, 2, 3, 8][i] for i in choices) == (2, 2, 1)
    dual = [(1, 1, 1, 1, 5, 6), (1, 1, 3, 4, 6), (1, 2, 2, 2, 8)]
    assert max(sum(cases[w][j] >= 2 for w in dual) for j in range(16)) == 2
    print("99 larger grids. Uniform labels 2,5,7 guarantee the optimal hit fraction 2/3.")
    for w in dual:
        print(" ", w, "repeat", [i for i, c in enumerate(cases[w]) if c > 1])


def below(n, p, cut):
    """Exact P(Bin(n,p) < cut). Each term has denominator b^n."""
    a, b = p.numerator, p.denominator
    term = (b-a)**n
    total = term
    for k in range(1, cut):
        term, rem = divmod(term*(n-k+1)*a, k*(b-a))
        assert rem == 0
        total += term
    return F(total, b**n)


def ceiling(x, digits=12):
    units = -(-x.numerator*10**digits//x.denominator)
    assert 0 <= units < 10**digits
    return "0."+str(units).zfill(digits)


def decision():
    gamma = 1-F(3,4)**2-F(1,4)**2
    q = F(1,2)+F(4,5)*F(2,3)*gamma/4
    assert q == F(11,20)
    n, cut = 8192, 4302
    print("8192 trials, classify as larger at 4302 hits. Error ceilings rounded up.")
    print(" per-trial tolerance    false positive    false negative")
    for err, cap in ((F(0), F(3, 10**6)), (F(1,200), F(15, 10**5))):
        p0, p1 = F(1,2)+err, q-err
        fp = 1-below(n, p0, cut)
        fn = below(n, p1, cut)
        assert max(fp, fn) < cap
        print(f" {str(err):>19s}    {ceiling(fp)}    {ceiling(fn)}")
    launches = 655360
    mean = F(launches, 32)
    assert (mean-2*n)**2/(2*mean) == F(2048, 5)
    print(f"Stock cap {launches} launches. Shortage probability <= 4 exp(-409.6).")


if __name__ == "__main__":
    check_rail_measurement()
    check_polarization()
    check_rank()
    check_grid()
    decision()
