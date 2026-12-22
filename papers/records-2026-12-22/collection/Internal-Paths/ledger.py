"""Run python -B ledger.py. Requires NumPy and transport.py. No sampling."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log
import sys

sys.dont_write_bytecode = True
import numpy as np
from transport import build, final_operator

if not __debug__:
    raise SystemExit("Assertions must be enabled")


def h(values):
    return -sum(x * log(x) for x in values if x > 1e-12)


def eq(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2e-10)


def inspect(label, a, b, edges, expected):
    # Project only the pointer. The dilation flags remain coherent.
    H, seed = build(a, b, edges)
    q = len(seed)
    width = len(H) // (edges+1)
    init = np.eye(len(H))[:, seed]
    vals, vecs = np.linalg.eigh(H)
    eq(vals, np.repeat(2*np.arange(edges+1), width))
    for j in range(edges+1):
        block = vecs[:width, j*width:(j+1)*width]
        eq(block.conj().T @ block, np.eye(width)*comb(edges,j)/2**edges)
    half = (vecs * np.exp(-0.5j*np.pi*vals)) @ vecs.conj().T
    forward = half @ init
    ref, score = final_operator(a, b)
    np.testing.assert_allclose(forward[-width:], ref.reshape(width, q),atol=6e-8,rtol=0)
    spectra, back, probs = [], [], []
    for y in range(3):
        branch = forward.copy()
        branch[np.arange(len(H)) % 3 != y] = 0
        E = branch.conj().T @ branch
        spectra.extend(np.linalg.eigvalsh(E))
        probs.append(float(np.trace(E).real / q))
        returned = half @ branch
        eq(returned[width:], 0)
        back.append(returned[:width])
    eq(probs, expected)
    eq(probs[1]-probs[2], score)
    Z = np.hstack(back)
    eq(np.linalg.eigvalsh(Z.conj().T @ Z), sorted(spectra))
    rho = Z @ Z.conj().T / q
    delta = h(spectra) / q
    eq(h(np.linalg.eigvalsh(rho)), log(q)+delta)
    assert -1e-12 <= delta <= h(probs)+1e-12
    r = sum(x > 1e-10 for x in spectra)
    print(label, "edges", edges, "width", width, "q", q)
    print("  p(0,+,-)", " ".join(f"{x:.9f}" for x in probs))
    print("  effects", " ".join(f"{abs(x):.8f}" for x in spectra))
    print(f"  rank {r}  H(Y) {h(probs):.9f}  delta {abs(delta):.9f}"
          f"  recoverable {h(probs)-delta:.9f}  exact block rate {log(r/q):.9f}")
    print(f"  asymptotic Markov letters per erase {abs(delta)/(log(2)-h([.1,.9])):.9f}")
    # Work in units k_B T, with beta times one Hamiltonian unit set to 1.
    start = edges + log(sum(exp(-2*j) for j in range(edges+1))) + log(width/q)
    print(f"  initial excess {start:.9f}  internal part {log(width/q):.9f}"
          f"  stationary ceiling {comb(edges, edges//2)/2**edges:.9f}")


def runs(n, k):
    return int(n == 0) if k == 0 else (comb(n-1, k-1) if n >= k else 0)


def clean_probability(L, M):
    # Condition on first letter zero by symmetry. Protect end and interior counts.
    # An assignment with s switches has weight 9^(L+1-s) / 10^(L+1).
    points = 0
    for n0, end in product(range(L+1), range(2)):
        K = comb(L, n0)
        slots = K
        for s in range(end, L+2, 2):
            count = runs(n0+1+(end==0), 1+s//2)*runs(L-n0+end, (s+1)//2)
            take = min(slots, M*count)
            points += take*9**(L+1-s)
            slots -= take
            if slots == 0:
                break
        assert slots == 0
    return F(points, M*10**(L+1))


def brute(L, M):
    bins = {}
    for tail in product(range(2), repeat=L+1):
        equal = sum(i == j for i, j in zip((0,)+tail, tail))
        group = bins.setdefault((sum(tail[:-1]), tail[-1]), [])
        group.extend([9**equal]*M)
    count = sum(sum(sorted(items, reverse=True)[:len(items)//M]) for items in bins.values())
    return F(count, M*10**(L+1))


if __name__ == "__main__":
    I = np.eye(2)
    T = np.diag([1, 1j])
    U = np.diag([1, -1])
    X = np.array([[0, 1], [1, 0]])
    for g, sign in ((T, -1), (U, 1)):
        w, score = final_operator([X, g, X, g], [X, g.conj().T, X, g.conj().T])
        eq(score, sign)
        eq(np.linalg.norm(w[:, :, :, sign, :])**2, 4)
    print("Perfect hidden sign test: quarter -1, half +1")
    inspect("Quarter", [T], [I], 4, [0, .75, .25])
    inspect("Half", [U], [I], 4, [0, .5, .5])
    inspect("Lossy", [np.array([[3, -2], [4, 1.5]])/5, np.diag([1, .5j])],
            [np.array([[3, 2j], [4j, 1.5]])/5, np.diag([-.5, -1j])],
            8, [39/64, 107/640, 143/640])
    for L, M in product(range(8), (1, 2, 3, 18)):
        assert brute(L, M) == clean_probability(L, M)
    rate = log(2)-h([.1, .9])
    print(f"Markov nats/letter {rate:.9f}, pure bits/letter {rate/log(2):.9f}")
    print("Maximum blank probability from protected Markov order")
    print(" L         M=2          M=3          M=18         M=256       M=2^32")
    for L in (8, 16, 32, 64, 128, 256):
        vals = [clean_probability(L, M) for M in (2, 3, 18, 256, 2**32)]
        assert all(F(1, M) <= p < 1 for p, M in zip(vals, (2, 3, 18, 256, 2**32)))
        print(f"{L:3}", " ".join(f"{float(p):.10f}" if p < F(999999999,10**9)
                                else f"1-{float(1-p):.3g}" for p in vals))
    for M in (2, 3, 18, 256, 2**32):
        L = next(i for i in range(257) if clean_probability(i, M) >= F(99, 100))
        print(f"M={M} first L at 99% {L}: {float(clean_probability(L,M)):.10f}")
    print("PASS endpoint, dephasing spectrum, return, entropy and protected slot counts")
