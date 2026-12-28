"""R339. Two-readout sharpness in dimension four. Python 3.11, stdlib.
Run normally, with assertions enabled. The certificate uses integer arithmetic
and fractions. No samples of continuous parameters enter the certificate.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

class Poly(dict):
    """Sparse integer polynomials in t, q, s, p in that order."""
    def __add__(self, other):
        out = self.copy()
        for key, c in other.items():
            out[key] = out.get(key, 0) + c
        return Poly((key, c) for key, c in out.items() if c)

    def __sub__(self, other):
        return self + other*(-1)

    def __mul__(self, other):
        if isinstance(other, int):
            return Poly((key, c*other) for key, c in self.items() if c*other)
        out = defaultdict(int)
        for (i, j, k, l), a in self.items():
            for (u, v, w, z), b in other.items():
                out[i+u, j+v, k+w, l+z] += a*b
        return Poly((key, c) for key, c in out.items() if c)

    __rmul__ = __mul__

    def square(self):
        return self*self

    def value(self, t, q, s, p):
        return sum(v*t**i*q**j*s**k*p**l for (i, j, k, l), v in self.items())

one, t, q, s, p = [Poly({tuple(int(i == j) for j in range(4)): 1}) for i in range(-1, 4)]
d = (one+2*t).square()
distances = [one+2*t, one, one+t+q*t, one+t-q*t, t+q*t, t-q*t]

def polynomial():
    # W = product w. A and B sum z and z^2 times products omitting
    # the current index. Appending a distance updates the numerator P
    # by the diagonal and the two orientations of every new cross term.
    W, A, B, P = one, Poly(), Poly(), Poly()
    for length in distances:
        z = length.square()
        w = d*d+s*d*z+p*z*z
        P = P*w+3*z*z*W-z*((2*d*d+s*d*z)*A+(s*d+2*p*z)*B)
        A, B, W = A*w+z*W, B*w+z*z*W, W*w
    return P

def certificate(P):
    # q^(2j) = q^(2j) (q^2 + (1-q^2))^(8-j).
    C = defaultdict(lambda: defaultdict(int))
    for (i, j, u, v), val in P.items():
        assert 2 <= i <= 24 and j % 2 == 0 and j <= 16
        for k in range(j//2, 9):
            C[i, k][u, v] += val*comb(8-j//2, k-j//2)
    assert len(C) == 23*9
    # The common normalized leading polynomial.
    shape = (one+s+p).square()*(4*one-(2*one+s)*(one+s+p))
    B = {(u, v): F(val, 2) for (_, _, u, v), val in shape.items()}
    for k in range(9):
        c = C[2, k]
        assert c[0, 0] > 0
        assert all(F(c[uv], c[0, 0]) == B.get(uv, 0) for uv in set(c) | set(B))
    # C_{ik}/C_{ik}(0,0) - 3 B/4 > 1/64 on the rectangle.
    lower = {}
    for i in range(3, 25):
        for k in range(9):
            c = C[i, k]
            assert c[0, 0] > 0
            bound = F(1, 4)
            for u, v in set(c) | set(B):
                if u+v:
                    val = F(c[u, v], c[0, 0])-F(3, 4)*B.get((u, v), 0)
                    bound += min(0, val)*F(3, 5)**u*F(9, 100)**v
            assert bound > F(1, 64)
            lower[i, k] = bound
    print(f"Numerator monomials {len(P)}. Nine leading coefficient identities verified.")
    print(f"Strict remaining coefficient checks {len(lower)}. Smallest exact lower bound {min(lower.values())} > 1/64.")

def independent(P):
    # Evaluate the original ordered-pair experiment without the recurrence.
    for T, Q, h, l in [(F(1, 3), F(0), F(1), F(4)), (F(3), F(2, 7), F(1, 9), F(3, 8)),
                       (F(2, 9), F(1), F(2), F(5, 7))]:
        E = [0, T*(1+Q), 1+T*(1+Q), 1+2*T]
        D = (1+2*T)**2
        wprod, S, U, V = 1, 0, 0, 0
        for i, a in enumerate(E):
            for j, b in enumerate(E):
                z = (a-b)**2
                f, g = z/(D+h*z), z/(D+l*z)
                S, U, V = S+f*g, U+f, V+g
                if i < j:
                    wprod *= (D+h*z)*(D+l*z)
        assert 32*(S/16-2*(U/16)*(V/16))*wprod == P.value(T, Q, h+l, h*l)
    print("Three direct ordered-pair checks of the numerator identity passed.")

def example():
    E = [F(-1, 2), F(0), F(0), F(1, 2)]
    D = F(13, 27)
    for a in (F(1), F(13, 8), F(4)):
        balanced = 1-D/(2*(a+D))
        rival = sum(a/(a+(x-y)**2) for x in E for y in E)/16
        assert (balanced == rival) == (a != 4)
        print(f"g^2={a}   balanced {balanced}   rival {rival}   difference {balanced-rival}")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this proof check.")
    example()
    P = polynomial()
    independent(P)
    certificate(P)
