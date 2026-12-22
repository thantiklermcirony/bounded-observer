"""Two colour choices, their loop energies and a continuum R sensitivity test.

Run with python -B collider.py. All masses and energies in the test are in GeV.
The error boxes and theory factors are assumptions, not likelihoods.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, sqrt

# CLEO, arXiv:0706.2813, Table VII, reversed to increasing energy.
# E, R, statistical, common systematic and uncorrelated systematic errors.
DATA = [tuple(map(F, row.split())) for row in """
6.964  3.597 0.033 0.057 0.020
7.380  3.550 0.019 0.058 0.020
8.380  3.576 0.024 0.058 0.025
9.432  3.510 0.005 0.066 0.037
9.996  3.497 0.004 0.064 0.043
10.330 3.491 0.006 0.058 0.055
10.538 3.591 0.003 0.067 0.049
""".strip().splitlines()]


def representations():
    # n=3 uses even exterior powers. n=2 uses both parities with opposite twists.
    for n in (3, 2):
        reps, colour_charges = Counter(), Counter()
        cubic = linear = cost_c = cost_w = mixed_c = mixed_w = 0
        for i, j in product(range(n + 1), range(3)):
            even = (i+j) % 2 == 0
            if n == 3 and not even:
                continue
            q = -2*i+3*j if n == 3 else i-j+(-2 if even else 2)
            r = 0 if n == 3 else j % 2
            dc, dw = comb(n, i), comb(2, j)
            reps[dc, dw, q, r] += 1
            linear += dc*dw*q
            cubic += dc*dw*q**3
            if dc > 1:
                cost_c += dw
                mixed_c += dw*q
                for twice_t3 in range(1-dw, dw, 2):
                    Q = F(twice_t3, 2) + (F(q, 6) if n == 3 else -F(q, 2))
                    colour_charges[Q] += 1
            if dw > 1:
                cost_w += dc
                mixed_w += dc*q
        assert (linear, cubic, mixed_c, mixed_w) == (0, 0, 0, 0)
        assert cost_c == cost_w == 4
        lo, hi = (F(1,3), F(2,3)) if n == 3 else (F(1,2), F(3,2))
        assert colour_charges == Counter([lo, -lo, hi, -hi])
        if n == 2:
            assert all(reps[key] == 1 for key in [(2,1,1,0),(1,2,1,1),(2,2,-2,1)])
            assert reps[1,1,-2,0] == 2
        print("blocks", n, 2, "one copy, (colour dim, weak dim, q, r), count")
        for key in sorted(reps):
            print(" ", key, reps[key])
        print("three copies, doubled indices", 3*cost_c, 3*cost_w,
              "Dirac weights per copy", n*lo**2, n*hi**2)


def energies():
    for n, m, s1, s2 in product(range(2, 10), range(2, 10), (1,-1), (1,-1)):
        g = gcd(n,m)
        a,b,d = s1*(m//g), s2*(n//g), n*m//g
        assert F((a+b)**2-a*a-b*b, d*d) == F(2*s1*s2, n*m)
    for n, x, gamma, a,b,c,d in [(3,F(47,72),F(1,36),2,-3,1,6),
                                  (2,F(3,8),F(1,4),1,1,-2,-2)]:
        A,B,C,D = x+gamma*a*a, x+gamma*b*b, 2*x+gamma*c*c, gamma*d*d
        assert a+b+c == 0 and (A+B+C,D) == (3,1)
        print("energies", n, 2, A,B,C,D, "contrast", (C-A-B)/D)


def f(t):
    return sqrt(1-t)*(1+t/2) if t < 1 else 0.0


def inverse(y):
    assert 0 <= y <= 1
    left, right = 0., 1.
    for _ in range(60):
        mid = (left+right)/2
        if f(mid) > y:
            left = mid
        else:
            right = mid
    return (left+right)/2


def squared_radius(row):
    return 9*sum(u*u for u in row[2:])


def interval(row):
    r, error = float(row[1]), sqrt(squared_radius(row))
    return r-error, r+error


def exact_two_point_check():
    # Strict rational inequalities, with no numerical inversion or roundoff.
    low, high = DATA[0], DATA[5]
    assert (low[0],high[0]) == (F("6.964"),F("10.330"))
    u, x = F("2.8254"), F("0.7987")
    upper, lower = F("3.7315"), F("3.8190")
    assert low[1] - F("1.20")*u > 0 and u > F(3,2)
    assert (low[1] - F("1.20")*u)**2 > squared_radius(low)
    assert upper > high[1] and (upper-high[1])**2 > squared_radius(high)
    def channel_squared(t):
        assert 0 < t < 1
        return F(9,2)**2 * (1-t) * (1+t/2)**2
    assert channel_squared(x) < u*u
    assert F("0.90")**2 * channel_squared(x*(low[0]/high[0])**2) > lower**2
    assert lower > upper
    print("Rational check at 10.330: prediction > 3.8190, upper < 3.7315")


def scan():
    # Test every ordered low/high pair before reporting the strongest conflict.
    print("E_low E_high low_floor_Born high_floor_Born corrected_floor high_upper gap max_factor")
    failed = []
    for a,b in combinations(DATA, 2):
        L = interval(a)[0]/1.20
        assert 1.5 < L < 4.5
        x = inverse(L/4.5)
        assert abs(4.5*f(x)-L) < 1.e-12
        H = 4.5*f(float(a[0]/b[0])**2*x)
        U = interval(b)[1]
        if .90*H > U:
            failed.append((a[0],b[0]))
        print(f"{float(a[0]):.3f} {float(b[0]):.3f}",
              *(f"{z:.7f}" for z in (L,H,.90*H,U,.90*H-U,U/H)))
    assert failed == [(DATA[i][0], DATA[j][0]) for i,j in ((0,4),(0,5),(1,5))]
    print("Incompatible pairs", len(failed), "of 21")
    # A single channel saturates the strongest inequality. Check the other rows
    # permit an independent correction at that same mass and limiting floor.
    x = inverse(interval(DATA[0])[0]/(1.20*4.5))
    bare = [4.5*f(x*float(DATA[0][0]/row[0])**2) for row in DATA]
    floor = interval(DATA[5])[1]/bare[5]
    for value,row in zip(bare, DATA, strict=True):
        low, high = interval(row)
        assert value*floor <= high + 1.e-12 and value*1.20 >= low - 1.e-12
    print("Limiting factor and one-open-channel mass", f"{floor:.10f}",
          f"{float(DATA[0][0])*sqrt(x)/2:.10f}")


def controls():
    # Six arbitrary Dirac masses. For the wider error range only one is light.
    def rival(E, masses):
        return sum(w*f((2*m/E)**2) for w,m in zip((.5,)*3+(4.5,)*3, masses, strict=True))
    print("E lower upper ordinary extended_rival wider_rival_factor wider_rival_prediction")
    for row in DATA:
        E = float(row[0])
        low, high = interval(row)
        ordinary = 1.06*10/3
        extended = rival(E, (0.,)*3+(6.,)*3)+4*.5
        minimal = rival(E, (6.,)*3+(3.11,6.,6.))
        factor = min(1.20, max(.879, float(row[1])/minimal))
        assert all(low <= v <= high for v in (ordinary, extended, factor*minimal))
        print(f"{E:.3f}", *(f"{z:.7f}" for z in
                           (low,high,ordinary,extended,factor,factor*minimal)))
    assert 12+4*2 < 22
    print("All three controls overlap all seven intervals.")


if __name__ == "__main__":
    representations()
    energies()
    exact_two_point_check()
    scan()
    controls()
