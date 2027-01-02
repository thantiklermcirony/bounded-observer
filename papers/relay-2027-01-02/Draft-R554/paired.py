"""R554. All inputs, bounds, two-port tables and output comparisons are exact."""
from fractions import Fraction as Q
from itertools import product

# Cell order = A only, B only, both, neither. Each P,Q row sums to one.
SHARP = [(9, 1), (1, 9), (0, 0), (6, 6)]
COUNTER = [(8, 0), (0, 8), (1, 1), (7, 7)]


def port(table, x, y):
    """Return rejected scores in 1/32 units, before dividing by input weight."""
    a, b = (3*x - y)**2, (x - 3*y)**2
    if table == SHARP:
        return a, b, 0, 6*(x-y)**2
    assert table == COUNTER
    v = min(a, b)
    t = 16*(x*x+y*y) - 26*x*y
    return a-v, b-v, v, t-max(a, b)


def check():
    if not __debug__:
        raise RuntimeError("Assertions required")
    for table in [SHARP, COUNTER]:
        assert tuple(map(sum, zip(*table))) == (16,16)
        assert tuple(table[0][i]+table[2][i] for i in range(2)) == (9,1)
        assert tuple(table[1][i]+table[2][i] for i in range(2)) == (1,9)
        for x, y in product(range(201), repeat=2):
            u,v,w,z = port(table, x, y)
            L, A, B, X = u+v+w+z, u+w, v+w, u+v
            assert (X+A-B,X+B-A,A+B-X,2*L-X-A-B) == (2*u,2*v,2*w,2*z)
            assert u+w == (3*x-y)**2 and v+w == (x-3*y)**2
            for r,(p,q) in zip((u,v,w,z),table):
                total = 2*(p*x*x + q*y*y)
                assert 0 <= r <= total
                if x*y == 0:
                    assert 2*r == total
            if table == COUNTER:
                assert v+z == 7*x*x+15*y*y-20*x*y
                assert u+z == 15*x*x+7*y*y-20*x*y
        rates = []
        for x,y in ((1,1),(1,3),(3,1)):
            rates.append(Q(sum(port(table,x,y)),32*(x*x+y*y)))
        u,v,w,z = port(table,1,1)
        deviations = []
        for h,(x,y) in enumerate(((1,3),(3,1))):
            p,q = table[h] if h==0 else table[h][::-1]
            deviations.append(Q(2*p-6*q-3*(u,v)[h]+port(table,x,y)[h],16))
        assert 12*rates[0] - Q(3,2) == Q(port(table,1,3)[0] +
            port(table,3,1)[1] + 3*(w+z) + 4*sum(table[2]),16)-sum(deviations)
        print("Joint quadratic" if table == SHARP else "Marginals only")
        print("40401 input score checks. Rejection at 1:1, 1:3, 3:1", *rates)
        print("Exclusive contrast deficits", *deviations)
        if table == SHARP:
            assert rates[0] == Q(1,8) and deviations == [0,0]
        else:
            assert rates[0] == Q(3,32) < Q(1,8) and min(deviations)>0
    print("All checks passed. Synthetic score tables only.")


if __name__ == "__main__":
    check()
