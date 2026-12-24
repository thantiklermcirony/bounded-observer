"""R97 Sweep. Exact rational identities and independent numerical examples.

Run with Python 3, standard library only. Quadrature checks are numerical,
not enclosures. The bootstrap and continuum inference are in README.md.
"""

from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O")

getcontext().prec = 64
NODES = (
    ("real", [1632, 1648, 1656, 1672], F(9, 4)),
    ("complex", [2040, 2064, 2148, 2172], F(81, 4)),
)


def dec(q):
    return Decimal(q.numerator)/q.denominator


def ratio(f):
    a, b, c, d = f
    return (d-b)*(c-a)/((d-c)*(b-a))


def divided(y, f):
    a, b, c = (v-u for u, v in zip(y, y[1:]))
    A, B, C = ((v-u)/h for u, v, h in zip(f, f[1:], (a, b, c)))
    D, E = (B-A)/(a+b), (C-B)/(b+c)
    J = (E-D)/(a+b+c)
    return A, B, C, D, E, J


def exact(nodes, target):
    x = list(map(F, nodes))
    assert ratio(x) == target
    count = 0
    for s in (F(1, 2**25), F(1, 7000), F(3, 25), F(7)):
        y = [s*t for t in x]
        a, b, c = (v-u for u, v in zip(y, y[1:]))
        for i in range(1, 26):
            f = [F((j+1+i)**(j+2), i+j*j+1) for j in range(4)]
            A, B, C, D, E, J = divided(y, f)
            lhs = A*C-(B-a*D)*(B+c*E)
            assert lhs == b*(a+b+c)*(B*J-D*E) and lhs != 0
        for mass in (F(1, 7), F(1)):
            for Q in (F(1, 81), F(1), F(49, 4)):
                for d in (F(0), F(1, 3), F(2)):
                    # Delayed mass, mean sqrt(Q), and detuning d.
                    f = [mass*Q*t/(1+Q*(t+d*d)) for t in y]
                    _, B, _, D, E, J = divided(y, f)
                    assert B*J == D*E
                    assert ratio([F(1, 20)+F(2, 5)*v for v in f]) == target
                    count += 1
        for z in (F(0), F(1, 13), F(3, 2), F(19)):
            f = [t*z/(1+t*z) for t in y]
            assert divided(y, f)[-1] == z**3/prod(1+t*z for t in y)
        for i in range(17):
            z = (1+F(i, 16))/s
            assert z/(1+2*x[-1])**4 <= s*s*z**3/prod(1+t*z for t in y)
    print(f"  PASS 100 nonzero defect identities, {count} exact stop mixtures, ratio {target}")
    print("  PASS 16 rational kernels, 68 single-shell lower bounds")


def obstruction(nodes):
    # f_*(y) = P y/(1+Q y), compared with f_* + c y^m. Compute the
    # coefficients of B*J-D*E by Cauchy products at increasing powers of s.
    x = list(map(F, nodes))
    P, Q, c = F(3, 7), F(5, 9), F(-4, 3)
    monomial = {n: divided(x, [v**n for v in x]) for n in range(1, 17)}
    for m in range(3, 17):
        k = m-3
        h = sum(x[0]**i*x[1]**j*x[2]**l*x[3]**(k-i-j-l)
                for i in range(k+1) for j in range(k-i+1) for l in range(k-i-j+1))
        assert monomial[m][-1] == h > 0
        for change in (F(0), c):
            def coeff(column, n):
                return (P*(-Q)**(n-1) + change*(n == m))*monomial[n][column]
            for degree in range(k+1):
                term = sum(coeff(1, i+1)*coeff(5, degree-i+3)
                           - coeff(3, i+2)*coeff(4, degree-i+2)
                           for i in range(degree+1))
                assert term == (P*change*h if degree == k else 0)
    print("  PASS exact obstruction to adding c*y^m for m=3..16, including all lower orders")


def twice_cosine(angle2):
    # Input is the square of a small phase increment.
    term = total = Decimal(2)
    for n in range(1, 20):
        term *= -angle2/((2*n)*(2*n-1))
        total += term
    return total


def integrate(nodes, s, steps):
    # Independently integrate exp(-u) u^6 J(s u^2) on [0,80].
    # Use Lagrange weights on the fixed nodes s*x: the u^6 cancels the
    # third divided difference's scaled denominator, including at u=0.
    # Advance cosine samples by their second-order recurrence.
    h = Decimal(1)/steps
    multiplier = (-h).exp()
    y = [s*x for x in nodes]
    total = Decimal(0)
    for i, yi in enumerate(y):
        w = 1/prod(yi-yj for j, yj in enumerate(y) if j != i)
        for z, mass in LAW:
            if not z:
                continue
            twice = twice_cosine(dec(yi*z)*h*h)
            previous, current, pdf = Decimal(1), twice/2, multiplier
            subtotal = Decimal(0)
            for n in range(1, 80*steps+1):
                factor = 1 if n == 80*steps else 4 if n % 2 else 2
                subtotal += factor*pdf*(1-current)
                previous, current = current, twice*current-previous
                pdf *= multiplier
            total += dec(w*mass)*subtotal
    return h*total/3


LAW = ((F(0), F(1, 10)), (F(1, 4), F(2, 10)),
       (F(1), F(3, 10)), (F(4), F(4, 10)))
assert sum(p for _, p in LAW) == 1


def kernel(nodes):
    for s in (F(1, 32768), F(1, 8192), F(1, 2048)):
        expected = dec(sum(p*z**3/prod(1+s*x*z for x in nodes) for z, p in LAW))
        rough, fine = (integrate(nodes, s, n) for n in (64, 128))
        assert abs(rough-expected) < Decimal("1e-13")
        assert abs(fine-expected) < Decimal("1e-15")
        print(f"  Kernel s={s}, integral {fine:.12f}, rational {expected:.12f}")


def tail(nodes, target):
    # Density 4/[pi*(1+t^2)^2], t>=0. Its cosine transform
    # (1+w) exp(-w), w>=0, follows by differentiating the half-Cauchy
    # integral in its scale. E T^2=1 but E T^4 diverges.
    # f(y)=y/2-y^(3/2)/3+O(y^2). Compare the resulting leading defect.
    x = list(map(Decimal, nodes))
    h = divided(x, [v*v.sqrt() for v in x])[-1]
    limit = Decimal(2)/3*(x[2]-x[1])*(x[3]-x[0])*h
    assert limit < 0
    print("  Heavy-tail example, (observed/target - 1)/sqrt(s)")
    for power in (6, 10, 14, 18):
        s = Decimal(10)**(-power)
        freq = [(s*v).sqrt() for v in x]
        f = [1-(1+w)*(-w).exp() for w in freq]
        defect = (ratio(f)/dec(target)-1)/s.sqrt()
        assert defect < 0
        print(f"    1e-{power:<2}  {defect:.12f}")
    assert abs(defect/limit-1) < Decimal("1e-6")
    print(f"    limit  {limit:.12f}  PASS nonzero distortion")


if __name__ == "__main__":
    for name, nodes, goal in NODES:
        print(name, nodes)
        exact(nodes, goal)
        obstruction(nodes)
        kernel(nodes)
        tail(nodes, goal)
