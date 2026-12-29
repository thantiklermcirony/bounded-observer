"""Exchange measurements on a common hidden clock. Standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import ceil, log, cos, sqrt, hypot
from random import Random


def example():
    # T exponential with rate 1. The exact cosine mean is 1/(1+omega^2).
    m2, m4 = Q(1, 5), Q(1, 17)
    c = (1 + m2) / 2
    second = (3 + 4 * m2 + m4) / 8
    gap = second - c * c
    assert (c, second, gap) == (Q(3, 5), Q(41, 85), Q(52, 425))
    print("Single correlation, simultaneous product, covariance:", c, second, gap)
    print("Groups of two repeats for each simple error <= 5%:", ceil(32 * log(20) / float(gap)**2))


def lattice():
    # Exchange with an idle four-level carrier exposes the phases relative
    # to the zero energy. The irrational entry makes both orbits aperiodic.
    # We add 2*pi only to the third energy while waiting integer gaps.
    from math import pi
    from cmath import exp
    for t in range(1, 21):
        phases = lambda b: [exp(1j*t*x) for x in (0, 1, b, sqrt(2))]
        assert max(abs(x-y) for x, y in zip(phases(2), phases(2+2*pi))) < 1e-12
    print("Integer-gap alias: 20 finite phase comparisons passed.")


def min_counts(diff):
    # Given equal-length active words, occupancy differences sum to zero.
    # To cancel all label differences, idle words need this same minimum.
    return sum(max(x, 0) for x in diff)


def word_pairs(k, n):
    # q+d*sqrt(2) is encoded as the tuple (q,d).
    freq = Counter({(0, 0): 1})
    energies = [(0, 0), (1, 0), (k, 0), (0, 1)]
    for _ in range(n):
        new = Counter()
        for (q, d), count in freq.items():
            for i, j in energies:
                new[q+i, d+j] += count
        freq = new
    assert sum(freq.values()) == 4**n
    return sum(w*w for w in freq.values())


def aliases():
    print("k | minimum simultaneous carriers | exact signed product gap")
    for k in range(2, 10):
        r = 2*k
        least = r+1
        # Both candidate spectra are compared. If no term is different,
        # all allowed record probabilities stay identical after each bell.
        for x, y, z in product(range(-r, r+1), repeat=3):
            n = min_counts((-x-y-z, x, y, z))
            if n > r:
                continue
            u = (x+k*y, z)
            v = (x+(k+1)*y, z)
            for a,b in [u, v]:
                assert abs(a) <= 2*k*(k+1) and abs(b) <= 2*k
            if (u == (0,0)) != (v == (0,0)):
                least = min(least, 2*n)
        assert least == 2*k
        for n in range(1,k+1):
            gap = Q(word_pairs(k,n)-word_pairs(k+1,n),16**n)
            assert gap == (Q(2*k, 16**k) if n == k else 0)
        print(k, least, gap)


def returns():
    # A finite illustration of returning near the origin before sampling
    # the next step. These are underlying phases, not measured quantum data.
    from cmath import exp
    random = Random(389)
    now = (1+0j, 1+0j)
    selected = []
    radius = 0.4
    for j in range(200000):
        seen = hypot(abs(now[0]-1),abs(now[1]-1)) < radius
        gap = random.expovariate(1)
        step = exp(1j*gap),exp(1j*sqrt(2)*gap)
        now = now[0]*step[0], now[1]*step[1]
        if seen:
            assert hypot(abs(now[0]-step[0]),abs(now[1]-step[1])) <= radius+1e-12
            selected.append(step[0].real)
        if j+1 in (50000,200000):
            assert len(selected)>300
            print("Illustration: selected",len(selected),"of",j+1,"steps; cosine mean",
                  format(sum(selected)/len(selected),".4f"),"against expectation 0.5")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the replay.")
    example()
    lattice()
    aliases()
    returns()
