"""R291 follow-up. When the degree count underprices the spectrum

Setup
-----
As in multiplicity.py, the entire space has N positions of equal
internal dimension d and a static Hermitian H. For one tick exp(-iH)
advances every position and acts as identity on the internal register.
Range R means no direct coupling at a larger cyclic step distance.
All widths below are in turns, the bandwidth of H divided by 2 pi.
Integers k index the Fourier blocks E_k of H/(2 pi), with waves
exp(2 pi i k j/N). Each E_k has spectrum in k/N + Z.

Let D be N times the width, an integer. The minimum exponent among
all eigenvalues of the matrices N E_k can be set to zero. If that exponent was b, use
E'_k=E_((k+b) mod N)-bI/N. This preserves residues and range, as well
as width. The spectral polynomial

    A(X) = sum_(k,i) X^(N lambda_i(E'_k))

now has nonnegative integer coefficients, constant term positive, and
degree D. Unless indicated, d may be arbitrarily large. We drop primes
on the normalized blocks.

Mandatory factor
----------------
For every order q>1 dividing N, let D_q be the largest cyclic distance
at that order and L_q=ceil(D_q/R). Then

    B(X) = product_(q|N, q>1) Phi_q(X)^L_q

divides A. Indeed for j<L_q, at a root w of order q corresponding to
distance D_q, (X d/dX)^j A evaluated at w is N^j sum_k w^k tr(E_k^j).
This vanishes by range jR. Removing all cyclotomic factors gives
A=BC with C integral and C(1)>0. The degree bound D>=deg B sometimes
misses the truth for two separate reasons.

1. Exact width with just the opposite coupling forbidden
-------------------------------------------------------
For every EVEN N>=4 with R=N/2-1 and every even d, the minimum width is

    (N+2)/N turns.

Odd d is impossible. Here B=(1+...+X^(N-1))(1+X) has degree N.
The missing block is equivalent to sum_k (-1)^k E_k=0. Since
sum_k (-1)^k k/N=-1/2, taking traces forces d even. If D<=N+1
then E_k=kI/N except possibly for k=0,1, where E_k=kI/N+P_k for
orthogonal projections (possibly zero). Thus P_0-P_1=I/2, impossible
since the two spectra lie in {0,1}. To attain D=N+2 take rank-one
projections A,B,C on the real plane onto the three directions at
angles 0, 2pi/3 and 4pi/3. Their sum is 3I/2. Set P_0=A, P_1=I-B,
P_2=C and zero elsewhere. Then E_k=kI/N+P_k has exactly the required
support and width. Direct sums give every even multiplicity.

2. A larger Hermitian obstruction at five positions
---------------------------------------------------
At N=5 and R=1 the minimum width is at least 12/5 turns. The mandatory
polynomial (1+...+X^4)^2 already has nonnegative coefficients and
degree 8. This gap holds however large the multiplicity. Attainment
at degree 12 is not proved here.

Suppose D<=11. Write E_2=2I/5+P, E_3=3I/5+Q, E_4=4I/5+R0 with
projectors P,Q,R0. Put A=E_0, B=E_1-I/5. Both A and B have spectra
in {0,1,2}, so f(A)=f(B)=0 for f(x)=x(x-1)(x-2).
Every tr(E_k) is rational and the missing frequency 2 is primitive.
Cyclotomic conjugacy kills every nonconstant frequency of that trace.
Hence rank P - rank Q = d/5. Take a unit v with Pv=v and Qv=0.

Put g=(1+sqrt(5))/2. On every range-one sequence the identity
E_(k+3)-E_k=g(E_(k+2)-E_(k+1)) holds by checking its three Fourier
frequencies. At k=2 and k=1 this gives

    A=(2+g)I/5 + P - gQ + g R0,
    B=(3-g)I/5 + gP - gQ + R0.

Write y=R0 v, s=||y||^2, x=||Py||^2 and z=||Qy||^2. For either
matrix T=cI+uP+wQ+t R0, let a=c+u. We have Tv=a v+t y and
<y,T y>=(c+t)s+u x+w z. Expanding <v,f(T)v>=0 gives

    f(a) + [t f'(a) + t^2(2a-3+c+t)]s + t^2(u x+w z) = 0.

Solving this pair with g^2=g+1 gives

    x=(2-g-(1+g)s)/5,    z=(4-3g)/25 + g s.

Because z<=s we have s<=(3-g)/25. On the other hand (A-I)(A-2I)
is positive semidefinite by its spectrum. Its expectation on v is

    -1/5 + (7+6g)s/5 <= (g-2)/25 < 0.

This is impossible. The script verifies the elimination and the
resulting inequality exactly in Q(sqrt(5)).

3. The polynomial itself can demand more width
---------------------------------------------
The following table gives the smallest degree of any NONZERO
nonnegative-coefficient multiple of B. It does not assert the
existence of compatible Hermitian blocks at those widths.

    N   R   deg B   least degree   test indices    multiplier
   60  12     161       163          5              2+X+2X^2
   60  24     104       106          3,4            1+X^2
   60  28      76        80          11,16          1-X^2+X^4
   72  32     116       120          7,10           1+X^4
   84  40     108       112          19,24          1-X^2+X^4

For each listed multiplier of degree h the product is nonnegative
coefficientwise. Conversely for each 0<=i<h, sum the coefficients of
X^i B at the test indices. One gets the same strictly negative integer
for every i. For any C of lower degree the same sum for BC therefore
equals that negative integer times the positive value C(1).
Hence the sum is negative. The check below uses
integer coefficient arithmetic throughout. Multiplicity is unrestricted.

These examples separate three tests. A determinant or moment count can
force factors, positivity can exclude their smallest multiples, and the
matrix couplings can still exclude spectra that pass both scalar tests.
They concern a static generator on the complete clock space. A single
prepared transfer, leakage outside that space or time-dependent control
can change the problem.
"""

from fractions import Fraction
from functools import lru_cache
from math import gcd, pi
import numpy as np


def even_case(n):
    v = np.column_stack([np.cos(2*pi*np.arange(3)/3), np.sin(2*pi*np.arange(3)/3)])
    A, B, C = np.einsum("ki,kj->kij", v, v)
    I = np.eye(2)
    blocks = I*np.arange(n)[:, None, None]/n
    blocks[:3] += np.array([A, I-B, C])
    eig = np.linalg.eigvalsh(blocks)
    assert abs(np.ptp(eig)-(1+2/n)) < 1e-13
    assert np.max(abs(np.fft.ifft(blocks, axis=0)[n//2])) < 1e-13
    # Reconstruct every time-evolution block via the spectral theorem.
    e, vec = np.linalg.eigh(blocks)
    step = (vec*np.exp(-2j*pi*e[:, None, :]))@vec.transpose(0, 2, 1)
    transfer = np.fft.ifft(step, axis=0)
    reference = np.zeros_like(transfer)
    reference[1] = I
    assert np.max(abs(transfer-reference)) < 1e-13


class Golden:
    """a+b*g with g^2=g+1."""
    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    @staticmethod
    def cast(x):
        return x if isinstance(x, Golden) else Golden(x)

    def __add__(self, other):
        o = self.cast(other)
        return Golden(self.a+o.a, self.b+o.b)

    __radd__ = __add__

    def __neg__(self):
        return Golden(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) + (-self)

    def __mul__(self, other):
        o = self.cast(other)
        return Golden(self.a*o.a+self.b*o.b, self.a*o.b+self.b*o.a+self.b*o.b)

    __rmul__ = __mul__

    def __truediv__(self, divisor):
        return Golden(self.a/divisor, self.b/divisor)

    def __eq__(self, other):
        o = self.cast(other)
        return (self.a, self.b) == (o.a, o.b)


def five_case():
    g = Golden(0, 1)
    x0, x1 = (2-g)/5, -(1+g)/5
    z0, z1 = (4-3*g)/25, g
    rows = []
    for c, u, w, t in [((2+g)/5, 1, -g, g), ((3-g)/5, g, -g, 1)]:
        a = c+u
        assert a*(a-1)*(a-2)+t*t*(u*x0+w*z0) == 0
        assert t*(3*a*a-6*a+2)+t*t*(2*a-3+c+t+u*x1+w*z1) == 0
        rows.append((t*t*u, t*t*w))
    (a, b), (c, e) = rows
    assert a*e-b*c != 0
    upper = (3-g)/25
    assert z0 + z1*upper == upper
    a = 1+(2+g)/5
    slope = g*(2*a-3)+g*g
    assert slope == (7+6*g)/5
    assert (a-1)*(a-2) == Golden(-1)/5
    assert (a-1)*(a-2)+slope*upper == (g-2)/25
    # 1 < g < 2 since 1 < sqrt(5) < 3.
    assert 1 < 5 < 3**2


def product(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c


@lru_cache(None)
def cyclotomic(n):
    f = [-1]+[0]*(n-1)+[1]
    for j in range(1, n):
        if n % j:
            continue
        g = cyclotomic(j)
        q = [0]*(len(f)-len(g)+1)
        for i in reversed(range(len(q))):
            q[i] = f[i+len(g)-1]
            for k, a in enumerate(g):
                f[i+k] -= a*q[i]
        assert not any(f)
        f = q
    return tuple(f)


def mandatory(n, R):
    B = [1]
    for q in range(2, n+1):
        if n % q:
            continue
        dist = n//q*max(j for j in range(1, q//2+1) if gcd(j, q) == 1)
        for _ in range((dist+R-1)//R):
            B = product(B, cyclotomic(q))
    return B


def positivity():
    cases = [(60, 12, 161, [5], [2, 1, 2]),
             (60, 24, 104, [3, 4], [1, 0, 1]),
             (60, 28, 76, [11, 16], [1, 0, -1, 0, 1]),
             (72, 32, 116, [7, 10], [1, 0, 0, 0, 1]),
             (84, 40, 108, [19, 24], [1, 0, -1, 0, 1])]
    for n, R, degree, indices, multiplier in cases:
        B = mandatory(n, R)
        A = product(B, multiplier)
        h = len(multiplier)-1
        assert len(B)-1 == degree and min(B) < 0
        assert len(A)-1 == degree+h and min(A) >= 0 and A[0] > 0
        weights = [sum(B[j-i] for j in indices) for i in range(h)]
        assert min(indices) >= h-1
        assert max(weights) == min(weights) < 0
        print(f"N={n} R={R} mandatory degree {degree}, positive minimum {degree+h}, "
              f"certificate {weights[0]} times C(1)")


if __name__ == "__main__":
    for n in range(4, 101, 2):
        even_case(n)
        assert mandatory(n, n//2-1) == [1]+[2]*(n-1)+[1]
    print("49 even clock examples passed, width (N+2)/N turns.")
    five_case()
    assert mandatory(5, 1) == [1, 2, 3, 4, 5, 4, 3, 2, 1]
    print("Five-position cubic obstruction checked exactly, width >=12/5 turns.")
    positivity()
