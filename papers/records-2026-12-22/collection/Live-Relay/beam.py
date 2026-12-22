"""Exact local Taylor checks in synchronous gauge, independent of null coordinates.

Run python -B beam.py. All coefficients use fractions. Jets are ordinary
Taylor coefficients, with no factorials left to insert when evaluating.
"""
from fractions import Fraction as Q
from math import factorial

N = 6


class Jet(dict):
    """Truncated bivariate polynomials in (proper time, initial distance)."""

    def __init__(self, x=0):
        super().__init__(x if isinstance(x, dict) else {(0, 0): Q(x)})

    def __add__(self, other):
        z = Jet(self)
        for ij, c in Jet(other).items():
            z[ij] = z.get(ij, 0) + c
        return z

    __radd__ = __add__

    def __neg__(self):
        return self * (-1)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        z = Jet({})
        other = Jet(other)
        for (i, j), c in self.items():
            for (k, l), d in other.items():
                if c and d and i+j+k+l <= N:
                    ij = i+k, j+l
                    z[ij] = z.get(ij, 0) + c*d
        return z

    __rmul__ = __mul__

    def dr(self):
        return Jet({(i, j-1): j*c for (i, j), c in self.items() if j})

    def integrate(self):
        return Jet({(i+1, j): c/(i+1) for (i, j), c in self.items() if i+j < N})

    def exp(self):
        assert not self.get((0, 0))
        z = Jet(1)
        for i in range(N, 0, -1):
            z = 1 + self*z*Q(1, i)
        return z

    def substitute(self, t, r):
        z = Jet()
        for (i, j), c in self.items():
            term = Jet(c)
            for _ in range(i):
                term *= t
            for _ in range(j):
                term *= r
            z += term
        return z

    def check(self, order):
        assert all(i+j > order or c == 0 for (i, j), c in self.items()), self


time = Jet({(1, 0): Q(1)})
radial = Jet({(0, 1): Q(1)})


def evolve(p, b0, w, H, c0, slope):
    # U=J=1. Near zero choose total pulse density eps*(1+slope*Z).
    assert 6*H*H == 6*p*p+3+w*w+b0*b0
    eps = (w*w-c0*c0)/2
    c = Jet(c0)
    for _ in range(N):
        # Fixed point of c^2 = c0^2 - 2*eps*slope*Z
        c = c0 - (2*eps*slope*radial + (c-c0)*(c-c0))*Q(1, 2*c0)
    pulse = eps*Q(1, 2)*(1+slope*radial)
    initial = (Jet(), p*radial, Jet(H), Jet(H), radial, Jet(), Jet(), c, pulse, pulse)
    state = initial
    for stage in range(N+1):
        f, h, A, B, z, v, T, c, plus, minus = state
        inv = (-f).exp()

        def e(field):
            return inv*field.dr()

        K = e(h)
        L2 = (2*p*z-2*h).exp()
        b2 = b0*b0*L2*L2
        theta = A+2*B
        ez, eT = e(z), e(T)
        rhs = (
            A, B,
            2*(e(K)+K*K)+ez*ez+eT*eT-b2*Q(1, 2)+plus+minus-theta*A,
            e(K)+2*K*K+L2+b2*Q(1, 2)-theta*B,
            v, e(ez)+2*K*ez-2*p*(L2+b2)-theta*v,
            c, e(eT)+2*K*eT-theta*c,
            -e(plus)-2*(A+B+K)*plus,
            e(minus)-2*(A+B-K)*minus,
        )
        if stage < N:
            state = tuple(u+j.integrate() for u, j in zip(initial, rhs))
    density = (c*c+eT*eT+v*v+ez*ez+2*L2+b2)*Q(1, 2)+plus+minus
    (2*A*B+B*B-2*e(K)-3*K*K-density).check(N-2)
    (2*K*(A-B)-2*e(B)-c*eT-v*ez+plus-minus).check(N-2)
    return f, h


def flight(data, sign):
    f, h = data
    # Interpret the single formal variable as time, then as distance.
    pos = arrival = Jet()
    for _ in range(N):
        pos = sign*(-f).exp().substitute(time, pos).integrate()
        arrival = f.exp().substitute(arrival, sign*time).integrate()
    return (h.substitute(time, pos), arrival, h.substitute(arrival, sign*time))


def check(p, b0, w, H, slope):
    base = evolve(p, b0, w, H, w, slope)
    c0 = 3*w/5
    load = evolve(p, b0, w, H, c0, slope)
    eps = (w*w-c0*c0)/2
    for sign in (-1, 1):
        ref = flight(base, sign)
        ray = flight(load, sign)
        assert ray[0][1, 0] == H+sign*p
        diffs = [a-b for a, b in zip(ray, ref)]
        expected = (-eps*(H+sign*p), eps,
                    eps*(2+b0*b0-(p+sign*H)*slope))
        result = []
        for diff, n, target in zip(diffs, (3, 3, 4), expected):
            diff.check(n-1)
            val = factorial(n)*diff.get((n, 0), 0)
            assert val == target, (val, target)
            result.append(str(val))
        print(" ".join(str(x) for x in (p, b0, w, H, slope, sign, *result)))


if __name__ == "__main__":
    print("p b0 w H eps'/eps sign 6*delta_logr[t^3] 6*delta_t[L^3] 24*delta_logr[L^4]")
    for params in ((Q(1), Q(3, 2), Q(3, 2), Q(3, 2)),
                   (Q(1, 2), Q(12, 5), Q(9, 5), Q(3, 2))):
        for slope in (0, -2*params[0], Q(2, 3)):
            check(*params, slope)
    print("Checked exact constraints through degree four and both flight comparisons.")
