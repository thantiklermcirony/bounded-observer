"""R175. Exact checks of the single-rate obstruction and a regular counterexample."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random


class Jet:
    """A value and derivative along one assigned tangent."""
    def __init__(self, x, dx=0):
        self.x = F(x)
        self.dx = F(dx)

    @staticmethod
    def lift(y):
        return y if isinstance(y, Jet) else Jet(y)

    def __add__(self, y):
        y = self.lift(y)
        return Jet(self.x + y.x, self.dx + y.dx)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.x, -self.dx)

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        y = self.lift(y)
        return Jet(self.x * y.x, self.x * y.dx + self.dx * y.x)

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = self.lift(y)
        return Jet(self.x / y.x, (self.dx - self.x / y.x * y.dx) / y.x)

    def sqrt(self):
        r = F(isqrt(self.x.numerator), isqrt(self.x.denominator))
        assert r > 0 and r * r == self.x
        return Jet(r, self.dx / (2 * r))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return tuple(a[i-2] * b[i-1] - a[i-1] * b[i-2] for i in range(3))


def scaled(t, x):
    return tuple(t * y for y in x)


def add(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def unit(j):
    return tuple(F(i == j) for i in range(3))


def row(X, i):
    return tuple(a[i] for a in X)


def det(K):
    return dot(cross(K[0], K[1]), K[2])


def terms(v, K, lam, eps=0):
    # Compute the projected third velocity from the invariant two-by-two system.
    a, b, c = K
    x, y, r = v
    A, B, D = dot(a,a)-x*x, dot(a,b)-x*y, dot(b,b)-y*y
    E, G = dot(a,c)-x*r, dot(b,c)-y*r
    delta = A*D-B*B
    assert A.x > 0 and delta.x > 0
    alpha, beta = (D*E-B*G)/delta, (A*G-B*E)/delta
    w = r - x*alpha - y*beta
    C = cross(a,b)
    rho = dot(C,C).sqrt()
    assert det(K).x > 0
    s = w/rho
    L0 = (dot(v,v) - sum(dot(t,t) for t in K))/2
    return L0 - lam*s + eps*s*s, rho*rho*rho/det(K)*lam/(lam-2*eps*s), C


def jets(xs, ds):
    return tuple(Jet(x,d) for x,d in zip(xs, ds, strict=True))


def derivative(v, K, lam, dv, dK, eps=0):
    return terms(jets(v,dv), tuple(jets(x,dx) for x,dx in zip(K,dK,strict=True)), lam, eps)


def family(v, K, lam, H):
    a,b,c = K
    C = cross(a,b)
    # Differentiate in each independent velocity and gradient component.
    zero = unit(-1)
    q = [derivative(v,K,lam,unit(j),[zero]*3)[0].dx for j in range(3)]
    M = []
    for j in range(3):
        col = []
        for A in range(3):
            dK = [unit(j) if i == A else zero for i in range(3)]
            col.append(-derivative(v,K,lam,zero,dK)[0].dx)
        M.append(col)
    F0 = tuple(dot(v,M[i])-dot(q,row(K,i)) for i in range(3))
    for i in range(3):
        L, lapse2, _ = derivative(v,K,lam,row(K,i),[scaled(t,unit(i)) for t in v])
        assert -L.dx == F0[i]
        assert F0[i] * lapse2.x == lam*C[i]
        L2, n22, _ = derivative(v,K,lam,row(K,i),[scaled(t,unit(i)) for t in v],F(1,20))
        assert n22.x > 0 and -L2.dx * n22.x == lam*C[i]
    # Differentiate the weighted and bare current in three spatial directions.
    div, weighted, trial = 0, 0, 0
    for i in range(3):
        dK = [h[i] for h in H]
        _, n2, cj = derivative(v,K,lam,zero,dK)
        Fi = lam * cj[i] / n2
        div += Fi.dx
        weighted += (n2 * Fi).dx
        # A relative lapse tilt with ratio 1 at the point and gradient C.
        trial += (Jet(1,2*C[i]) * n2 * Fi).dx
    assert weighted == 0 and trial == 2*lam*dot(C,C) > 0
    return div, F0, q, n2.x


rng = Random(175)
def pick():
    return F(rng.randint(-3,3))


def hessian():
    U = [[pick() for _ in range(3)] for _ in range(3)]
    return [[U[i][j]+U[j][i] for i in range(3)] for j in range(3)]


count = 0
for r in range(120):
    a = (F(rng.randint(2,6)), F(0), F(0))
    b = (pick(), F(rng.randint(2,6)), F(0))
    c = (pick(), pick(), F(rng.randint(1,6)))
    t = r % 3
    K = tuple(x[t:]+x[:t] for x in [a,b,c])
    v = tuple(pick()/16 for i in range(3))
    lam = F(rng.randint(1,7),5)
    hit, *_ = family(v,K,lam,[hessian() for _ in range(3)])
    count += (hit != 0)
print('120 independent-gradient triples, 1440 partial derivatives and 360 boost derivatives.')
print('All 120 weighted divergences vanish. Nonzero bare divergences:', count)
print('All 120 tilted rates expose the current.')
print('360 additional boost derivatives with a momentum-dependent lapse passed.')
assert count > 90

# At the marked point k1=e1, k2=e2, k3=e3, v=0. Only phi3 has a nonzero Hessian.
K = tuple(unit(i) for i in range(3))
H = [[[F(i==j==2 and A==2) for j in range(3)] for i in range(3)] for A in range(3)]
hit, J, q, n2 = family(unit(-1), K, F(1), H)
assert hit == 1 and J == unit(2) and q == list(scaled(-1,unit(2))) and n2 == 1
_, varied, _ = derivative(unit(-1), K, F(1),unit(2),[unit(-1)]*3,F(1,20))
assert varied.x == 1 and varied.dx == F(1,10)
print('Marked point: v=0, q=(0,0,-1), J=(0,0,1), N=1, bare divergence 1.')

# Check the dimension of the space of equivariant curl weights for several fields.
# For each active pair (a,b), use gradients e1,e2 there, with all others zero.
# The response coefficient of e3 isolates Omega_ab.
for size in range(1,8):
    pairs = [(i,j) for i,j in product(range(size),repeat=2) if i<j]
    for a,b in pairs:
        k = [unit(-1)]*size
        k[a],k[b] = unit(0), unit(1)
        assert [cross(k[i],k[j])[2] for i,j in pairs] == [F((i,j)==(a,b)) for i,j in pairs]
print('Two-form coefficient isolation for 1 through 7 scalars passed.')

for _ in range(120):
    K = [tuple(pick() for _ in range(3)) for _ in range(3)]
    beta = pick()
    C = cross(K[1], K[2])
    for j in range(3):
        grad = [jets(k,unit(j) if A==0 else unit(-1)) for A,k in enumerate(K)]
        matter = det(grad) - beta*dot(grad[0],grad[0])/2
        assert matter.dx + beta*K[0][j] == C[j]
print('120 degenerate zero-coefficient examples with an arbitrary trace shift passed.')

# Material-clock obstruction. If sU=gamma*KcrossC, d orthogonal to K and C
# forces opposite, nonzero derivatives. Test both signs of gamma.
cases = 0
for r in range(240):
    K, C = tuple(pick() for _ in range(3)), tuple(pick() for _ in range(3))
    d = cross(K,C)
    if not dot(d,d):
        continue
    gamma, s = F(1 if r%2 else -1), F(r+1,13)
    U = scaled(gamma/s, d)
    lhs = scaled(s*gamma,cross(C,d))
    rhs = scaled(gamma,add(cross(scaled(s,d),C),cross(K,cross(d,U))))
    assert lhs == scaled(-1,rhs) and dot(lhs,lhs)>0
    cases += 1
print('Opposite derivative checks for material lapse:', cases)
assert cases>200
print('PASS')
