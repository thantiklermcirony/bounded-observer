"""Finite event bound with exact integer and rational arithmetic. Python 3.11."""
from fractions import Fraction as F
from math import comb


def weights(n):
    w = [1]
    for k in range(n):
        w.append(w[-1]*(n-k)//(k+1))
    return w


def inv_exp(t, cutoff=200):
    # The omitted terms are nonnegative, so this rounds the tail UP.
    assert t >= 0
    total, term = F(1), F(1)
    for i in range(1, cutoff+1):
        term *= t/i
        total += term
    return 1/total


def test(N,n,top,threshold,contact=F(1)):
    c = weights(N)
    in_tail = F(sum(c[top+1:]), 2**N)
    words = sum(c[threshold:])
    # Starting at k=threshold, evaluate sum binomial(N,k)3^k exactly.
    numerator = 0
    for coeff in reversed(c[threshold:]):
        numerator = 3*numerator + coeff
    ideal = F(numerator * 3**threshold, 4**N)
    gap = F(threshold-top)-F(3*N,16)
    assert gap > 0
    exponent = gap**2/(2*n*contact**2)
    small = F(words,2**(N-n))*inv_exp(exponent)
    chance = in_tail+small
    print(N,n,top,threshold,"shortfall",float(gap),"exponent",round(float(exponent),6))
    print(" target %.10f   input tail %.10g   rare rank %.10g" %
          (ideal, in_tail, small))
    print(" allowed <= %.10g   TV >= %.10f" % (chance,ideal-chance))
    return ideal,chance


if __name__ == "__main__":
    print("Fair to 75/25. Threshold includes equality. Rational checks before rounding.")
    ideal, allowed = test(10000,1900,5150,7470)
    assert ideal > F(3,4)
    assert allowed < F(1,100)
    ideal, allowed = test(10000,1900,5200,7500)
    assert ideal > F(1,2)
    assert allowed < F(1,1000)
    print("No sampling. Each tail certificate uses the first 201 terms.")

    N, w = 10000, 2500
    c = weights(N)
    n = 1896
    contact = F(2*w*(n-1),n*n)
    print("Complete graph. Two-body change at the same allowed contact.")
    ideal, allowed = test(N,n,5150,7500,contact)
    central = comb(n,n//2)
    for k in range(5000,5003):
        assert c[k] <= c[k+w]*central
    prob = F(sum(c[5000:5003]),2**N)
    assert prob > F(23,1000) and allowed < F(25,10000)
    print("Two-body outside bipartite class %.10f"%prob)
    n, threshold=1912,7504
    print("Arbitrary order. Match one event exactly.")
    energy = [max(w-3*j,2*(j-930),0) for j in range(n+1)]
    assert max(energy) == w and min(energy) == 0
    assert max(abs(a-b) for a,b in zip(energy,energy[1:])) == 3
    ideal, allowed = test(N,n,5150,threshold,F(3,2))
    first = threshold-w
    battery = weights(n)
    for k in range(first,5151):
        r = k-first
        y = threshold+r%2
        j = 930+r//2
        assert y+energy[j]==k+w and battery[j]*c[y]>=c[k]
    prob = F(sum(c[first:5151]),2**N)
    untouched = F(sum(c[threshold:]),2**N)
    assert untouched < ideal < untouched+prob and allowed<F(14,10000)
    print("Adjustable event range %.10f to %.10f"%(untouched,untouched+prob))
    print("Neither construction is a full stream simulator.")
