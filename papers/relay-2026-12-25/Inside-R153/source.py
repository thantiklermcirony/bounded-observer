"""R153, source limits, averaged gains and separated probe scores. Python 3.11+."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F


def det(table):
    # Small matrices only. No rank tolerance or pivot thresholds.
    if len(table) == 1:
        return table[0][0]
    return sum((-1)**j * x * det([r[:j]+r[j+1:] for r in table[1:]])
               for j, x in enumerate(table[0]))


def source():
    # Uniform incoming X on [1,2], desired X=3. L=-1, R=1.
    x0 = F(3)
    d = 4
    width = F(1, d)
    h = width/2
    a = x0-h
    for k in range(d):
        left = 1+k*width
        p = (a-left)/2
        assert p > 0 and left+2*p == a and left+width+2*p == a+width
    print("X range [1,2], X target 3, d =", d)
    print("X mean square floor =", width**2/12)
    print("Success at X tolerance 1/16 =", 2*F(1, 16)/width)
    # For E=sqrt(1+t^2), x=E+t, y=1/x, t=(x-y)/2.
    # Enforce mean t=4/3 by selecting the centre c of an interval of width w.
    with localcontext() as ctx:
        ctx.prec = 75
        h = D(1)/8
        x0 = D(3)
        lo, hi = x0-h, x0+h
        goal = x0-1/x0
        for _ in range(225):
            c = (lo+hi)/2
            y = ((c+h)/(c-h)).ln()/(2*h)
            if c-y > goal:
                hi = c
            else:
                lo = c
        assert abs(c-y-goal) < D("1e-63") and c > x0
        gap = (c+y-(x0+1/x0))/2
        assert abs(gap-(c-x0)) < D("1e-63")
        print("Centre matching mean momentum (decimal):", format(c, ".14f"))
        print("Minimum mean energy excess (decimal):", format(gap, ".14f"))


def packets():
    rows = [F(4+i, 4) for i in range(4)]
    cols = [F(10+i, 4) for i in range(4)]
    offsets = [F(k, 32) for k in (-3, -1, 1, 3)]
    def matrix(f):
        return [[f(a, b) for b in cols] for a in rows]
    def score(a, b, z):
        p = (b-a)/2
        q = (1/(a+z)-1/(b+z))/2
        ti, tj = ((x+z-1/(x+z))/2 for x in (a, b))
        ei, ej = ((x+z+1/(x+z))/2 for x in (a, b))
        assert ti+p == tj-q and ei+p == ej+q
        return q/p
    sharp = matrix(lambda a, b: score(a, b, F(0)))
    avg = matrix(lambda a, b: sum(score(a, b, z) for z in offsets)/4)
    inv = matrix(lambda a, b: sum(1/score(a, b, z) for z in offsets)/4)
    assert det(sharp) == det(inv) == 0 and det(avg) > 0
    assert inv == matrix(lambda a, b: a*b+F(5, 1024))
    assert det([r[:2] for r in inv[:2]]) != 0
    assert sharp == matrix(lambda a, b: 1/(a*b))
    print("Exact four-point packet ranks, sharp / mean gain / mean inverse: 1 4 2")
    print("Four-point packet mean-gain determinant (rounded):", format(float(det(avg)), ".8g"))
    with localcontext() as ctx:
        ctx.prec = 85
        h = D(1)/8
        def continuous(a, b):
            a, b = (D(x.numerator)/x.denominator for x in (a, b))
            return (((a+h)/(a-h)).ln()-((b+h)/(b-h)).ln())/(2*h*(b-a))
        t = matrix(continuous)
        assert det(t) > 0
        print("Uniform-packet mean-gain determinant (decimal):", format(det(t), ".8g"))


def probes():
    h = F(1, 8)
    def intercept(response):
        return 2*h/response(h)-2*h/response(2*h)
    for a in (F(1), F(5, 4), F(3, 2)):
        for b in (F(2), F(9, 4), F(5, 2)):
            def local(x):
                return intercept(lambda p: p/(x*(x+2*p)))
            def back(x):
                return intercept(lambda q: q*x*x/(1+2*x*q))
            assert local(a) == a*a and back(b) == 1/(b*b)
            p, q = (b-a)/2, (1/a-1/b)/2
            assert local(a)*local(b)*(q/p)**2 == 1
            assert back(a)*back(b)*(p/q)**2 == 1
            # Average two independently generated yes/no flags at fixed payout.
            for u, v, cap, expected in ((1/a, 1/b, 1, q/p), (a, b, 3, p/q)):
                assert 0 < u <= cap and 0 < v <= cap
                assert (u/cap)*(v/cap)*cap**2 == expected
    print("Separated two-strength scores: nine pairs pass in both directions")
    def other(x):
        return intercept(lambda p: p*(6-2*x-2*p))
    pred2 = 1/(other(F(1))*other(F(2)))
    actual2 = F(6-1-2)**2
    assert pred2 > 0 and pred2 != actual2
    print("Parabola, squared forward prediction / observation:", pred2, actual2)


if __name__ == "__main__":
    source()
    packets()
    probes()
