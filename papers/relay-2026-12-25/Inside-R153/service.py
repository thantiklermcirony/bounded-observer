"""Exact finite-shot checks for the recoil reciprocity theorem. Python 3 stdlib."""
from fractions import Fraction as Q
from itertools import product


def check(condition):
    if not condition:
        raise AssertionError("finite-shot check failed")


def trial(f, a, b, alpha, beta, d, label=None):
    """d is the state reached by reducing the opposite pulse. All inputs rational."""
    c = a + alpha * (b - a)
    h = b - a
    k = f(b) - f(a)
    y = (f(c) - f(a)) / k
    z = (b - d) / h
    check(a < d < c < b)
    check(f(b) - f(d) == beta * k)
    check(alpha < y < 1 and beta < z < 1)

    # Choose L = -1, R = 1. The graph coordinates are x = X, f = -Y.
    def body(x):
        return (x + f(x)) / 2, (x - f(x)) / 2

    def transfer(u, v, p, q):
        pi, ei = body(u)
        pj, ej = body(v)
        check(pi + p == pj - q and ei + p == ej + q)

    transfer(a, b, h / 2, k / 2)
    transfer(a, c, alpha * h / 2, y * k / 2)
    transfer(d, b, z * h / 2, beta * k / 2)

    def gain(u, v):
        return (f(v) - f(u)) / (v - u)

    cross = gain(a, c) * gain(d, b) / (gain(a, b) * gain(d, c))
    check(cross == y * beta * (z + alpha - 1) / (alpha * z * (y + beta - 1)))
    check((cross == 1) == (y * beta * (1-alpha) * (1-z) ==
                           z * alpha * (1-beta) * (1-y)))
    if alpha == beta:
        check(cross - 1 == (1-alpha) * (z-y) / (z * (y+alpha-1)))
        check((cross == 1) == (y == z))
    if label:
        print(f"{label} theta={alpha} h={h} y={y} z={z} y-z={y-z} C={cross}")
    return y, z, cross


def run():
    half, three = Q(1, 2), Q(3, 4)
    count = 0
    for a, h, alpha, beta, scale in product(
        (Q(0), Q(1, 5), Q(3)), (Q(1, 30), Q(4, 3), Q(7)),
        (half, three, Q(9, 10)), (half, three, Q(7, 8)),
        (Q(1, 10), Q(1), Q(9, 4))
    ):
        def f(x):
            return x / (1 + scale*x)

        b = a + h
        fd = f(b) - beta * (f(b) - f(a))
        d = fd / (1 - scale * fd)
        y, z, cross = trial(f, a, b, alpha, beta, d)
        check(cross == 1)
        count += 1
    print(f"Fractional linear graph. Matched and unequal attenuations passed {count} cases.")

    for t, h, z0 in ((three, Q(10, 21), Q(4, 5)), (half, Q(10, 17), Q(3, 5))):
        y, z, cross = trial(lambda x: x-x*x/2, Q(0), h, t, t, h*(1-z0), "Quadratic")
        check(y > z and cross < 1)

        # sqrt(1+x)-1, inverted as x=u*(u+2). Work only at exactly rational nodes.
        v = 2*(z0-t)/(t-z0*z0)
        nodes = {u*(u+2): u for u in (Q(0), v, z0*v, (1-t)*v)}
        check(min(nodes.values()) == 0 and len(nodes) == 4)
        yy, zz, cc = trial(nodes.__getitem__, Q(0), v*(v+2), t, t,
                           (1-t)*v*((1-t)*v+2), "Square root graph")
        check(yy == z and zz == y and cc > 1)

    def counterfeit(x):
        return x/(1+x) + x*(x-1)*(x-three)*(x-Q(1, 7))/100

    trial(counterfeit, Q(0), Q(1), three, three, Q(1, 7), "Perturbed graph")
    # At half strength equality would require F(1-F(1/2)) = 1/2.
    def normalized(x):
        return counterfeit(x) / counterfeit(Q(1))

    defect = normalized(1-normalized(half))-half
    check(defect != 0)
    print(f"Same perturbed graph at half strength. F(1-F(1/2))-1/2 = {defect}")


if __name__ == "__main__":
    run()
