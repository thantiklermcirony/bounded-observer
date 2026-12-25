"""R135. Exact small examples of closed comparisons, with no measurement files."""
from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(F, row))
        for i in range(len(v)):
            x = v[i]
            if x:
                if i not in pivots:
                    pivots[i] = [t / x for t in v]
                    break
                v = [a - x*b for a, b in zip(v, pivots[i], strict=True)]
    return len(pivots)


def matmul(x, y):
    return [[dot(row, col) for col in zip(*y)] for row in x]


def shift(H, values):
    return [[x - (values[i] if i == j else 0)
             for j, x in enumerate(row)] for i, row in enumerate(H)]


def central(D, H):
    return all((D[i]-D[j])*x == 0
               for i, row in enumerate(H) for j, x in enumerate(row))


def quantum():
    # Full states A A, B, B with a battery excitation, A A with that excitation.
    # The total A charge has weights one and two. A separate sector has one A.
    counts = [(2, 0), (0, 1), (0, 1), (2, 0), (1, 0)]
    H = [[20, 1, 2, 0, 0],
         [1, 19, 3, 2, 0],
         [2, 3, 20, 1, 0],
         [0, 2, 1, 21, 0],
         [0, 0, 0, 0, 10]]
    # A finite list checks genuine interacting blocks, not just diagonal states.
    for a, b in product(range(-5, 6), repeat=2):
        D = [dot(n, (a, b)) for n in counts]
        assert central(D, H) == (2*a == b)
        if 2*a == b:
            G = shift(H, D)
            assert matmul(H, G) == matmul(G, H)
            assert D[:4] == [2*a]*4
            assert D[4] == a
    # A separate reference can supply one A. The two branches must then include it.
    # Total variable units Q = A count + 2 B count + number held by reference.
    q = (1, 2, 1)
    assert dot((-1, 0, 1), q) == dot((-2, 1, 0), q) == 0
    # If B has the same offset per object, conversion detects one net object.
    assert dot((2, -1), (1, 1)) == 1
    print('Interacting five-state comparison: 121 shifts. Invisible family (t, 2t).')



def sharp():
    # H=gX, H'=gX-dZ/2, initial positive X state and positive Z projector.
    # exp(-itH')=C*1-i*S*H', S=2 sin(Omega t/2)/Omega.
    # Check the coefficient of S^2 in the change of the probability.
    for g, d in product((F(2, 3), F(-2), F(1, 5)), (F(-3), F(1, 5), F(4))):
        H = [[0, g], [g, 0]]
        D = [d/2, -d/2]
        G = shift(H, D)
        w = 4*g*g+d*d
        assert matmul(G, G) == [[w/4, 0], [0, w/4]]
        assert (D[0]-D[1])*H[0][1] == d*g
        assert (sum(G[0])**2 - w/4)/2 == -g*d/2
        # At T=1/100 all 9 examples attain over 99.9% of the bound.
        z = w/10**4
        assert 0 < z < 1 and 1-z/12 > F(999, 1000)
    print('Short-time bound: 9 sharp quadratic coefficients. Fraction above 0.999 at T=0.01.')


def gap2(x, g):
    # Eigenvalue difference squared of [[x/2, g], [g, -x/2]].
    H = [[x/2, g], [g, -x/2]]
    s = matmul(H, H)
    assert s[0][1] == s[1][0] == 0 and s[0][0] == s[1][1]
    return 4*s[0][0]


def spectroscopy():
    for b, g, x in product((F(1, 7), F(3)), (F(2, 5), F(4)), range(-12, 13)):
        d = F(x, 7)
        assert gap2(d, g) == gap2(-d, g)
        a = gap2(d+b, g)
        c = gap2(d-b, g)
        assert (a-c)/(4*b) == d
        assert (a-gap2(d-b, g+1))/(4*b) == d+(g*g-(g+1)**2)/b
    # Unknown battery contribution lost to the nuisance direction (1,1).
    # Same amount in two channels cancels only in their difference.
    assert rank([[1, 1], [1, 1]]) == 1
    assert rank([[1, 1], [1, -1]]) == 2
    print('Two bias settings: 100 signed recoveries. One unbiased gap loses the sign.')


def dynamical_source():
    # Both sites can move. Diagonal changes on states with equal sites differ
    # from those on states with unequal sites. X flips a site, Z labels it.
    for h, k, lam in product((2, 4, 6), (1, 3), (F(2, 7), F(3), F(-5))):
        states = list(product((1, -1), repeat=2))
        H = [[(lam*x*y if (x, y) == (a, b) else
               h if (x, y) == (-a, b) else k if (x, y) == (a, -b) else 0)
              for a, b in states] for x, y in states]
        S = matmul(H, H)
        for i, (x, y) in enumerate(states):
            for j, (a, b) in enumerate(states):
                expected = (h*h + k*k + lam*lam if i == j else
                            2*h*k if (x, y) == (-a, -b) else 0)
                assert S[i][j] == expected
        ratio = ((h+k)**2 + lam**2)/((h-k)**2 + lam**2)
        assert ratio > ((h+k)**2 + lam**2 + 1)/((h-k)**2 + lam**2 + 1)
        assert central([1]*4, H)
        assert not central([x*y for x, y in states], H)
    print('Moving source: 18 Hamiltonian squares checked. Coupling magnitude enters gaps.')


def eta(x, y):
    # Synthetic sign convention. x and y represent g_A / g0 and g_B / g0.
    assert x > 0 and y > 0
    return 2*(x-y)/(x+y)


def factors(m, edges):
    # For these examples each connected component has a common response.
    return [[sum(c*x for c, x, j in zip(r, m, reg, strict=True) if j == group)
             for group in sorted(set(reg))] for r, reg in edges]


def binding():
    # A+A and B are linked by a measured release of one neutral energy unit.
    # Unknown t cancels from this release but changes differential acceleration.
    for i in range(-80, 76):
        t = F(i, 8)
        A, B = 10-t, 19-2*t
        assert 2*A-B == 1
        y1, y2 = A/10, B/19
        e = eta(y1, y2)
        assert e == 2*t/(380-39*t)
        assert 380*e/(2+39*e) == t
        assert y2/y1 == (2-e)/(2+e)
        assert eta(y1, (20-2*t)/20) == 0
        # Infer A from ratios and the independently observed release.
        assert 10/(20-19*(2-e)/(2+e)) == A
    # Vary the transfer without changing either of the individual calibrations.
    assert eta(F(9, 10), F(17, 19)) == F(2, 341)
    assert rank(factors([10, 19], [([2, -1], [0, 0])])) == 1
    assert rank(factors([10, 20], [([2, -1], [0, 0])])) == 0
    # If an unknown transfer contributes to the same row it absorbs the anchor.
    assert rank([[1, 1]])-rank([[1]]) == 0
    # Two components need independent calibration rows after pooling each group.
    reg = [0, 0, 1, 1]
    rows = [[2, -1, 0, 0], [0, 0, 2, -1]]
    assert rank(factors([10, 19, 5, 9], [(r, reg) for r in rows])) == 2
    print('Conversion plus relative fall: 156 offsets recovered. Example eta=2/341.')
    print('Zero binding contrast or a free transfer erases the anchor.')


def rubidium():
    # Source numbers transcribed from Asenbaum et al. and NIST. See README.md.
    a = F('84.9117897379')
    b = F('86.9091805310')
    # Sensitivity box only. No reliance on the sign of the experimental ordering.
    e = (F('1.6') + 2*(F('1.8') + F('3.4')))/10**12
    assert e == F(12, 10**12)
    for name, r in [('common per atom', a/b), ('proportional to nucleon count', 87*a/(85*b))]:
        # x=d85/mu85 and r*x=d87/mu87.
        d = abs(1-r)-e*(1+r)/2
        assert d > 0
        upper = e/d
        assert abs(eta(1+upper, 1+r*upper)) == e
        print('%s: |1-r|=%.9g, sensitivity |x|<=%.6g' % (name, abs(1-r), upper))
    assert eta(F(1, 2), F(1, 2)) == 0
    print('Common fractional change: zero relative signal. No raw experimental fit.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    quantum()
    sharp()
    spectroscopy()
    dynamical_source()
    binding()
    rubidium()
