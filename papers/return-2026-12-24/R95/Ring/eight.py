"""Regular octagon. Exact spurious-denominator exclusion over Gaussian rationals."""
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O")

w = sp.Symbol("w")
I, R = sp.I, sp.Rational


def poly(expr):
    return sp.Poly(expr, w, domain=sp.QQ_I)


def sharp(Q):
    """w^4 conjugate(Q(1/conjugate(w)))."""
    return poly(sum(sp.conjugate(Q.nth(k))*w**(4-k) for k in range(5)))


def witness():
    E, F = R(1, 4), R(175, 528)
    p = sp.Matrix([4, 0, 3])*(E/5)
    q = sp.Matrix([0, 4, -3])*(F/5)
    records = ((E, p), (F, q), (1-E-F, -p-q))
    assert [z*z-r.dot(r) for z, r in records] == [0, 0, R(1, 16)]
    assert p[2]*q[2] != 0 and p.cross(q)[2] != 0
    # Compute Y/w directly from the three unreduced B^2/D terms.
    total = 0
    for z, (x, y, h) in records:
        plus, minus = x+I*y, x-I*y
        B = plus-2*h*w-minus*w**2
        D = 2*z*w-minus*w**2-plus
        total += B**2/(w*D)
    top, bottom = sp.fraction(sp.cancel(total, extension=I))
    lead = poly(bottom).LC()
    return poly(top).quo_ground(lead), poly(bottom).monic()


def main():
    P, Q = witness()
    W = poly(w**8-1)
    assert P.degree() == Q.degree() == 4 and Q.LC() == 1
    assert Q.gcd(P).is_one and Q.gcd(W).is_one
    assert Q.gcd(sharp(Q)).degree() == 2
    assert Q.TC() != 0 and P.TC() == -2*Q.TC() and P.LC() == -2
    print("PASS m^2=1/16, reduced type (4,4), both endpoints -2, true reciprocal pair")

    # Rival N/H satisfies NQ-PH=cW. Therefore H=Q+cA with deg A<4.
    A = (-W*P.invert(Q)).rem(Q)
    assert A.degree() <= 3 and not (P*A+W).rem(Q)
    assert A.TC() != 0 and sp.expand(Q.TC()**2-W.TC()) != 0
    c = sp.cancel((W.TC()/Q.TC()-Q.TC())/A.TC(), extension=I)
    assert c != 0
    H = Q+A.mul_ground(c)
    N = (P*H+W.mul_ground(c)).exquo(Q)
    assert H.degree() == N.degree() == 4 and H.LC() == 1
    assert sp.expand(H.TC()*Q.TC()) == W.TC()
    assert sp.expand(N.TC()-N.LC()*H.TC()) == 0
    assert N*Q-P*H == W.mul_ground(c)
    assert H.gcd(W).is_one and N.gcd(H).is_one
    print("PASS nonzero alternate branch, eight equal samples, matching endpoints within each fit")

    common = H.gcd(sharp(H))
    assert common.is_one
    print("PASS gcd(H,Hsharp) = 1 over Q(i), so the alternate fit has no massive reciprocal pair")


if __name__ == "__main__":
    main()
