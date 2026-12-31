"""Synthetic tests of signed repeated returns. Python 3.11 and NumPy.

Each attempt prepares a sign once, then requests r successive returns.
The two registers are retained through those returns. No normalization by
the number surviving the first return is used in the signed moments.
"""
from fractions import Fraction
from itertools import permutations
from math import ceil, factorial, fsum, log
import numpy as np


def check(a, b):
    np.testing.assert_allclose(a, b, atol=3e-12, rtol=3e-12)


def tau(a):
    return np.trace(a)/len(a)


def clifford(n):
    """Use both irreducible sectors in odd dimension by restricting n+1 axes."""
    X = np.array([[0, 1], [1, 0]], complex)
    Y = np.array([[0, -1j], [1j, 0]], complex)
    Z = np.diag([1., -1.])
    pairs = (n+1)//2
    gens = []
    for j in range(pairs):
        for pauli in (X, Y):
            gens.append(np.kron(np.kron(z_string(j, Z), pauli),
                                np.eye(2**(pairs-1-j))))
    I = np.eye(2**pairs)
    if n % 2:
        chi = gens.pop()
    else:
        chi = I.copy()
        for g in gens:
            chi = chi @ g
        if pairs % 2:
            chi *= 1j
    check(chi, chi.conj().T)
    check(chi @ chi, I)
    check(tau(chi), 0)
    for i, g in enumerate(gens):
        check(g, g.conj().T)
        check(chi @ g + g @ chi, 0)
        for j, h in enumerate(gens):
            check(g @ h + h @ g, 2*I if i == j else 0)
    return gens, chi


def z_string(length, Z):
    out = np.ones((1, 1))
    for _ in range(length):
        out = np.kron(out, Z)
    return out


def involution(rng, dim, rank):
    U = np.linalg.qr(rng.normal(size=(dim, dim))+1j*rng.normal(size=(dim, dim)))[0]
    return 2*U[:, :rank] @ U[:, :rank].conj().T - np.eye(dim)


def alternating_product(mats):
    out = np.zeros_like(mats[0], dtype=complex)
    for perm in permutations(range(len(mats))):
        sign = (-1)**sum(a > b for j, b in enumerate(perm) for a in perm[:j])
        term = np.eye(len(out))
        for j in perm:
            term = term @ mats[j]
        out += sign*term
    return out


def verify(gens, chi, mats, J):
    n = len(gens)
    I, R = np.eye(len(chi)), np.eye(len(J))
    D = len(I)*len(R)
    eye = np.eye(D)
    check(J, J.conj().T)
    check(J @ J, R)
    check(tau(J), 0)
    S = np.zeros((D, D), complex)
    A = -(n-1)*eye.astype(complex)
    for g, m in zip(gens, mats, strict=True):
        check(m, m.conj().T)
        check(m @ m, R)
        S += np.kron(g, m)
        T = 1j*m
        A += np.kron((I+g)/2, T) + np.kron((I-g)/2, T.conj().T)
    A /= 2*n-1
    F = ((n-1)**2*eye+S@S)/(2*n-1)**2
    check(A.conj().T@A, F)
    check(A@A.conj().T, F)
    eig = np.linalg.eigvalsh(F)
    assert eig.min() >= -1e-12 and eig.max() <= 1+1e-12
    tag = np.kron(chi, J)
    states = [(eye+sign*tag)/D for sign in (1, -1)]
    for rho in states:
        check(np.trace(rho), 1.)
        check(rho@rho, 2*rho/D)

    b, rates = [], []
    power, block = eye, eye
    for _ in range(1+max(2, n//2)):
        check(block.conj().T@block, power)
        moment = tau(tag@power)
        b.append(moment.real)
        probs = [np.trace(block@rho@block.conj().T).real for rho in states]
        check(moment, (probs[0]-probs[1])/2)
        rates.append(probs)
        power, block = power@F, block@A

    for r, moment in enumerate(b):
        if n % 2 or 2*r < n:
            check(moment, 0.)
    if n == 2:
        check(b[2], 2*b[1]/3)
    if n == 4:
        volume = gens[0]@gens[1]@gens[2]@gens[3]
        check(b[2], tau(chi@volume)*tau(J@alternating_product(mats))/7**4)
    score = abs(b[2])-2*abs(b[1])/3
    assert score <= (24/2401 if n == 4 else 0.) + 3e-12
    check(abs(b[2]-2*b[1]/3), score)
    return b, rates, score


def binomial_lower(n, k, p):
    """P(X < k) for the fixed, modest tail calculations used below."""
    term = (1-p)**n
    terms = [term]
    for j in range(1, k):
        term *= (n-j+1)/j * p/(1-p)
        terms.append(term)
    return fsum(terms)


def discrimination(rates):
    first = Fraction(13, 49)
    plus, minus = Fraction(217, 2401), Fraction(169, 2401)
    check(rates[1], float(first))
    check(rates[2], [float(plus), float(minus)])
    # First failure, second failure, and two returns form the entire record.
    p = np.array([1-float(first), float(first-plus), float(plus)])
    q = np.array([1-float(first), float(first-minus), float(minus)])
    check(abs(p-q).sum()/2, float(plus-minus))
    print("four controls, matched chiralities, sign + then sign -")
    print("first return", first, "for either sign")
    print("both returns", plus, minus, "  second given first", plus/first, minus/first)
    print("one-attempt full-record TV", plus-minus,
          "  equal-prior accuracy", (1+plus-minus)/2)
    # Binary readout only. A fresh trial records one iff both returns occur.
    a, b = float(plus), float(minus)
    trials = 5000
    threshold = ceil(trials*log((1-b)/(1-a))/log(a*(1-b)/(b*(1-a))))
    miss = binomial_lower(trials, threshold, a)
    false = 1-binomial_lower(trials, threshold, b)
    assert 0 < min(miss, false) <= max(miss, false) < .01
    print(f"fixed unknown sign, {trials} independent attempts, choose + at >= {threshold}")
    print(f"binary false + {false:.8f}  false - {miss:.8f}")
    # Separate experiment. Both signs are deliberately prepared and known.
    # Score a first failure as 0, second failure as -2/3, both returns as 1/3.
    # Its range has width one. Half the difference in sample means has
    # expectation b2 - 2*b1/3, zero for every n != 4 in the stated model.
    # With N trials per sign, Hoeffding gives 2 exp(-4 N t^2) at deviation t.
    contrast = np.array([0., -2/3, 1/3])
    peak = Fraction(24, 2401)
    check(contrast@(p-q)/2, float(peak))
    per_sign = ceil(log(200)/float(peak)**2)
    print("known signs, test |half difference of mean scores| >", peak/2)
    print(per_sign, "independent attempts per sign, error <= 1% for n != 4 or a saturated four")


def run():
    rng = np.random.default_rng(472)
    print("n   matched b1     matched b2   max random |b2|   first allowed |b|")
    for n in range(1, 7):
        G, chi = clifford(n)
        values = []
        for trial in range(24):
            # Allow arbitrary +/- multiplicities for the auxiliary involutions.
            dim = 4 if trial % 2 else 6
            M = [involution(rng, dim, int(rng.integers(1, dim))) for _ in G]
            J = involution(rng, dim, dim//2)
            b, _, _ = verify(G, chi, M, J)
            values.append(abs(b[2]))
        if n in (2, 4):
            assert max(values) > 1e-8
        b, rates, score = verify(G, chi, G, chi)
        check(score, 24/2401 if n == 4 else 0.)
        ladder = "none"
        if n % 2 == 0:
            value = Fraction(factorial(n), (2*n-1)**n)
            check(b[n//2], (-1)**(n//2)*float(value))
            ladder = f"r={n//2}  {value}"
        print(f"{n}  {b[1]:12.9f}  {b[2]:12.9f}  {max(values):15.9f}   {ladder}")
        if n == 4:
            matched = rates
            flipped, reverse, _ = verify(G, chi, G, -chi)
            check(flipped, -np.array(b))
            check(reverse, np.array(rates)[:, ::-1])
    print("144 random registers and matched examples passed, peak score 24/2401")
    discrimination(matched)


if __name__ == "__main__":
    run()
