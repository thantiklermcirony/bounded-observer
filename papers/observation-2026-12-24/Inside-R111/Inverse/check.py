"""Exact local examples for Inverse. Standard library, no integration data."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product

N = 5  # ordinary Taylor coefficients of area offset, through order four


class Series:
    def __init__(self, entries):
        self.c = ([Q(x) for x in entries] + [Q(0)] * N)[:N]

    def __add__(self, y):
        if not isinstance(y, Series):
            y = Series([y])
        return Series(a + b for a, b in zip(self.c, y.c))

    __radd__ = __add__

    def __mul__(self, y):
        if not isinstance(y, Series):
            y = Series([y])
        return Series(sum(self.c[j] * y.c[k-j] for j in range(k+1))
                      for k in range(N))

    __rmul__ = __mul__

    def __truediv__(self, y):
        if not isinstance(y, Series):
            y = Series([y])
        a = []
        for k in range(N):
            a.append((self.c[k] - sum(a[j] * y.c[k-j] for j in range(k))) / y.c[0])
        return Series(a)

    def derivative(self):
        return Series(j * self.c[j] for j in range(1, N))

    def primitive(self, constant):
        return Series([constant] + [a / (j+1) for j, a in enumerate(self.c)])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def bilinear(a, matrix, b):
    return dot(a, [dot(row, b) for row in matrix])


A = Series([5, 1])
R0 = Q(7, 6)
ell0 = Q(5, 4)
load = Q(1, 64)
H0 = Q(1, 5)
grad = (Q(1, 10), Q(-2, 15), Q(1, 12))
hess = [[Q(i, 15) for i in row] for row in [(3, 1, -4), (1, 5, 2), (-4, 2, 7)]]
pairs = list(combinations(range(3), 2))
axes = [tuple(Q(i == j) for j in range(3)) for i in range(3)]
menu = axes + [tuple((3*x+4*y)/5 for x, y in zip(axes[i], axes[j])) for i, j in pairs]


def forward(v, b2):
    # Manufacture the observed z through order four from the original equations.
    # Normal-coordinate matter data suffice through the second derivative of H.
    assert dot(v, v) == 1
    d1 = dot(grad, v)
    d2 = bilinear(v, hess, v) - R0/5*d1 - b2/2*dot(grad, grad)
    r, ell, t = Series([R0]), Series([ell0]), Series([0])
    E0 = 1 + b2*H0
    E = Series([E0])
    for _ in range(N):
        U = H0 + d1*t + d2/2*t*t
        rA = load*ell/r
        BA = (Q(3, 4)*A*E + load*ell)/(r*r) + Q(-1, 4)*Series([1])/A
        EA = 2*(b2*U + (-1)*E)/A
        t = (Series([1])/r).primitive(0)
        r, ell, E = rA.primitive(R0), (ell*BA).primitive(ell0), EA.primitive(E0)
    return ell/r


def recover(z, b2):
    r = (load*z).primitive(R0)
    E = Q(4, 3)*r*r*(z.derivative()/z + Series([Q(1, 4)])/A)/A
    U = (E + A*E.derivative()/2)/b2
    dU = r*U.derivative()
    ddU = r*dU.derivative()
    return U.c[0], dU.c[0], ddU.c[0]


for beta in (Q(1), Q(1, 8), Q(1, 4096)):
    rows = [recover(forward(v, beta**2), beta**2) for v in menu]
    g = tuple(row[1] for row in rows[:3])
    assert g == grad and all(a == H0 and d == dot(g, v)
                             for v, (a, d, _) in zip(menu, rows))
    k = [dd + R0/5*d + beta**2*dot(g, g)/2 for a, d, dd in rows]
    M = [[k[i] if i == j else Q(0) for j in range(3)] for i in range(3)]
    for (i, j), val in zip(pairs, k[3:]):
        M[i][j] = M[j][i] = (25*val - 9*k[i] - 16*k[j])/24
    assert M == hess
    print(f"beta={beta}   six launches   H, gradient and Hessian exact")

print("Mixed curvature matrix in the launch frame")
for i in range(3):
    print(" ".join(str(-M[i][j]/(2*H0) + g[i]*g[j]/(4*H0**2)) for j in range(3)))


def norm3(a, b, c):
    # C_abc C^abc / 3! in a Minkowski orthonormal frame
    out = Q(0)
    for I in combinations(range(4), 3):
        det = 0
        for i, j, k in permutations(I):
            sign = (-1)**((i > j) + (i > k) + (j > k))
            det += sign*a[i]*b[j]*c[k]
        out += (-1 if 0 in I else 1) * det**2
    return out


plane = [(i, j, 0, 0) for i, j in product(range(-2, 3), repeat=2)]
assert all(norm3(*triple) == 0 for triple in product(plane, repeat=3))
print(f"Planar triples with zero interaction: {len(plane)**3}")
T, L = Q(3), Q(2)
eta = T*L**4/4
for i in range(1, 4):
    dx = tuple(Q(j == i) for j in range(4))
    c2 = 1 + eta*T*norm3((1/(T*L), 0, 0, 0), (0, 1/L, 0, 0), dx)
    assert c2 == (1 if i == 1 else Q(3, 4))
    print(f"axis {i}   perturbed X squared speed = {c2}")


def moments():
    # C^2 compactly supported base s^3 (1-s)^3 on [0,1].
    def moment(m):
        return sum(Q(c, m+j+4) for j, c in enumerate((1, -3, 3, -1)))

    gram = [[moment(i+j) for i in range(3)] for j in range(3)]
    work = [row + list(axis) for row, axis in zip(gram, axes)]
    for i in range(3):
        work[i] = [x/work[i][i] for x in work[i]]
        for j in range(3):
            if i != j:
                work[j] = [a - work[j][i]*b for a, b in zip(work[j], work[i])]
    for i, target in enumerate((1, 1, 2)):
        p = [x*target for x in work[i][3:]]
        assert [dot(row, p) for row in gram] == [target*x for x in axes[i]]
        print(f"one-sided kernel {i} polynomial:", *(str(x) for x in p))


assert 2*sum(Q(c, 2*j+1) for j, c in enumerate((1, -3, 3, -1))) == Q(32, 35)
moments()
