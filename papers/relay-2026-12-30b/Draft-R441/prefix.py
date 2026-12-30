"""R441. Exact arithmetic for uniform quiet branches and a persistent warning."""
from fractions import Fraction
from math import log2, comb, ceil

p = Fraction(3, 4)
print("Survival 3/4, equal quiet letters, exponent at R=1/2",
      f"{-0.5*log2(float(p)):.8f}")
print("N   log2 m   strongest tick    lower       last        -log2(lower)/N")
for n in (16, 32, 64, 128, 256, 512):
    m = 2**(n//2)
    bounds = [p**j * max(Fraction(0), 1-Fraction(m, 2**j)) for j in range(n+1)]
    j = bounds.index(max(bounds))
    assert j == n//2 + 2
    assert 0 < bounds[-1] < bounds[j] <= p**(n//2)
    print(f"{n:3d}    {n//2:3d}        {j:3d}        {float(bounds[j]):.4g}   "
          f"{float(bounds[-1]):.4g}      {-log2(float(bounds[j]))/n:.8f}")

# K1, K2 with probability 1-p of absorption, all inputs equally hazardous.
tol = Fraction(1,100)
p = 1 - Fraction(2*99,100**2)
L = 0
while p**L > tol:
    L += 1
assert L == 231 and p**L <= tol < p**(L-1)
print("Coordinate example p", p, "one percent cutoff", L)

# Safe direction, and on a second input three alternatives of total weight 1.
# Quiet letters with probabilities 1/4 each, warning 1/2 on the second input.
# Any strategy on a given latent branch has some conditional population x in
# the second input. The maximal probability of accumulating k exceptional
# quiet letters before warning, in n visits, obeys this endpoint recursion.
dp = [Fraction(1)]+[Fraction(0)]*6
for n in range(1, 61):
    dp = [Fraction(1)] + [max(dp[i], (dp[i]+dp[i-1])/4) for i in range(1,7)]
    for i, entry in enumerate(dp):
        assert entry <= Fraction(1,3)**i
        assert sum(comb(n,j) for j in range(min(n,i)+1)) <= (i+1)*n**i
print("Rare quiet letters at 60 visits, count and probability ceiling")
for i, value in enumerate(dp[1:],1):
    print(i, f"{float(value):.9f}", Fraction(1,3)**i)
print("All prefix, cutoff and polynomial-count checks passed.")
