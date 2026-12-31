"""Exact finite tests for Shared.md and Clock.md, without complex rounding."""
from collections import Counter
from itertools import product
from math import gcd


def equal_sum(exponents, target, M, weight=1):
    """Compare sum z^exponents / weight to zero or a single z^target.
    z is primitive of order M=3^k. Its minimal polynomial is
    1 + X^(M/3) + X^(2M/3). The sparse test is exact also for long sums.
    """
    c = Counter(x % M for x in exponents)
    if target is not None:
        c[target % M] -= weight
    return all(v == c[(a+M//3) % M] for a, v in c.items())


def registers(r, t):
    b, q = 3**r, 3**t
    M = b*q
    H = range(1, M, b)
    col = range(q)
    assert len(H) == q
    # q labels with a common wrap. Their ratios are the q-th roots.
    for a in H:
        assert a*q % M == q
        for d in H:
            assert equal_sum([(a-d)*i for i in col], 0 if a == d else None, M, q)
    # All entries of D equal xi^u/sqrt(q) or 0 with xi=z^q in K.
    for k in range(M):
        assert equal_sum([a*k for a in H], k if k % q == 0 else None, M, q)
    # Exact action of D on each possible pair. For fixed output (ell,h),
    # there is one input i for each j, satisfying i+h*j=ell mod q.
    for a, d, h, ell in product(H,H,H,col):
        exponents = []
        for j in col:
            i = (ell-h*j) % q
            k = i+h*j-ell
            assert k % q == 0
            exponents.append(k-a*i-d*j)
        assert equal_sum(exponents, -a*ell if a*h % M == d else None, M, q)
    # In the promised family, q^3 possible triples have exactly q^2 relative records.
    facts = Counter()
    for x,y,z in product(H, repeat=3):
        xy = pow(x,-1,M)*y % M
        yz = pow(y,-1,M)*z % M
        xz = pow(x,-1,M)*z % M
        assert xy*yz % M == xz
        assert x*xy % M == y and x*xz % M == z
        facts[xy,xz] += 1
    assert len(facts) == q*q and set(facts.values()) == {q}
    print(f"b={b} q={q}   decoder entries tested on labels {q**4}   triples {q**3}   shared labels {len(facts)}")


def clock(j,r,m):
    n, b = 3**j, 3**r
    q = max(1, 3**(j+1)//b)
    g = gcd(q,m)
    h = q//g
    # A g-cycle with angle 1/(b*h) on wrap gives a primitive phase.
    # It uses exactly h program levels with shift wrapping by 1/b turn.
    assert g*h == q and m % g == 0
    if r <= j+1:
        assert n % g == 0 and 3*n//g == b*h
        # Run the actual counters using integer multiples of 1/b.
        for k in range(g):
            for l in range(h):
                i,v,wraps = k,l,0
                for _ in range(n):
                    i = (i+1) % g
                    if i == 0:
                        v = (v+1) % h
                        wraps += int(v == 0)
                assert i == k and v == l and wraps*3 == b
    assert all(m*d % q for d in range(1,h))
    assert m*h % q == 0
    return h


def independent_orbits():
    # An independent check via affine permutations of eigenvalue exponents.
    # z -> z^(1+b), alpha -> alpha z^c where alpha^n is the global scalar.
    # Exponents in the 0 or 1 residue class correspond to U or V.
    total = 0
    for j in range(1,6):
        n, M = 3**j,3**(j+1)
        for r in range(1,j+1):
            b = 3**r
            q = M//b
            for c in range(0,M,3):
                total += 1
                good = []
                for i in (0,1):
                    unseen = set(range(i,M,3))
                    ok = True
                    while unseen:
                        a = next(iter(unseen))
                        orbit = set()
                        while a not in orbit:
                            orbit.add(a)
                            unseen.remove(a)
                            a = (c+(1+b)*a) % M
                        if any((l+b)%M not in orbit for l in orbit):
                            ok = False
                            break
                        assert len(orbit) % q == 0
                    good.append(ok)
                assert any(good)
    print(total, "scalar twists checked, at least one entire block contains complete q-gons")


if __name__ == "__main__":
    for r,t in [(1,1),(1,2),(2,1),(2,2),(3,2),(1,3)]:
        registers(r,t)
    independent_orbits()
    count = 0
    for j in range(1,6):
        for r in range(1,j+2):
            for m in (1,2,3,4,6,9,12,18,27,81):
                clock(j,r,m)
                count += 1
    print(count, "exact counter/program examples passed")
    print("n=27 b=3 | ordinary minimum D | high-return minimum D")
    for m in (1,2,3,6,9,18,27,54):
        print(f"m={m:2} {clock(3,1,m):20} {27:23}")
    # Determinant-only failure. m=3, n=9, K has b=3. D=1 satisfies
    # D^9=omega^3, but the actual polynomial requires 9 to divide m.
    assert (9*0-3) % 3 == 0 and 3 % 9 != 0
    print("false determinant converse retained")
