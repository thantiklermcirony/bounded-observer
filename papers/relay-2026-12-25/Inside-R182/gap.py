"""R182, Gap.md. Exact rational certificates on the entire interval 0 <= x <= 1."""
from fractions import Fraction as F
from math import comb, factorial


def moment(n, m):
    """Coefficient of t^(2m)/(2m)! in exp(t^2/2) times the number-state sum."""
    return sum(F(factorial(2*m) * comb(n, j),
                 2**(m-j) * factorial(m-j) * factorial(j))
               for j in range(min(m, n) + 1))


four = [moment(2*i, 2) for i in range(3)]
eight = [moment(2*i, 4) for i in range(3)]
assert four == [3, 39, 123] and eight == [105, 4305, 33705]
print("Fourth moments", *four)
print("Eighth moments", *eight)
delta = [sum(four[:i+1]) / 80000 for i in range(3)]
assert delta == [F(3,80000), F(42,80000), F(165,80000)]
print("Eigenvalue upper corrections", *delta)

# Trial weights are sqrt(8/9) times a rational factor.
weights = [F("0.942"), F("0.051"), F("0.004")]
leak = [F("0.00013"), F("0.00083"), F("0.00230")]
amplitude = [F("0.9709"), F("0.2288"), F("0.0660")]
for i in range(3):
    sep = 1 - (delta[i-1] if i else 0)
    assert eight[i] < (80000*sep*leak[i])**2
    ratio = F(comb(2*i,i), 36**i)
    assert amplitude[i]**4 < F(8,9)*ratio**2
    assert amplitude[i] > leak[i] > 0
    assert (amplitude[i] - leak[i])**2 > weights[i]
print("Unshifted vacuum weights exceed", *weights)
tail = [1-sum(weights[:i]) for i in range(4)]
for j in range(1, 4):
    assert 1 - tail[j] - delta[j-1] > 0  # beta_j > a_(j-1)
d1, d2, d20 = F("0.94"), F("0.992"), F("1.992")
assert 1 - tail[1] - delta[0] > d1 and 1 - delta[1] > d1
assert 1 - tail[2] - delta[1] > d2 and 1 - delta[2] > d2
assert 2 - tail[2] - delta[0] > d20
assert weights[0]/d20 + (1-weights[0])/d2 < F("0.532")

# Norm estimate for the two nonconstant modes on the indicated x ranges.
cut = F("0.79")
W1, W2 = F("0.0145"), F("0.00170")
assert W1 * ((1+cut/d1)**2 / weights[1] + (cut/d1)**2) < 1
assert W2 * (F("1.532")**2 / weights[2] + 1/d2**2) < 1
print("Shifted weight 1 exceeds", W1, "for x <=", cut)
print("Shifted weight 2 exceeds", W2, "for all x")

# Bound the phases by containing the whole gap interval between return points.
assert weights[0] > tail[1] > tail[2]
assert 1-delta[0] > F(1,5) and 1+delta[1]+cut < F(9,5)
assert 2-delta[0]+cut*(weights[0]-tail[2]) > F(27,10)
assert 2+delta[2]+1 < F(33,10)
# sin^2(pi/10)=(3-sqrt(5))/8 and sin^2(7pi/20)=(4+sqrt(10-2sqrt(5)))/8.
s1, s2 = F("0.095"), F("0.79")
upper = F("2.237")
assert upper**2 > 5 and 3-upper > 8*s1
assert 10-2*upper > (8*s2-4)**2 and 8*s2-4 > 0
for label, w, sine in (("low", W1, s1), ("high", W2, s2)):
    q = 4*weights[0]*w*sine
    assert q > F(1,200)
    print(label, "interval lower certificate", q)
print("Full interval q(x) > 1/200. No spectral truncation or x grid.")
