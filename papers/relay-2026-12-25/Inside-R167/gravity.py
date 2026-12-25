"""R167. Positive transfer tables, pulse ratios and a stationary check.

Standard library. All comparisons use integers or fractions. Exponentials
for the example's probability intervals are enclosed by rational series.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def row_scale(row):
    return tuple(x / sum(row) for x in row)


def floor(x, y):
    return min(b/a for a, b in zip(x, y))


def loop(x, y, z):
    return floor(x, y)*floor(y, z)*floor(z, x)/(floor(y, x)*floor(z, y)*floor(x, z))


def maximal_sum(p):
    return sum(max(col) for col in zip(*p))


def contrasts(p):
    a = sum(s*(row[0]-row[1]) for row, (s, t) in zip(p, signs))/4
    b = sum(t*(row[2]-row[3]) for row, (s, t) in zip(p, signs))/4
    return a, b


signs = list(product((-1, 1), repeat=2))


def square(r):
    return [(1+r*s, 1-r*s, 1+r*t, 1-r*t) for s, t in signs]


def tables():
    small = [tuple(F(9 if i == j else 1) for j in range(3)) for i in range(3)]
    assert maximal_sum(map(row_scale, small)) == F(27, 11) > 2
    assert all(loop(*triple) == 1 for triple in permutations(small, 3))
    print("3 by 3. Sum of column maxima 27/11 > 2. All sampled triangles agree.")

    rows = square(F(4, 5))
    p = list(map(row_scale, rows))
    assert all(floor(x, y) == F(1, 9) for x, y in permutations(rows, 2))
    assert all(loop(*triple) == 1 for triple in permutations(rows, 3))
    assert maximal_sum(p) == F(9, 5) < 2
    a, b = contrasts(p)
    assert a == b == F(2, 5) and 8*a*a == F(32, 25) > 1
    print("4 by 4. All 24 triangles agree. Maxima sum 9/5 passes.")
    print("Both contrasts 2/5. Cubed score 32/25 > 1 rules out a Lorentz fit.")

    # Construct the positive fit for the same shape at r=7/10.
    r = F(7, 10)
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    assert 2*r*r < 1
    for row, (s, t) in zip(square(r), signs):
        assert row == tuple(1+r*s*u+r*t*v for u, v in directions)

    # An interior base state and two non-collinear directions in the same
    # four-transfer order fail a triangle once other preparations are included.
    x, y, z = ((F(1)+s, F(1)-s, F(1)+t, F(1)-t)
               for s, t in [(0, 0), (F(1, 2), 0), (F(1, 2), F(1, 2))])
    bad = loop(x, y, z)
    assert bad != 1
    print("The r=7/10 table fits. Extending the square order gives a loop ratio", bad)


def exp_interval(x, n=16):
    # Successive omitted terms have ratio at most x/(n+2).
    assert 0 <= x < n+2
    low = sum(x**j / factorial(j) for j in range(n+1))
    high = low + x**(n+1)/factorial(n+1)/(1-x/(n+2))
    return low, high


def odds(p):
    return (1-p)/p


def interval_budget():
    # High cost has low excitation probability. Sample proportions are a
    # hypothetical acceptance region, never observations from a device.
    h0, h1 = F(171, 100), F(190, 100)
    l0, l1 = F(15, 100), F(25, 100)
    for cost, p0, p1, lo, hi in [
            (F(9, 5), F(137, 1000), F(147, 1000), h0, h1),
            (F(1, 5), F(445, 1000), F(455, 1000), l0, l1)]:
        a, b = exp_interval(cost)
        assert odds(p1) < a <= b < odds(p0)
        margin = F(1, 200)
        assert exp_interval(lo)[1] < odds(p1+margin)
        assert odds(p0-margin) < exp_interval(hi)[0]
    assert 2*160000*margin**2 == 8
    assert 32/exp_interval(F(8))[0] < F(1, 20)
    bound = (h0-l1)/(h0+l1+h1+l1)
    assert bound == F(146, 411) and 8*bound**2 > 1
    print("16 simultaneous population intervals. Each contrast >= 146/411.")
    print("160000 trials per entry suffice for the stated >95% coverage.")


def chords():
    # In the unit interval a velocity from rational parameter a has
    # (1+v)/(1-v)=a^2. The minimum over the two extreme transfers
    # agrees with the chord endpoints and with the calibrated Doppler ratio.
    params = [F(k, 4) for k in range(1, 14)]
    states = []
    for a in params:
        v = (a*a-1)/(a*a+1)
        b = (a+1/a)/2
        assert b*b*(1-v*v) == 1
        states.append((v, b, (b*(1-v), b*(1+v))))
    count = 0
    for (u, bu, x), (v, bv, y) in permutations(states, 2):
        end = 1 if v > u else -1
        exit_parameter = (end-u)/(v-u)
        m = floor(x, y)
        assert m == floor(y, x) == bv/bu*(exit_parameter-1)/exit_parameter
        assert 0 < m*m < 1
        assert (m+1/m)/2 == bu*bv*(1-u*v)
        count += 1
    print(count, "ordered velocity pairs. Chord, pulse, hyperbolic and loop checks.")


def stationary():
    lapse = [F(1), F(3, 2), F(5, 4)]
    beta = [2*x for x in lapse]
    gap = [F(7)]*3
    freq = [F(6)/x for x in lapse]
    assert [b*w for b, w in zip(beta, freq)] == [12]*3
    q = [b*g for b, g in zip(beta, gap)]
    scale = [F(2), F(1), F(3)]
    for i, j in permutations(range(3), 2):
        assert freq[j]/freq[i] == q[i]/q[j] == lapse[i]/lapse[j]
        assert beta[i]*scale[i]*(gap[i]/scale[i]) == q[i]
        assert beta[i]*scale[i]*(freq[i]/scale[i]) == 12
        assert freq[i]/gap[i] == (freq[i]/scale[i])/(gap[i]/scale[i])
        assert lapse[i]*scale[i]/(lapse[j]*scale[j]) != lapse[i]/lapse[j]
    print("Three stations. All local ratios agree after a change of lapse and standards.")


def two_speeds():
    # W_c = c |p|. Adding c=2 leaves the c=1 cone of transfers unchanged.
    # The R155 fast tag -> slow pair has positive surplus at every scale.
    for k in range(1, 65):
        assert 2*(3*k)-2*k-k-k == 2*k > 0
    # R154 wave beams p=35, q=-15 and threshold sqrt(30^2+4P^2).
    p, q = 35, -15
    assert (abs(p)+abs(q))**2 == 30**2+4*(p+q)**2
    h = F(-1, 5)
    p, q = p*(1+h), q*(1-h)
    assert (p, q) == (28, -18)
    assert (abs(p)+abs(q))**2 == 46**2 > 30**2+4*(p+q)**2 == 1300
    print("Two speeds. R155 surplus 2|p|. R154 changed energy 46 above sqrt(1300).")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    tables()
    interval_budget()
    chords()
    stationary()
    two_speeds()
    print("PASS. Constructed examples and exact arithmetic only.")
