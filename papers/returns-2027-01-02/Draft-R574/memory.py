"""R574. Finite classical copies and lower bounds for a binary qutrit record.

All assertions use exact integer or Fraction arithmetic. No external dependencies.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


def transfer(z, x):
    u, v, w = x
    return (v/2, u/2 + v/4 - w/2, z*(v-w)/2)


def launch(z):
    return F(1, 2), F(1, 4), -z/2


def trace(x):
    return x[0] + x[1]


def determinant(x):
    return x[0]*x[1] - x[2]**2/2


def normalized(x):
    return tuple(t/trace(x) for t in x)


def det(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1)**j * v * det([row[:j] + row[j+1:] for row in matrix[1:]])
               for j, v in enumerate(matrix[0]))


def survival(z, horizon):
    x = launch(z)
    s = [F(1)]
    for _ in range(horizon):
        s.append(trace(x))
        x = transfer(z, x)
    assert all(0 < b <= a for a,b in zip(s, s[1:]))
    return s


def check_algebra(z):
    s = survival(z, 12)
    assert det([s[i+1:i+4] for i in range(3)]) == -z*(1+z)**3/512
    assert det([s[i:i+4] for i in range(4)]) == z**2*(1+z)**3/2048
    coeffs = (z/8, (2-z)/8, (1-2*z)/4)
    for n in range(1, len(s)-3):
        assert s[n+3] == sum(a*s[n+j] for j,a in enumerate(coeffs))
    # S0 differs from the backward recurrence when z>0.
    assert s[3] == 3*coeffs[0] + s[1]*coeffs[1] + s[2]*coeffs[2]
    for t in (F(-7), F(-1), F(0), F(1,3), F(2)):
        x = normalized((F(1), 2*t*t, 2*t))
        assert determinant(x) == 0
        a = transfer(z, x)
        b = transfer(z, a)
        c = transfer(z, b)
        r, q, p = (y[1]-y[2] for y in (x,a,b))
        assert determinant(c) == determinant(x)/64 + (1-z*z)*(r*r/16+q*q/4+p*p)/8
        assert trace(c) == z*r/8 + (2+z)*q/8 + 3*p/4
        assert determinant(normalized(c)) >= 2*(1-z*z)/(5*z*z+4*z+13)


def orbit(z, n, triple):
    """State 0 is the port, state j+1 is normalized T^j launch.
    Construct sparse no-click rows. The complement of each row resets to 0.
    """
    x = launch(z)
    states = []
    for _ in range(n):
        states.append(normalized(x))
        x = transfer(z, x)
    target = transfer(z, states[-1])
    basis = [states[i] for i in triple]
    den = det(basis)
    assert den != 0
    last = {i+1:det(basis[:k]+[target]+basis[k+1:])/den for k,i in enumerate(triple)}
    rows = [{1:trace(launch(z))}]
    rows.extend({i+2:trace(transfer(z,x))} for i,x in enumerate(states[:-1]))
    rows.append(last)
    for j,row in enumerate(rows):
        assert all(p >= 0 for p in row.values()) and sum(row.values()) <= 1
        expected = launch(z) if not j else transfer(z, states[j-1])
        # Exact intertwining on every generator implies all words by induction.
        assert all(sum(p*states[i-1][k] for i,p in row.items()) == expected[k]
                   for k in range(3))
    return rows


def word(rows, initial, bits):
    law = {initial:F(1)}
    for bit in bits:
        new = {}
        for i,p in law.items():
            row = rows[i] if not bit else {initial:1-sum(rows[i].values())}
            for j,q in row.items():
                new[j] = new.get(j,F(0)) + p*q
        law = new
    return sum(law.values())


def compare_words(z, rows, initial, n):
    s = survival(z, n)
    total = F(0)
    for bits in product((0,1), repeat=n):
        gaps = ''.join(map(str,bits)).split('1')
        expected = prod(s[len(g)]-s[len(g)+1] for g in gaps[:-1])*s[len(gaps[-1])]
        assert word(rows, initial, bits) == expected
        total += expected
    assert total == 1


def bounds(z, k, excluded):
    """Rational sector certificate from the kth power. Applies to any HMM."""
    # The cubic has one positive root. Isolate it without floating-point roots.
    def f(t):
        return 8*t**3 + 2*(2*z-1)*t**2 + (z-2)*t - z
    lo, hi = F(1,2), F(3,4)
    assert f(lo) < 0 < f(hi)
    for _ in range(72):
        mid = (lo+hi)/2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    x = sorted((1-2*z)/(8*r)-F(1,2) for r in (lo,hi))
    b = (z/(8*hi**3),z/(8*lo**3))
    assert max(u*u for u in x) < b[0] <= b[1] < 1

    def mul(u,v):
        ps = [a*c for a in u for c in v]
        return min(ps),max(ps)
    prev, curr = (F(1),F(1)),x
    for _ in range(2,k+1):
        s,t = mul(x,curr),mul(b,prev)
        prev, curr = curr, (2*s[0]-t[1], 2*s[1]-t[0])
    imag2 = b[0]**k - max(u*u for u in curr)
    assert imag2 > 0 and curr[1] < 1
    assert F(157,50)**2 * imag2 > excluded**2 * (1-curr[0])**2


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for j in range(101):
        check_algebra(F(j,100))
    print("101 exact recurrence, Hankel and disk checks")
    # At complete dephasing the initial state can coincide with state 1.
    rows = [{1:F(1,2)}, {0:F(1,2), 1:F(1,4)}]
    compare_words(F(0), rows, 1, 8)
    print("z 0 exact minimum 2")
    for z in (F(1,32), F(1,2)):
        rows = orbit(z, 3, (0,1,2))
        compare_words(z, rows, 0, 8)
        print("z",z,"exact minimum",len(rows))
    print("z | lower | upper | sector power | final orbit indices (zero based)")
    for z,n,triple,k,m in (
        (F(9,10),5,(0,2,3),3,3),
        (F(99,100),13,(0,4,8),5,9),
        (F(999,1000),13,(0,4,8),5,12),
        (F(9999,10000),148,(0,4,135),13,67),
        (F(99999,100000),200,(0,126,187),13,176),
        (F(999999,1000000),213,(0,113,200),13,210),
    ):
        check_algebra(z)
        bounds(z,k,m)
        rows = orbit(z,n,triple)
        if n <= 13:
            compare_words(z, rows, 0, 8)
        print(z, max(5,m+1), len(rows), k, triple, sep=" | ")
    s = survival(F(1), 8)
    assert list(s[:6]) == [1,F(3,4),F(11,16),F(19,64),F(27,256),F(99,1024)]
    assert s[2] != s[1]**2
    assert all(s[k+2] == -F(7,4)*s[k+1]+2*s[k] for k in (0,1))
    compare_words(F(1),[{1:F(3,4)},{1:F(1,4),2:F(2,3)},{2:F(1,4)}],0,4)
    assert s[0]*(s[2]*s[4]-s[3]**2)-s[1]*(s[1]*s[4]-s[2]*s[3])+s[2]*(s[1]*s[3]-s[2]**2) != 0
    for k in range(3):
        assert s[k+3] == F(5,12)*s[k+2]-F(5,24)*s[k+1]+F(1,6)*s[k]
    assert F(5,12)**2-2*F(5,24) == F(-35,144)
    compare_words(F(1),[{1:F(3,4)},{2:F(11,12)},{3:F(19,44)},{1:F(27,76)}],0,5)
    print("z 1 at five ticks exactly 4 states, all 32 words")
    age = [{(j+1)%8:s[j+1]/s[j]} for j in range(8)]
    compare_words(F(1),age,0,8)
    print("z 1 only finite horizon tested by age copy, 8 ticks, 8 states")
    six = age[:5]+[{0:F(8,99),1:F(7,66),2:F(1,12)}]
    compare_words(F(1),six,0,8)
    pts = [(s[j+1]/s[j],s[j+2]/s[j]) for j in range(7)]
    (a,b),(c,d),(e,f) = pts[:3]
    assert (c-a)*(f-b) != (d-b)*(e-a)
    for i in (0,1):
        assert 107*pts[6][i] == sum(v*p[i] for v,p in zip((32,42,33),pts))
    print("z 1 at eight ticks exactly 6 states, all 256 words")
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
