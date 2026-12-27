"""R281. Sharp angle budget with two product phases and no free local gates.

Start at s=|00>. A gate is I+(exp(i theta)-1)|p><p| for a unit product
ray p. The rays of the two gates can be chosen independently. Charge
absolute principal angles, allowing either sign. The target is any Bell
ray in span{|01>,|10>}. The sharp total with two gates is

    pi + 2 atan(k/L),   k=(30+sqrt(3))/39,   L=sqrt(9+4 sqrt(3)).

This uses no net change of the one-particle frame. A simultaneous change
of coordinates by local diagonal phases leaves s fixed, permutes the
allowed rays and lets us take the final vector exactly
t=(|01>+|10>)/sqrt(2), including its phase. It costs no physical gate.
One gate is impossible since s-t has coefficient matrix of rank two.

Proof
-----
Let x be the unit intermediate ket and identify two-qubit kets with
their 2 by 2 coefficient matrices. Both s-x and t-x must be nonzero
rank-one matrices. Conversely these conditions suffice. For A=s-x
and a=<s,A>, normalization implies ||A||^2=2 Re a>0. Use the ray A
and phase 1-a ||A||^2/|a|^2 = -a/conj(a) to reach x. The same argument
applied backward to B=t-x and b=<t,B> gives the second forward phase
-conj(b)/b. Thus total cost is

    2 pi - 2 (|arg a|+|arg b|).

Put w=(x01-x10)/sqrt(2). Since det(s-x)=det(t-x)=0 we have

    x00=1-a,  (x01+x10)/sqrt(2)=1-b,  x11=det x=b-1/2,
    w^2=Q=2a(b-1/2)+(1-b)^2.

The remaining constraint on a,b is precisely F+|Q|=0 with

    F=|1-a|^2+|1-b|^2+|b-1/2|^2-1.

Indeed either square root of Q supplies w, and |w|^2=|Q|. We will use
only F+|Q|<=0 for the lower bound.

Write r=sqrt(3), a=A+i L U, b=B+i L V. For sign e=+1 use z=a b.
For e=-1 use z=a conj(b). In the real variables A,U,B,V set

    g_e=Re z - (k/L) Im z.

Each of the following is a globally nonnegative quadratic polynomial

    g_e + l F + p Re Q + h Im Q / L.

For + take (l,p,h)=((136+8r)/429, (-89+20r)/429, (-6+5r)/39).
For - take (1/2,1/4,0). In both cases l>0 and p^2+h^2/L^2<=l^2.
The exact arithmetic below constructs the two homogeneous matrices by
polarization in order A,U,B,V,constant. Symmetric elimination has four
positive pivots then zero for + and five positive pivots for -. Since
every coefficient is in Q(sqrt(3)), this is a rational sign certificate
using only squaring after checking signs. No optimizer is required.

On the feasible set the added terms sum to at most l(F+|Q|)=0. Hence
g_e>=0. Conjugating both a,b gives the other inequality, so for each z

    Re z >= (k/L) |Im z|.

Both a,b have positive real part. Their argument sum and difference are
strictly between -pi and pi. The larger absolute value is |arg a|+|arg b|,
bounded by atan(L/k). This proves the claimed price.

For equality take

    (A,U,B,V)=(3(3-r)/16, (3+r)/48, (3+r)/8, (3-r)/24).

Here F=Q=g_+=0 and all four coordinates are positive. Thus w=0 and both
rank-one matrices are symmetric. The two phases have opposite signs.
If both gates must be of the same sign the certificate is strict. This
calculation does not assert an optimum for circuits with more than two
gates or for restricted families of product rays.

Even strictly positive phases beat 3 pi/2. Set a=7/8 and
b=3/16+i sqrt((89-4 sqrt(22))/768). For u=(Im b)^2,
F=-29/128+2u<0 and F^2-|Q|^2=3u^2-89u/128+2523/65536=0.
Take either square root w of Q. The positive phases pi and
pi-2 arg(b) cost 1.3533232772 pi together. This is an upper bound.
"""
from fractions import Fraction
from math import atan, atan2, cos, pi, sin, sqrt


class K:
    """a + b sqrt(3) with rational a,b."""
    def __init__(self, a=0, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return K(self.a+other.a, self.b+other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return K(self.a*other.a+3*self.b*other.b, self.a*other.b+self.b*other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if not isinstance(other, K):
            other = K(other)
        norm = other.a**2-3*other.b**2
        return self*K(other.a/norm, -other.b/norm)

    def sign(self):
        a, b = self.a, self.b
        if a*b >= 0:
            return int(a+b > 0)-int(a+b < 0)
        return 1 if (a > 0) == (a*a > 3*b*b) else -1

    def __float__(self):
        return float(self.a)+sqrt(3)*float(self.b)


r = K(0, 1)
L2 = 9+4*r
k = (30+r)/39
point = [3*(3-r)/16, (3+r)/48, (3+r)/8, (3-r)/24, K(1)]


def polynomials(y, e):
    a, u, b, v, t = y
    F = a*a-2*a*t+L2*u*u+2*b*b-3*b*t+2*L2*v*v+5*t*t/4
    ReQ = 2*a*b-a*t-2*L2*u*v+(t-b)*(t-b)-L2*v*v
    ImQ_over_L = 2*u*b-u*t+2*a*v-2*(t-b)*v
    g = a*b-e*L2*u*v-k*(e*a*v+u*b)
    return F, ReQ, ImQ_over_L, g


def certify(e, l, p, h):
    assert l.sign() == 1 and (l*l-p*p-h*h/L2).sign() >= 0

    def poly(y):
        F, ReQ, ImQ_over_L, g = polynomials(y, e)
        return g+l*F+p*ReQ+h*ImQ_over_L

    E = [[K(int(i == j)) for i in range(5)] for j in range(5)]
    M = [[(poly([a+b for a, b in zip(x, y)])-poly(x)-poly(y))/2
          for x in E] for y in E]
    signs = []
    for i in range(5):
        signs.append(M[i][i].sign())
        if i == 4:
            break
        assert signs[-1] == 1
        for j in range(i+1, 5):
            for t in range(i+1, 5):
                M[j][t] = M[j][t]-M[j][i]*M[i][t]/M[i][i]
    assert signs == [1, 1, 1, 1, int(e == -1)]
    print("Sum" if e == 1 else "Difference", "certificate pivot signs", *signs)


def circuit():
    assert all(x.sign() > 0 for x in point)
    assert all(x.sign() == 0 for x in polynomials(point, 1))
    L = sqrt(float(L2))
    A, U, B, V, _ = map(float, point)
    a, b = complex(A, L*U), complex(B, L*V)
    first, second = 2*atan2(a.imag, a.real)-pi, pi-2*atan2(b.imag, b.real)
    s = [1., 0., 0., 0.]
    t = [0., 1/sqrt(2), 1/sqrt(2), 0.]
    x = [1-a, (1-b)/sqrt(2), (1-b)/sqrt(2), b-.5]

    def apply(y, endpoint, theta):
        # Recover the single-qubit ray from a symmetric rank-one difference.
        slope = (endpoint[1]-x[1])/(endpoint[0]-x[0])
        ray = [v/(1+abs(slope)**2) for v in [1., slope, slope, slope*slope]]
        change = (complex(cos(theta), sin(theta))-1)*sum(
            u.conjugate()*v for u, v in zip(ray, y))
        return [v+change*u for u, v in zip(ray, y)]

    mid = apply(s, s, first)
    final = apply(mid, t, second)
    assert max(abs(v-u) for v, u in zip(mid, x)) < 1.e-13
    assert max(abs(v-u) for v, u in zip(final, t)) < 1.e-13
    optimum = pi+2*atan(float(k)/L)
    assert abs(abs(first)+abs(second)-optimum) < 1.e-13
    print("Phases in units of pi %.12f and %.12f" % (first/pi, second/pi))
    print("Exact two-gate optimum %.12f pi" % (optimum/pi))
    print("Direct product-ray evolution reached the Bell target.")


def positive_example():
    a = 7/8
    b = complex(3/16, sqrt((89-4*sqrt(22))/768))
    w = (2*a*(b-.5)+(1-b)**2)**.5
    x = [1-a, (1-b+w)/sqrt(2), (1-b-w)/sqrt(2), b-.5]
    second = pi-2*atan2(b.imag, b.real)
    assert 0 < second < pi/2
    for y, angle in [([1., 0., 0., 0.], pi), ([0., 1/sqrt(2), 1/sqrt(2), 0.], -second)]:
        v = [u-t for u, t in zip(y, x)]
        assert abs(v[0]*v[3]-v[1]*v[2]) < 1.e-13
        overlap = sum(z.conjugate()*u for z, u in zip(v, y))/sum(abs(z)**2 for z in v)
        assert abs((complex(cos(angle), sin(angle))-1)*overlap+1) < 1.e-13
    print("Positive-phase construction %.12f pi" % (1+second/pi))


if __name__ == "__main__":
    certify(1, (136+8*r)/429, (-89+20*r)/429, (-6+5*r)/39)
    certify(-1, K(1)/2, K(1)/4, K())
    circuit()
    positive_example()
