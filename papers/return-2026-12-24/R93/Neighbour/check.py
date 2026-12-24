"""Frozen longitudinal characteristics. Python 3 + NumPy, no input files."""
from fractions import Fraction as F
from math import comb, sqrt

import numpy as np


# Taylor jets in wave amplitude s and background variation d.
# Every coefficient up to (2, 3) is exact.
class Jet(dict):
    def __init__(self, x):
        super().__init__(x if isinstance(x, dict) else {(0, 0): F(x)})

    def __add__(self, x):
        other = Jet(x)
        return Jet({i: self.get(i, 0) + other.get(i, 0)
                    for i in self.keys() | other.keys()})

    __radd__ = __add__

    def __neg__(self):
        return self * -1

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        out = {}
        for (i, j), a in self.items():
            for (k, l), b in Jet(x).items():
                if i+k <= 2 and j+l <= 3 and a and b:
                    key = (i+k, j+l)
                    out[key] = out.get(key, 0) + a*b
        return Jet(out)

    __rmul__ = __mul__

    def __pow__(self, r):
        if isinstance(r, int) and r >= 0:
            out = Jet(1)
            for _ in range(r):
                out *= self
            return out
        assert self.get((0, 0)) == 1
        out = term = Jet(1)
        for i in range(1, 6):
            term = term * (self-1) * ((F(r)+1-i)/i)
            out += term
        return out


s, d = Jet({(1, 0): F(1)}), Jet({(0, 1): F(1)})


def wave(c, p, u, pi, y=1):
    """Direct variation of the rest-frame gradients at unit density."""
    q = (1+s*u)**2 - (s*c*u)**2
    n = q**F(1, 2)
    Y = ((1+s*u)*y + s*c*(p*u-pi)) * q**F(-1, 2)
    P = (p+s*pi)**2 - (y-s*c*pi)**2 + Y**2
    return n, Y, P


def symbol(action, j=0):
    def h(u, pi):
        return 2*action(u, pi).get((2, j), F(0))

    a, b = h(1, 0), h(0, 1)
    return a, (h(1, 1)-a-b)/2, b


def determinant(matrix):
    a, m, b = matrix
    return a*b-m*m


def slow(lam, g, gn, gnn, h):
    """Use f=y²/2, n=y=1. Include mixed G derivatives and variable P² terms."""
    def action(u, pi):
        n, Y, P = wave(lam*d, d, u, pi)
        G = (g + gn*(n-1) + gnn*(n-1)**2*F(1, 2)
             + 3*(Y-1) - 7*(Y-1)**2 + 4*(n-1)*(Y-1))
        return (n*Y**2-G*P)*F(1, 2) + h*n*Y*P**2

    a, b, z, t = (symbol(action, j) for j in range(4))
    assert a == (0, 0, -g)
    assert b == (0, -(g*lam+gn), 0)
    assert z[0] == (F(1, 2)-g)*lam**2 + 2*(g-gn)*lam-gnn/2
    assert z[1] == t[0] == t[2] == 0
    delta = gn*gn/g-gnn/2-2*g*g
    assert z[0]*a[2]-b[1]**2 == -g*((lam+2*g)**2/2+delta)
    return delta


def quadratic(c, p, h=0):
    def action(u, pi):
        n, Y, P = wave(c, p, u, pi)
        return n*(Y**2*F(1, 2)-P*F(1, 6)+h*P**2)

    return symbol(action)


def poly(r):
    return [-2*r*r, -4*r, -3-13*r*r, -8*r, 3+7*r*r]


def evaluate(coeff, x):
    return sum(v*x**j for j, v in enumerate(coeff))


def roots(p, h):
    # Recover the speed pencil from c=0,+1,-1, then form its determinant.
    z = quadratic(0, p, h)
    a = quadratic(1, p, h)
    b = quadratic(-1, p, h)
    pol = [[t, (u-v)/2, (u+v)/2-t] for t, u, v in zip(z, a, b)]
    row = [sum(pol[0][i]*pol[2][j]-pol[1][i]*pol[1][j]
               for i in range(3) for j in range(3) if i+j == k)
           for k in range(5)]
    return np.roots(np.asarray(row[::-1], dtype=float))


def shear(y, tilt, strain, corrected):
    """Tilt and trace-free axial strain. Unit n,I and null polarization."""
    u = F(4)/y
    n, Y, P = wave(1, tilt, u, 1, y)
    # Axial eigenvalue of dev(B/b²), accurate to first order in strain.
    S = F(2, 3)*((1+strain)*(1+2*s*u) - (1-strain*F(1, 2))) * n**F(-2, 3)
    L = n*(Y**2*F(1, 2) - P*F(1, 10) - F(9, 128)*Y**2*S**2)
    if corrected:
        L += n*(F(3, 40)*S*P - F(9, 2048)*Y**2*S**3)
    assert L.get((2, 0), 0) == 0
    return 2*L.get((2, 1), 0)


def main():
    for g, gn, gnn in [(F(1, 3), F(1, 3), F(0)), (F(1, 3), F(1, 3), F(-2)),
                       (F(1, 4), F(0), F(0)), (F(1, 4), F(2), F(3))]:
        for h in [-100, 0, 100]:
            for lam in map(F, [-2, 0, 1]):
                delta = slow(lam, g, gn, gnn, h)
        print(f"G={g}, nG_n={gn}, n²G_nn={gnn}, Delta={delta}")
    print("Exact slow-symbol checks passed for all 36 jets.")

    for p in [F(-1, 3), F(0), F(1, 10), F(3, 4)]:
        for c in map(F, [-2, -1, 0, 1, 2]):
            mat = quadratic(c, p)
            assert mat == ((1+5*p*p)*c*c/6, -(2*p*c*c+c+p)/3, c*c-F(1, 3))
            assert 18*determinant(mat) == evaluate(poly(p), c)
        coeff = [sum(poly(p)[i]*comb(i,j)*(-1)**i*F(1,2)**(i-j)
                     for i in range(j, 5)) for j in range(5)]
        assert coeff[::-1] == [3+7*p*p, 6+8*p+14*p*p, (3+24*p-5*p*p)/2,
                               (-3+20*p-19*p*p)/2, (-9+48*p-77*p*p)/16]
    print("Exact quadratic symbol, determinant and shifted coefficients passed.")

    r = sorted(roots(F(1, 10), 0), key=lambda z: (z.real, z.imag))
    assert r[-1].real > 1 and r[1].imag < 0 < r[2].imag
    print("r=0.1 roots:", ", ".join(f"{z.real:.8f}{z.imag:+.8f}i" for z in r))
    p = F(1, 100000)
    for h in [-100, 0, 100]:
        z = max(roots(p, h), key=lambda z: z.imag)/float(p)
        assert abs(z-(-2/3+1j*sqrt(2)/3)) < 1e-5
        print(f"r=1e-5, +{h} n P², c+/r = {z.real:.8f}{z.imag:+.8f}i".replace("+-", "-"))

    for y in [F(1, 2), F(1), F(5, 3)]:
        for tilt, strain, expected in [(d, 0, -8/y), (0, d, -3)]:
            assert shear(y, tilt, strain, False) == expected
            assert shear(y, tilt, strain, True) == 0
    print("Exact shear example: null value and both linear defects vanish after repair.")


if __name__ == "__main__":
    main()
