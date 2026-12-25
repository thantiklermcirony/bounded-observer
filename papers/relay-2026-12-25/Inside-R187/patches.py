"""R187. Independent patches. Standard-library rational checks and examples."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt


def fall(n, j):
    return comb(n, j) * factorial(j)


def cos_bracket(x):
    assert 0 <= x <= 1
    s = sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(9))
    return s - x**18 / factorial(18), s


def amplitude_bound(lo, hi):
    # R186 Errors sections 2-3. Projection norms differ by at most 0.010.
    d = 10**10
    eps = F('0.010')
    a, b = [isqrt(x.numerator * d**2 // x.denominator) for x in (lo, hi)]
    assert F(a, d) > eps
    return (F(a, d) - eps)**2, (F(b + 1, d) + eps)**2


def bin_below(n, k, p):
    a, b = p.numerator, p.denominator
    return F(sum(comb(n, j) * a**j * (b-a)**(n-j) for j in range(k)), b**n)


n = 64
a, A = [x**(n-1) for x in cos_bracket(F(4, n))]
b, B = [(1 + x**(n-2))/2 for x in cos_bracket(F(8, n))]
q0, z0, r0 = (1-2*A+b)/4, (1+2*a+b)/4, (1-B)/4
q, _ = amplitude_bound(q0, (1-2*a+B)/4)
z, _ = amplitude_bound(z0, (1+2*A+B)/4)
r, R = amplitude_bound(r0, (1-b)/4)
assert q > F('0.007953') and z > F('0.875178')
assert r > F('0.043801') and R < F('0.052573')
eligible = 2*q*z + 4*r*r
within = q*z / (q*z + 2*R*R)
assert eligible > F('0.0215') and within > F('0.557')
alpha = 1 - bin_below(128, 56, F(1, 3))
miss = bin_below(8000, 128, F('0.0215')) + bin_below(128, 56, F('0.557'))
assert alpha < F('0.009') and miss < F('0.003')
print("64 per patch. Reference pair probabilities, rounded.")
print(f"11 {float(q0):.9f}   00 {float(z0):.9f}   each split {float(r0):.9f}")
print("Vector tolerance 0.010 per patch. Eligible > 0.0215, within given eligible > 0.557.")
print("8000 blocks, first 128 eligible, threshold 56. Size < 0.009, power > 0.997.")

# Exact sample-without-replacement law for the exchangeable null.
# Enumerate all binary strings with t successes in M patches of k records.
def check_conditional(m, k, t):
    hist = [0] * (m+1)
    for xs in product(range(k+1), repeat=m):
        if sum(xs) != t:
            continue
        weight = 1
        for x in xs:
            weight *= comb(k, x)
        hist[xs.count(2)] += weight
    total = comb(m*k, t)
    assert sum(hist) == total
    for j in range(m+1):
        empirical = F(sum(count * fall(i, j) for i, count in enumerate(hist)), total)
        exact = F(fall(m, j) * comb(k, 2)**j * comb((m-j)*k, t-2*j), total) if t >= 2*j else F(0)
        assert empirical == exact
        formula = F(fall(m, j) * comb(k, 2)**j * fall(t, 2*j) *
                    fall(m*k-t, (k-2)*j), fall(m*k, k*j))
        assert formula == exact


cases = 0
for m in (2, 3, 5):
    for k in (2, 3, 4, 5):
        for t in range(m*k+1):
            check_conditional(m, k, t)
            cases += 1
print(f"{cases} conditional laws including both endpoints. All collision moments agree.")

# Pair identity after a binary detector channel and exact chi-squared cost.
for size in (4, 8, 16, 64, 256, 1024):
    # A synthetic two-point patch bias for testing algebra only.
    p, cov = F(1, size), F(1, size**2)
    for false, hit in [(F(0), F(1)), (F(1, 100), F(4, 5)), (F(0), F(1, 10))]:
        u = false + (hit-false)*p
        d = (hit-false)**2 * cov
        t = u*(1-u)
        q, r, z = u*u+d, t-d, (1-u)**2+d
        assert min(q, r, z) >= 0 and q+2*r+z == 1
        assert q*z - r*r == d
        D = q*z+2*r*r
        assert D == 3*r*r+d
        assert q*z/D - F(1, 3) == 2*d/(3*D)
        cost = sum((x-y)**2/y for x, y in zip((q, r, r, z), (u*u, t, t, (1-u)**2)))
        assert cost == (d/t)**2
print("18 binary channel cases. Conditional advantage and chi-squared identity agree.")

# k=2, toy limit nu=4, L=1/20. The optimal event is at least one collision.
# m1/m0=13/4 > exp(m1-m0)=exp(9/10). Rational exp brackets.
def exp_minus(x):
    assert 0 < x <= 2
    s = sum((-x)**j / factorial(j) for j in range(31))
    return s-x**31/factorial(31), s


m0, m1 = F(2, 5), F(13, 10)
a, A = exp_minus(m0)
b, B = exp_minus(m1)
assert m1*b > m0*A
assert F('0.397788') < a-B < A-b < F('0.397789')
print("Illustrative nu=4, exposure 1/20. Limiting optimal TV in (0.397788, 0.397789).")

# Reversible nearest-neighbour sum at a pulse, eigenvalues in {-1,0,1}.
trials = 0
for n in range(1, 8):
    for word in product((-1, 0, 1), repeat=n):
        scratch = [0]*n
        for i, v in enumerate(word):
            if i:
                scratch[i-1], scratch[i] = scratch[i], scratch[i-1]
            scratch[i] = (scratch[i]+v) % (2*n+1)
        value = (scratch[-1]+n) % (2*n+1) - n
        assert value == sum(word)
        for i in reversed(range(n)):
            scratch[i] = (scratch[i]-word[i]) % (2*n+1)
            if i:
                scratch[i-1], scratch[i] = scratch[i], scratch[i-1]
        assert not any(scratch)
        trials += 1
print(f"{trials} nearest-neighbour sum paths recover the signed sum and clear all scratch.")
print("PASS")
