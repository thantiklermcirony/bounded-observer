"""Integer and rational checks for the sharp radius. Python standard library."""
from math import comb
from fractions import Fraction
from itertools import combinations_with_replacement, product, combinations


def responses(p, n, k):
    def wins(a, b):
        return sum((i > j) * 2 + (i == j) for i in a for j in b)
    for i in range(k):
        yield Fraction(wins(p+(i,), n), 2*(len(p)+1)*len(n))
        yield Fraction(wins(p, n+(i,)), 2*len(p)*(len(n)+1))


def check(k, P, N):
    states = list(product(combinations_with_replacement(range(k), P),
                          combinations_with_replacement(range(k), N)))
    answers = [tuple(responses(p,n,k)) for p,n in states]
    expected = comb(k+P-1, P)*comb(k+N-1, N)
    assert len(set(answers)) == len(states) == expected
    separation = min(max(abs(a-b) for a,b in zip(u,v)) for u,v in combinations(answers,2))
    radius = Fraction(1,4*max(P*(N+1),N*(P+1)))
    assert separation == 2*radius
    print(k,P,N,len(answers),radius)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("K P N one-step signatures sharp radius")
    for size in [(2,1,1),(3,1,4),(3,4,1),(3,2,3),(3,3,2),(4,3,3)]:
        check(*size)
    count = comb(63487+500000-1,500000)**2
    bits = (count - 1).bit_length()
    assert bits == 572379
    print("Binary16, 500000 per class, minimum fixed-length bits",bits)
    print("Strict uniform radius",Fraction(1,4*500001*500000))
