"""Recompute Thermal.md offline with Python 3.10+ and NumPy.
Exact integer thresholds for reset success. Entropies in bits, rounded to print.
"""
from math import comb, fsum, log2, isclose, sqrt
import numpy as np

N, m = 442, 37
D = [comb(N, k) for k in range(N+1)]
ns = [2, 3, 4]
ps = [1/n**2 for n in ns]


def entropy(row):
    return fsum(-x*log2(x) for x in row if x > 0)


def binary(p):
    return entropy([p, 1-p])


def close(a, b):
    assert isclose(a, b, abs_tol=2e-10, rel_tol=1e-11), (a, b)


def blank_bits(weights, den):
    # Sector k has D[k] equal masses, each weights[k]/den.
    def numerator(a):
        return sum(min(1 << a, d)*w for d, w in zip(D, weights))

    lo, hi = -1, N
    while hi-lo > 1:
        mid = (lo+hi)//2
        if 100*numerator(mid) >= 99*den:
            hi = mid
        else:
            lo = mid
    assert 100*numerator(hi-1) < 99*den <= 100*numerator(hi)
    return hi, numerator(hi-1)/den, numerator(hi)/den


def rare_record(law, t, residual):
    # A common exterior state plus a distinguishable record of the whole word.
    # Within each sector the reduced density is (1-t)|uniform><uniform| + t I/d.
    def sector(d):
        if d == 1:
            return 0.
        u = t*(1-1/d)
        return binary(u) + u*log2(d-1)

    value = fsum(prob*sector(d) for prob, d in zip(law, D))
    assert t*residual-1e-12 <= value <= t*residual+binary(t)+1e-12
    # Direct contraction of the exterior for small d, including nonuniform phases.
    for d in [1, 3, 10, 35]:
        exterior = np.column_stack([sqrt(1-t)*np.ones(d), sqrt(t)*np.eye(d)])
        branches = np.exp(.3j*np.arange(d))[:, None]*exterior/sqrt(d)
        close(entropy(np.linalg.eigvalsh(branches@branches.conj().T)), sector(d))
    print(f"  whole word readable on {t:.1%}: lower={t*residual:.8f}"
          f" example={value:.8f} upper_for_example={t*residual+binary(t):.8f}")


def summary(n):
    p = 1/n**2
    den = (n*n)**N
    w = [(n*n-1)**(N-k) for k in range(N+1)]
    assert sum(d*a for d, a in zip(D, w)) == den
    law = [d*a/den for d, a in zip(D, w)]
    count = entropy(law)
    word = N*binary(p)
    residual = fsum(a*log2(d) for a, d in zip(law, D))
    close(residual, word-count)
    bit_outside = max(0., residual-N*binary(.01))
    print(f"n={n} word={word:.8f} count={count:.8f} residual={residual:.8f}"
          f" leakage_1pct_bound={bit_outside:.8f}")
    print("  min pure bits at 99%%=%d success previous=%.9f at threshold=%.9f"
          % blank_bits(w, den))
    rare_record(law, .01, residual)
    odd = fsum(law[1::2])
    close(odd, (1-(1-2*p)**N)/2)
    r = 2*p*(1-p)
    fail = (1-r)**m
    extra = 2*odd*(1-fail)/r
    close(extra, 2*odd*fsum((1-r)**i for i in range(m)))
    full = word + extra*binary(p)
    kept = count + odd*binary(fail)
    # Each recovery round's two raw answers have four possibilities.
    # From an unsuccessful previous A, the matched events 11 and 00 in
    # agreement coordinates both fail. The other two restore the pair.
    sf = [p*p, (1-p)**2, p*(1-p), p*(1-p)]
    s = 0.
    for _ in range(m):
        s = entropy(sf)+(sf[0]+sf[1])*s
    close(full, word+odd*s)
    print(f"  mean questions={N+extra:.8f} timeout={odd*fail:.10f}"
          f" full={full:.8f} kept_with_status={kept:.8f} erase={full-kept:.8f}")
    decision = [fsum(law[63:]), fsum(law[37:63]), fsum(law[:37])]
    return law, decision


print(f"N={N}, extra rounds={m}, exact all-sector purge={(max(D)-1).bit_length()} bits")
laws, decisions = zip(*(summary(n) for n in ns))


def information(rows, name):
    average = [fsum(col)/len(rows) for col in zip(*rows)]
    h = entropy(average)
    cond = fsum(map(entropy, rows))/len(rows)
    print(f"{name} H={h:.8f} H_given_n={cond:.8f} info={h-cond:.8f}")
    return h-cond


print("Uniform prior, one value of n throughout the 442 questions")
ik = information(laws, "count")
idec = information(decisions, "prefix decision")
# Spectrum of the equiprobable coherent ensemble from its 3 x 3 Gram matrix.
g = np.array([[(sqrt(p*q)+sqrt((1-p)*(1-q)))**N/3 for q in ps] for p in ps])
amps = np.sqrt(np.array(laws))
assert np.max(abs(g-amps@amps.T/3)) < 2e-13
eigs = np.linalg.eigvalsh(g)
assert eigs[0] > 0
chi = entropy(eigs)
assert idec < ik < chi < log2(3)
print(f"coherent mixture entropy={chi:.8f} rank={len(eigs)} log2(3)={log2(3):.8f}")
print("PASS: sectors and leakage, integer thresholds, recovery recursion, count and Gram checks.")
