"""Passive contacts on finite grids. All numeric assertions use exact rational arithmetic."""
from fractions import Fraction as F
from math import prod


def polynomial(roots):
    p = [F(1)]
    for a in roots:
        p = [v - a*u for u, v in zip(p + [0], [0] + p)]
    return p


def value(p, x):
    y = F(0)
    for coeff in reversed(p):
        y = y*x + coeff
    return y


def solve(rows):
    for j in range(len(rows)):
        pivot = rows[j][j]
        assert pivot > 0  # Hankel matrix of a positive measure
        rows[j] = [a/pivot for a in rows[j]]
        for i, row in enumerate(rows):
            if i != j:
                rows[i] = [a-row[j]*b for a, b in zip(row, rows[j])]
    return [row[-1] for row in rows]


def derivative_at_node(x, i):
    return prod(x[i]-a for j, a in enumerate(x) if j != i)


def weighted_polynomial(x, coeff):
    # A(z) sum_i coeff_i/(z-x_i)
    n = len(x)
    p = [F(0)] * n
    for i, a in enumerate(coeff):
        q = polynomial(x[:i]+x[i+1:])
        p = [s+a*t for s, t in zip(p, q)]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def probability(x, b):
    return b*b / (x+b*b)


def signed(x, b, poles):
    q = polynomial(poles)
    w = [value(q, a)/derivative_at_node(x, i) for i, a in enumerate(x)]
    assert min(w) > 0 and sum(w) == 1
    p = weighted_polynomial(x, [u*v for u, v in zip(w, b)])
    assert len(p) == len(q)
    base = p[0]/q[0]
    c = [value(p, a)/derivative_at_node(poles, i)/a for i, a in enumerate(poles)]
    assert base >= b[0] and all(v > 0 for v in c)
    assert p[-1] == base+sum(c) == sum(u*v for u, v in zip(w, b))
    assert sum(c) <= (b[-1]-b[0]) * (1-w[0])
    for a, v in zip(x, b):
        assert value(p, a) == v*value(q, a)
        assert base + sum(u*a/(a-y) for u, y in zip(c, poles)) == v
        slope = sum(u*y/(a-y)**2 for u, y in zip(c, poles))
        assert slope * x[-1]*sum(c) >= (v-p[-1])**2
    return base, c, p, q


def rates_only(x, b):
    n = len(x)
    r = (n-1)//2
    w = [u/abs(derivative_at_node(x, i)) for i, u in enumerate(b)]
    moments = [sum(u*a**j for a, u in zip(x, w)) for j in range(2*r)]
    q = solve([moments[j:j+r] + [-moments[j+r]] for j in range(r)]) + [F(1)]
    qx = [value(q, a) for a in x]
    assert all(qx)
    for j in range(r):
        assert sum(u*a**j*v for u, a, v in zip(w, x, qx)) == 0
    sign = (-1)**(n-1)
    p = weighted_polynomial(x, [sign*u*v for u, v in zip(w, qx)])
    assert len(p) == n-r and p[0]/q[0] > 0 and sign*p[-1] > 0
    px = [value(p, a) for a in x]
    for i, a in enumerate(x):
        assert px[i]/qx[i] == (-1)**i*b[i]
        assert probability(a, px[i]/qx[i]) == probability(a, b[i])
    for i in range(n-1):
        # These sign brackets exhaust both degrees. Each denominator root
        # is simple, with negative beta on its left and positive on its right.
        assert (qx[i]*qx[i+1] < 0) == (i % 2 == 1)
        assert (px[i]*px[i+1] < 0) == (i % 2 == 0)
    return p, q


def check(x, b):
    assert len(x) == len(b) and min(x+b) > 0
    for i in range(1, len(x)):
        assert x[i-1] < x[i] and b[i-1] < b[i] and b[i-1]/x[i-1] > b[i]/x[i]
    signed(x, b, [(a+y)/2 for a, y in zip(x, x[1:])])
    p, q = rates_only(x, b)
    if len(x) % 2 == 0:
        p, q = rates_only(x+[4*x[-1]], b+[2*b[-1]])
        assert value(q, x[-1])*value(q, 4*x[-1]) < 0
    assert len(p) == len(q) == 1+len(x)//2
    for a, v in zip(x, b):
        assert abs(value(p, a)/value(q, a)) == v


def main():
    k = [(F(2)**i-F(2)**(-i))/F(3, 2) for i in range(1, 13)]
    x = [a*a for a in k]
    b = [a*F(2, 3*i) for i, a in enumerate(k, 1)]
    assert x[:2] == [1, F(25, 4)] and b[:2] == [F(2, 3), F(5, 6)]
    assert all(probability(a, v) == F(4, 4+9*i*i)
               for i, (a, v) in enumerate(zip(x, b), 1))
    base, c, p, q = signed(x[:2], b[:2], [F(5, 2)])
    assert (base, c) == (F(5, 7), [F(1, 14)])
    assert value(p, F(25, 11)) == value(q, F(5, 2)) == 0
    p, q = rates_only(x[:2], b[:2])
    assert p == [F(20, 21), -F(2, 7)] and q == [1]
    print("PASS endpoint rates 4/13 and 1/10")
    print("Signed contact B=5/7 c=1/14 t=5/2 zero=25/11")
    print("Rates only B=20/21 d=2/7 zero=10/3 no poles")
    for n in range(1, len(x)+1):
        check(x[:n], b[:n])
    print("PASS rapidity grids n=1..12 including exact phase and sign-flipped rate matches")
    print("n=12 signed poles=11 unsigned poles=5 unsigned zeros=6")
    # Independent non-geometric grids with both close and widely separated nodes.
    for j in range(1, 13):
        nodes = [F(i**2+j, j+1) for i in range(1, 11)]
        levels = [F(1, j)+a/(j+a) for a in nodes]
        for n in range(2, 11):
            check(nodes[:n], levels[:n])
    print("PASS 108 further grids with exact pole and zero brackets")
    print("PASS all 120 grids with d=0 and the minimum total floor(n/2) poles")
    # Poles approach their right sample. A zero lies in the same narrow strip.
    for exponent in (3, 6, 9):
        delta = F(1, 10**exponent)
        poles = [a-delta for a in x[1:6]]
        base, c, p, q = signed(x[:6], b[:6], poles)
        assert sum(c) <= (b[5]-b[0])*delta*sum(1/(a-x[0]) for a in x[1:6])
        assert all(value(p, a-10*delta)/value(q, a-10*delta) > 0 for a in x[1:6])
        slope = sum(u*y/(x[5]-y)**2 for u, y in zip(c, poles))
        assert slope > 1/delta
        print(f"PASS n=6 delta=1e-{exponent} each zero and pole within 10 delta, "
              f"last absolute slope > 1e{exponent}")


if __name__ == "__main__":
    main()
