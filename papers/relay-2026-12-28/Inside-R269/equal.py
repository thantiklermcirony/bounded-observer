"""Exact Laurent polynomial replay for the equal-stay two-tick obstruction."""

from collections import defaultdict
from itertools import product
from math import comb


# Formal variables c, s, t=sqrt(q), r=sqrt(p), z, w, d.
# Negative powers occur only for z and w, both of unit modulus.
zero = (0,)*7


class Poly(dict):
    def __add__(self, other):
        out = Poly(self)
        for key, coeff in other.items():
            out[key] = out.get(key, 0)+coeff
            if out[key] == 0:
                del out[key]
        return out

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, int):
            return Poly({k: other*v for k, v in self.items()}) if other else Poly()
        result = defaultdict(int)
        for k, v in self.items():
            for h, u in other.items():
                result[tuple(a+b for a, b in zip(k, h))] += v*u
        return Poly({k: v for k, v in result.items() if v})

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Poly({zero: 1})
        for _ in range(n):
            out = out*self
        return out

    def star(self):
        return Poly({(a, b, t, r, -z, -w, d): v
                     for (a, b, t, r, z, w, d), v in self.items()})

    def normal(self, site_test=False):
        # Eliminate c^2 and t^2 via 1-s^2 and 1-r^2, respectively.
        out = defaultdict(int)
        for (a, b, t, r, z, w, d), value in self.items():
            if site_test:
                # d=0 and z=w^-1=exp(i*pi/4), so z^4=-1.
                if d:
                    continue
                k, z = divmod(z-w, 4)
                w = 0
                if k % 2:
                    value = -value
            for i, j in product(range(a//2+1), range(t//2+1)):
                key = (a % 2, b+2*i, t % 2, r+2*j, z, w, d)
                out[key] += value*(-1)**(i+j)*comb(a//2, i)*comb(t//2, j)
        return Poly({k: v for k, v in out.items() if v})


c, s, t, r, z, w, d = (Poly({tuple(int(i == j) for i in range(7)): 1})
                        for j in range(7))
one = Poly({zero: 1})
p, q = r**2, t**2


def moves(direction, phase, tick):
    # The first coin has been absorbed in the input. The second is explicit.
    if tick == 1:
        choices = [(direction, one)]
    else:
        C = [[c, s], [s, -c]]
        choices = [(row, C[row][direction]) for row in range(2)]
    for row, coeff in choices:
        yield 1-2*row, row, coeff*(-t if row == 0 else t)
        yield 0, 1-row, coeff*r*(phase.star() if row == 0 else phase)


def propagate():
    state = {(-1, 1, i, j, 2*i+j): one for i, j in product(range(2), repeat=2)}
    tags = defaultdict(Poly)
    for tick in (1, 2):
        nxt = defaultdict(Poly)
        arrivals = defaultdict(lambda: [Poly() for _ in range(4)])
        for (x, y, i, j, launch), amp in state.items():
            for (dx, a, l), (dy, b, h) in product(moves(i, z, tick), moves(j, w, tick)):
                g = y+dy-x-dx
                assert g >= 0
                if g in (0, 1):
                    arrivals[g, x+dx+1, a, b][launch] += amp*l*h
                else:
                    nxt[x+dx, y+dy, a, b, launch] += amp*l*h
        state = nxt
        for (g, m, _, _), (rr, rl, lr, ll) in arrivals.items():
            # Twice the real inner product with twice the second launch vector.
            u, v = rr+ll, d*(rr-ll)+2*(c**2*rl-s**2*lr)
            tags[tick, g, m] += u.star()*v+v.star()*u
    return tags


def verify():
    tags = propagate()
    coeff = q*s**3*d-c*(q**2*s**4+q*p*s**2+p**2*(s**2-c**2))
    pred = 2*q*p*s*(z**2+z.star()**2-w**2-w.star()**2)*coeff
    for tick, gap in product((1, 2), (0, 1)):
        total = sum((v for (j, k, _), v in tags.items()
                     if j == tick and k == gap), Poly())
        rhs = pred if (tick, gap) == (2, 1) else Poly()
        assert not (total-rhs).normal()
        print(f"tick {tick}, gap {gap}, exact identity after summing sites")
    # Double the real cosines to avoid introducing denominators.
    Z = z**2+z.star()**2
    W = w**2+w.star()**2
    H = z**2*w**2+z.star()**2*w.star()**2
    AA = 2*q*p**3*(c**2-s**2)*(d-c*s*W)
    BB = q**3*p*s**2*(2*c*s**3*(2*one+W)-2*d*(c**2+s**2*(2*one+W)))
    AB = 2*q**2*p**2*((d*s**4-c*s**5)*Z+c**3*s**3*W+d*s**4*H-c*s**5*Z*W)
    assert not (tags[2, 1, 0]-AA-BB-AB).normal()
    assert not (tags[1, 1, 1]-2*q*p*d).normal()
    witness = 4*q**3*p*c*s**5
    assert not (tags[2, 1, 0]-witness).normal(site_test=True)
    assert witness.normal(site_test=True)
    print("PASS  middle-site formula and both witnesses, including the d=0 case")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
