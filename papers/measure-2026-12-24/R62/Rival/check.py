"""R62 exact rational tests. Coordinate 2-jets independently of moving frames."""
from fractions import Fraction as Q
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")

I = range(4)
J = range(6)
pairs = ((0, 1), (2, 3), (0, 3), (1, 2), (1, 3), (2, 0))


def matrix(k, f, fx, fy, r):
    """Coordinate order x, y, M, B at (0,0,r,0). The metric there is I.
    w^2=1-k*y^2, A=(f*y + fx*x*y + fy*y^2/2)dx through degree two.
    Compute metric entries to degree two from Cartesian, not polar, fibers.
    """
    # Store a polynomial by a tuple of sorted coordinate indices.
    def add(a, b):
        c = a.copy()
        for m, w in b.items():
            c[m] = c.get(m, 0) + w
        return c

    def mul(a, b):
        c = {}
        for m, w in a.items():
            for n, v in b.items():
                if len(m+n) <= 2:
                    h = tuple(sorted(m+n))
                    c[h] = c.get(h, 0) + w*v
        return c

    A = {(1,): f, (0, 1): fx, (1, 1): fy/2}
    U = mul(A, {(3,): Q(1)})
    V = mul(A, {(): -r, (2,): -Q(1)})
    g = [[{(): Q(i == j)} for j in I] for i in I]
    g[0][0] = add({(): Q(1), (1, 1): -k}, add(mul(U, U), mul(V, V)))
    g[0][2] = g[2][0] = U
    g[0][3] = g[3][0] = V

    def d(i, j, a):
        return g[i][j].get((a,), Q(0))

    def dd(i, j, a, b):
        return (1 + (a == b))*g[i][j].get(tuple(sorted((a, b))), Q(0))

    def ch(h, i, j):
        return (d(h, j, i)+d(h, i, j)-d(i, j, h))/2

    def curv(i, j, a, b):
        return (dd(i, b, j, a)+dd(j, a, i, b)-dd(i, a, j, b)-dd(j, b, i, a))/2 + sum(
            ch(h, i, b)*ch(h, j, a)-ch(h, i, a)*ch(h, j, b) for h in I)

    return [[curv(i, j, a, b) for a, b in pairs] for i, j in pairs]


def det(rows):
    if not rows:
        return Q(1)
    return sum(((-1)**i*x*det([r[:i]+r[i+1:] for r in rows[1:]])
                for i, x in enumerate(rows[0]) if x), Q(0))


def spectral(A):
    tr = sum(A[i][i] for i in J)
    D = det(A)
    fifth = sum(det([r[:i]+r[i+1:] for r in A[:i]+A[i+1:]]) for i in J)
    return tr, D, fifth


def trial(k, f, fx, fy, r):
    k, f, fx, fy, r = map(Q, (k, f, fx, fy, r))
    A = matrix(k, f, fx, fy, r)
    z = f*f
    m = r*r*z/4
    X, Y = r*fx/2, r*fy/2
    assert A == [
        [k-3*m, -f, -X, 0, -Y, 0],
        [-f, 0, 0, 0, 0, 0],
        [-X, 0, m, f/2, 0, 0],
        [0, 0, f/2, 0, 0, 0],
        [-Y, 0, 0, 0, m, f/2],
        [0, 0, 0, 0, f/2, 0]]
    for x in map(Q, range(-3, 4)):  # Seven values identify a degree-six polynomial.
        q = x*x-m*x-z/4
        actual = det([[x*(i == j)-A[i][j] for j in J] for i in J])
        assert actual == q*((x*x-(k-3*m)*x-z)*q-(X*X+Y*Y)*x*x)
    T, D, E = spectral(A)
    assert (T, D, E) == (k-m, -z**3/16, z**2*(k+5*m)/16)
    assert (T if D == 0 else (5*T+16*E/z**2)/6) == k
    return T, D, E


def screw(a, r, u, v, t, s):
    # r radial, v angular velocity in the quotient, t axial, s spare.
    d = 1+a*a*r*r
    base = u*u + r*r*v*v/d
    total = u*u + r*r*(v+a*t)**2 + t*t + s*s
    assert total == base + d*(t+a*r*r*v/d)**2+s*s
    t0 = -a*r*r*v/d
    assert u*u + r*r*(v+a*t0)**2+t0*t0 == base
    assert r*r*(v+a*t0)*a+t0 == 0
    # For b=r/sqrt(d), differentiate b'/b=1/(rd).
    log_derivative = 1/(r*d)
    minus_second_over_b = (1+3*a*a*r*r)/(r*d)**2 - log_derivative**2
    assert minus_second_over_b == 3*a*a/d**2


rng = Random(6209)


def draw():
    return Q(rng.randrange(-8, 9), rng.randrange(1, 8))


for vals in [(-1, -1, 0, 0, 1), (1, 1, 0, 0, 1), (-2, 0, 1, 3, 4),
             (1, 2, 1, 2, 0), (1, 2, 3, -2, 2)]:
    print("k,f,fx,fy,r =", vals, "  T,D,E =", *trial(*vals))
for _ in range(120):
    trial(draw(), draw(), draw(), draw(), abs(draw()))
    screw(draw(), abs(draw())+1, draw(), draw(), draw(), draw())
print("125 coordinate curvature matrices, characteristic polynomials and inversions passed.")
print("120 screw decompositions, horizontal minima and quotient curvatures passed.")
print("Local rational calculations only. No experimental or spacetime data.")
