"""R459. Exact subset counts and synthetic product-law controls.

Python 3.11, standard library only. Positive integer weights sum to N-1.
Coverage means that every sum 0,...,N-1 occurs. Entropies are in nats.
All counts, product comparisons and marginal tests use exact arithmetic.
Only logs and displayed entropies use floating point.
"""
from fractions import Fraction
from math import fsum, log, prod

errors = (Fraction(0), Fraction(1,4), Fraction(1,2))
tol = 2e-12


def partitions(n, minimum=1):
    if n == 0:
        yield ()
        return
    for w in range(minimum,n+1):
        for tail in partitions(n-w,w):
            yield (w,)+tail


def coefficients(weights, odds=None):
    # Coefficients of the product of (a_i + b_i z^w_i). In product-law
    # controls divide by their sum to get the exact bin probabilities.
    out = [1]
    for i,w in enumerate(weights):
        a,b = (1,1) if odds is None else odds[i]
        new = [0]*(len(out)+w)
        for j,v in enumerate(out):
            new[j] += a*v
            new[j+w] += b*v
        out = new
    return out


def threshold(N,e):
    lo,hi = 1-float(e),1+float(e)
    return 2/N*(lo*log(2*lo)+hi*log(2*hi/3))


def box(N,e,j):
    # Integer numerators over N times the denominator of e. Saturate
    # the two lower endpoint and two upper interior constraints.
    a,b = e.numerator,e.denominator
    mass = [b]*N
    mass[0] = mass[-1] = b-a
    mass[j] = mass[-1-j] = b+a
    assert sum(mass) == N*b
    return mass


def kl(P,Q):
    x,y = sum(P),sum(Q)
    return fsum(a*log((a*y)/(b*x)) for a,b in zip(P,Q))/x


def check_partitions(N):
    m = N.bit_length()-1
    binary = tuple(2**i for i in range(m))
    all_lists = covered = canonical = alternatives = biased = 0
    smallest = N**2
    for weights in partitions(N-1):
        all_lists += 1
        counts = coefficients(weights)
        if not all(counts):
            continue
        covered += 1
        k = len(weights)
        assert sum(counts) == 2**k and counts[0] == counts[-1] == 1
        assert counts == counts[::-1]
        if k <= m:
            assert weights == binary and counts == [1]*N
            canonical += 1
            continue
        alternatives += 1
        j = counts.index(max(counts))
        assert 0 < j < N//2 and counts[j] == counts[-1-j] >= 3
        smallest = min(smallest,counts[j])
        # Exact AM-GM certificate at the uniform law. The largest possible
        # product of normalized bin probabilities is (3/4)^2 / N^N.
        assert 16*prod(counts)*N**N <= 9*sum(counts)**N

        for odds in ([(1,1)]*k, [(2,3)]*k,
                     [(1+(i%4), 1+((2*i+w+1)%5)) for i,w in enumerate(weights)]):
            Q = coefficients(weights,odds)
            assert sum(Q) == prod(a+b for a,b in odds)
            # Products of opposite masses have the same two denominators.
            for b in range(N//2):
                assert Q[b]*Q[-1-b] >= counts[b]**2*Q[0]*Q[-1]
            biased += int(odds != [(1,1)]*k)
            for e in errors:
                bound = threshold(N,e)
                assert kl(box(N,e,j),Q) >= bound-tol
                if e:
                    # A second, asymmetric law in the same relative box.
                    a,b = e.numerator,e.denominator
                    P = [b+a*(-1)**i for i in range(N)]
                    assert sum(P) == b*N and kl(P,Q) >= bound-tol
    assert covered == canonical+alternatives and canonical == 1
    assert smallest == 3
    print(f"{N:3} {all_lists:9} {covered:8} {alternatives:12} {smallest:10} {biased:10}")


def witness(N):
    m = N.bit_length()-1
    weights = sorted([2**i for i in range(m-1)]+[1,N//2-1])
    k = len(weights)
    assert k == m+1 and sum(weights) == N-1
    counts = coefficients(weights)
    assert counts == [1]+[2]*(N//2-2)+[3,3]+[2]*(N//2-2)+[1]
    row = []
    for e in errors:
        P = box(N,e,N//2-1)
        # Each sign configuration of sum j receives this exact mass.
        per_config = [Fraction(a,sum(P)*b) for a,b in zip(P,counts)]
        assert sum(q*c for q,c in zip(per_config,counts)) == 1
        assert all(abs(Fraction(N*a,sum(P))-1) <= e for a in P)
        for i,w in enumerate(weights):
            without = coefficients(weights[:i]+weights[i+1:])
            high = sum(c*per_config[j+w] for j,c in enumerate(without))
            assert high == Fraction(1,2)
        # Fair marginals make the reference product uniform on 2^k states.
        corr = fsum(c*float(q)*log(float(q*2**k)) for q,c in zip(per_config,counts))
        assert abs(corr-kl(P,counts)) < tol
        assert abs(corr-threshold(N,e)) < tol
        row.append(corr)
    print(f"{N:3} {k:6}"+''.join(f" {x:14.10f}" for x in row))


if __name__ == "__main__":
    print("Exhaustive integer partitions. Peak column is the smallest alternative peak count.")
    print("  N     lists  covered alternatives       peak     biased")
    for size in (4,8,16,32):
        check_partitions(size)
    print("Sharp witness. Uniform within each bin, every sign marginal exactly fair.")
    print("  N  signs            e=0         e=0.25          e=0.5")
    for size in (4,8,16,32,64,256):
        witness(size)
    print("All checks passed. Biased products and laws inside the box are test cases.")
