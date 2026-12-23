"""Exact tests on diagonal momentum changes at Y=0. Python 3, no packages."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


class Vec(tuple):
    def __new__(cls, seq):
        return tuple.__new__(cls, map(Q, seq))

    def __add__(self, other):
        return Vec(x+y for x, y in zip(self, other))

    def __sub__(self, other):
        return Vec(x-y for x, y in zip(self, other))

    def __rmul__(self, scale):
        return Vec(scale*x for x in self)

    def __mul__(self, other):
        a, b, c = self
        x, y, z = other
        return Vec(((b*z+c*y)/2, (c*x+a*z)/2, (a*y+b*x)/2))

    def dot(self, other):
        return sum(x*y for x, y in zip(self, other))


I, P, O = Vec((1, 1, 1)), Vec((1, -1, 0)), Vec((0, 0, 0))
E = tuple(Vec(int(i == j) for i in range(3)) for j in range(3))
R1, R2 = I*E[0], I*E[1]


def L(X):
    return sum(X)*I - 2*X


def linear(a0, p, d0, q):
    # A=a0 I+p L X and D=d0 I+q L X on every diagonal input.
    assert d0*p-a0*q == -2

    def G(X, T):
        A = a0*I + p*L(X)
        D = d0*I + q*L(X)
        return D*(p*L(T)) - A*(q*L(T))

    return G


def challenge(X, T):
    # Factor exp(-x) out of A and U, exp(x) out of D and V.
    # These factors cancel in G. The derivatives of the factors remain.
    S = X - (sum(X)/3)*I
    u = sum(T)/3
    W = T-u*I
    c = 1-S.dot(S)/3
    dc = -2*S.dot(W)/3
    A, D = c*I+2*S, c*I-2*S
    U, V = (-u)*A + dc*I+2*W, u*D + dc*I-2*W
    return D*U - A*V


def second(G, X, S, T):
    # Mixed derivative first along P and then S of G(T).
    # For a quartic in X the four-corner quotient is exactly c0+c2*h^2.
    def quotient(h):
        return Q(1, 4*h*h)*(G(X+h*(P+S), T) - G(X+h*(P-S), T)
                            - G(X-h*(P-S), T) + G(X-h*(P+S), T))

    return Q(1, 3)*(4*quotient(1)-quotient(2))


def residual(G, X):
    def J(S, T):
        return Q(1, 2)*(second(G, X, S, T)-second(G, X, T, S))

    b, c = J(I, R1), J(R1, R2)
    return 2*(b[0]+b[1]-b[2]+2*c[0])


def main():
    cases = [("constant D", linear(1, -1, 2, 0)),
             ("varying D", linear(1, -1, 1, 1)),
             ("zero shear stiffness", linear(1, 0, 3, 2))]
    for label, G in cases:
        for xyz in product((-1, 0, 1), repeat=3):
            X = Vec(xyz)
            assert I*L(X) == X
            for T in E:
                assert G(X, T) == (-2)*T
        assert residual(G, O) == 0
        print(label, "81 momentum tests passed, eta = 0")

    for x in map(Q, (-1, 0, 1)):
        X = x*I
        for T in E:
            assert challenge(X, T) == (-2)*T
            for S in E:
                # G is even in the shear, so both gradients vanish.
                assert challenge(X+S, T) == challenge(X-S, T)
        eta = residual(challenge, X)
        assert eta == 4 and -eta/(36*(-2)) == Q(1, 18)
    print("Non-affine H^2 = rho^2/36 passes the value and first-derivative tests.")
    print("Mixed second derivatives give eta =", eta, "and d^2(H^2)/d rho^2 =", -eta/(36*(-2)))
    result = challenge(Q(1, 2)*P, I)
    assert result == Vec((Q(-25, 18), Q(-25, 18), Q(-61, 18)))
    print("At shear P/2, G(I) =", *result, "instead of -2 -2 -2")


if __name__ == "__main__":
    main()
