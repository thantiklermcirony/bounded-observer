"""Exact small-tilt symbol replay. Python 3.10+, standard library."""
from fractions import Fraction as F


# Adapt the Neighbour jets for s (wave amplitude) and d (signed tilt).
# Through d^10 we can check each matrix entry for j up to five.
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
                if i+k <= 2 and j+l <= 10 and a and b:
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
        for i in range(1, 13):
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



def matrix(j, lam, power, mode):
    def variation(u, pi):
        n, Y, P = wave(lam*d**power, d, u, pi)
        if mode == "regular":
            # At n=y=1 the leading A=n, with mixed rate derivatives.
            A = n*(Y+3*(Y-1)**2) + 7*n*Y*P
        elif mode == "loophole":
            A = F(1, 2)*n*((1+n)*F(1, 2))**-1*(n+P)**-1
        else:
            A = -n
        L = n*Y**2*F(1, 2) - A*P**j
        return [2*L.get((2, k), F(0)) for k in range(11)]

    a, b, t = variation(1, 0), variation(0, 1), variation(1, 1)
    return a, [(z-x-y)/2 for z, x, y in zip(t, a, b)], b


def check_entry(poly, power, leading):
    assert all(x == 0 for x in poly[:power]) and poly[power] == leading


def main():
    examples = {"regular": (F(1), F(1), F(0)),
                "loophole": (F(1, 2), F(-1, 4), F(1, 4)),
                "negative": (F(-1), F(-1), F(0))}
    count = 0
    for j in range(2, 6):
        for mode, (A, An, Ann) in examples.items():
            C = 2*j*(2*j-1)*A
            D = Ann - F(2*j, 2*j-1)*An**2/A
            for lam in [F(-2), F(0), F(3, 2)]:
                a, m, b = matrix(j, lam, j-1, mode)
                check_entry(a, 2*j-2, lam**2/2)
                check_entry(m, 2*j-2, 0)
                check_entry(b, 2*j-2, lam**2-C)
                a, m, b = matrix(j, lam, j, mode)
                check_entry(a, 2*j, lam**2/2-Ann)
                check_entry(m, 2*j-1, -2*j*An)
                check_entry(b, 2*j-2, -C)
                det = a[2*j]*b[2*j-2]-m[2*j-1]**2
                assert det == -C*(lam**2/2-D)
                count += 2
            print(f"j={j}, {mode:8s}, fast lambda²={C}, slow lambda²={2*D}")
    print(f"PASS {count} exact scaled matrix expansions at n=y=1, W=1/2, K=1.")

    # Uniform vanishing of the cost, failure of coefficient-wise vanishing.
    for k in [1, 4, 8]:
        n = F(1, 10**k)
        p = F(1, 5)
        cost = n*p**2/((1+n)*(n+p))
        assert 0 < cost < n*p
        print(f"n=1e-{k}, P=0.2, cost={float(cost):.6g}, A2={float(1/(1+n)):.8f}")


if __name__ == "__main__":
    main()
