"""Repeated packet choices. Standard library only. No draws are sampled.

Integer word masses give exact support sizes. Fractions and a geometric
remainder bound certify the public-history entropy bound. Other entropy
columns are floating-point illustrations.
"""

from fractions import Fraction as F
from math import comb, fsum, log2
from itertools import product


W = (459854, 223022, 211001, 92169, 13954)  # packets 8 down to 4
Z = 10**6
assert sum(W) == Z


def ln_bounds(x):
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    n = 18
    part = 2 * sum(y**i / i for i in range(1, 2*n, 2))
    tail = 2 * y**(2*n+1) / ((2*n+1) * (1-y*y))
    return part, part+tail


def entropy_bounds(probs):
    assert sum(probs) == 1 and min(probs) > 0
    lb, ub = ln_bounds(F(2))
    lo = hi = F(0)
    for p in probs:
        k = 0
        while p * 2**k < 1:
            k += 1
        a, b = ln_bounds(p * 2**k)
        lo += p * (k - b/lb)
        hi += p * (k - a/ub)
    return lo, hi


def public_bound():
    a = F('.082595')
    b = F('.125615')
    c = F('.0051583')
    A, B = 1/a, (1-c/a)/b
    assert A >= 1/b > B > 1/F('.137')
    assert A+B > 2/b
    t0, t1, t2 = 1-a, 1-1/(A+B), F('.950620')
    target = F('.950612')
    assert t0 < t1 < target < t2
    x, y = A*(1-t2), B*(1-t2)
    assert x > y > 1-x-y > 0
    a1, b1 = entropy_bounds((A/(A+B), B/(A+B)))
    a2, b2 = entropy_bounds((x, y, 1-x-y))
    assert (a2-b1)/(t2-t1) > b1/(t1-t0)
    z = (target-t1)/(t2-t1)
    low, high = (1-z)*a1+z*a2, (1-z)*b1+z*b2
    assert F('1.13802746') < low <= high < F('1.13802747')
    p = [F(w,Z) for w in W]
    h, h1 = entropy_bounds(p)
    assert F('1.87481997') < h <= h1 < F('1.87481998')
    known = sum(pi*u for pi,u in zip(p,[t0,1-b]+[F('.863')]*3))
    assert known == F('.89055746234')
    print('Entropy in one draw (bits) %.9f' % float(h))
    print('Public histories, upper if reused after reveal %.11f' % float(known))
    print('Cap breakpoints and entropy chord heights')
    for t, r in [(t0,F(0)), (t1,a1), (t2,a2)]:
        print('%.10f  %.10f' % (float(t), float(r)))
    print('At %.6f, lower bound on bits per round %.10f' % (float(target),float(low)))


def groups(n, weights=W):
    """Pairs (mass numerator per word, multiplicity), one per composition."""
    if len(weights) == 1:
        yield weights[0]**n, 1
        return
    for k in range(n+1):
        mul, base = comb(n,k), weights[0]**k
        for m, count in groups(n-k,weights[1:]):
            yield m*base, mul*count


def truncate(n):
    total = Z**n
    eps = total//100
    data = sorted(groups(n), reverse=True)
    assert sum(m*r for m,r in data) == total
    assert sum(r for _,r in data) == 5**n
    assert data[0] == (W[0]**n,1)
    if n <= 4:
        brute = [1]
        for _ in range(n):
            brute = [w*i for i in brute for w in W]
        assert sorted(brute,reverse=True) == [m for m,r in data for _ in range(r)]
    left, K = total-eps, 0
    terms = []
    def add(m, r):
        if m*r:
            terms.append(-r*(m/total)*log2(m/total))
    for m,r in data:
        if K == 0:
            assert r == 1 and m < left
            add(m+eps,1)
            left -= m
            K += 1
        elif left > m*r:
            add(m,r)
            K += r
            left -= m*r
        else:
            j,s = divmod(left,m)
            assert j+(s>0) <= r
            add(m,j)
            add(s,1)
            K += j+(s>0)
            assert left <= (j+(s>0))*m < left+m
            break
    else:
        raise AssertionError('invalid tail')
    used = sum(w**n for w in W)
    print(n,5**n,K,(K-1).bit_length(),'%.7f' % fsum(terms),
          '%.9g' % (used/total))


def branches():
    # An initially mixed five-state generator with two outgoing blank slots.
    # Swap the initial label into slot 1. Then entangle with slot 2.
    # Environment labels (initial purification, final generator) separate words.
    # The coherent alternative has no such separating labels.
    p = [F(w,Z) for w in W]
    word = list(product(range(5),repeat=2))
    gram = {(i,j): ((i,j),p[i]*p[j]) for i,j in word}
    assert sum(x[1] for x in gram.values()) == 1
    assert len(set(x[0] for x in gram.values())) == 25
    # Projecting onto the product of two coherent draw states accepts
    # with probability one for the pure output, sum p_i^2 p_j^2 for the mixture.
    overlap = sum(x[1]**2 for x in gram.values())
    assert overlap == sum(q*q for q in p)**2 < F(1,10)
    print('Two-slot coherent projector on classical product %.9f' % float(overlap))


if __name__ == '__main__':
    public_bound()
    branches()
    print('N exact_words K_at_TV_1pct bits_for_K min_H_bits overlap_reused_draw')
    for n in (1,2,4,8,16,32):
        truncate(n)
