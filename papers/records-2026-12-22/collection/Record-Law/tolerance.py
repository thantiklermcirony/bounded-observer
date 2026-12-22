"""Finite-record estimates from Tolerance.md. Python 3.12, standard library."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, fsum, pi, sin, sqrt


def mat(f):
    return tuple(tuple(f(i, j) for j in range(3)) for i in range(3))


def add(*terms):
    return mat(lambda i, j: sum(c * M[i][j] for c, M in terms))


def mul(A, B):
    return mat(lambda i, j: sum(A[i][k]*B[k][j] for k in range(3)))


def tr(A):
    return sum(A[i][i] for i in range(3))


I = mat(lambda i, j: int(i == j))
X0 = add((4, I))
dirs = [mat(lambda i, j: int((i, j) in ((a, b), (b, a))))
        for a in range(3) for b in range(a, 3)]  # rational, off-diagonals unnormalized
alpha, beta = F(1, 512), F(1, 128)


def B(X):
    # K = Q + alpha (tr X)^3 + beta tr(X^3), gamma = 1.
    Kx = add((2, X), (-tr(X), I), (3*alpha*tr(X)**2, I), (3*beta, mul(X, X)))
    return add((tr(Kx), I), (-1, Kx), (2, X))


def first(U):
    return add(((144*alpha+24*beta)*tr(U), I), (-24*beta, U))


def second(U, V):
    return add((12*alpha*tr(U)*tr(V)+6*beta*tr(mul(U, V)), I),
               (-3*beta, mul(U, V)), (-3*beta, mul(V, U)))


def measure(U, profile):
    # Evaluate sum_i partial_1 partial_i B^ij, exact through degree four.
    # Each evaluation uses one shared stencil for all output components.
    def stencil(h):
        row = [F(0)]*3
        for i in range(3):
            for s, t in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
                x = [F(0)]*3
                x[0] += s*h
                x[i] += t*h
                y = B(add((1, X0), (profile(x), U)))
                for j in range(3):
                    row[j] += s*t*y[i][j]/(4*h*h)
        return row
    return tuple((4*x-y)/3 for x, y in zip(stencil(F(1, 64)), stencil(F(1, 32))))


def recover_first(U):
    return tuple(measure(U, lambda x: x[0]*x[i]/(2 if i == 0 else 1)) for i in range(3))


def recover_second(U):
    r = measure(U, lambda x: x[0])
    out = [r]
    for i in (1, 2):
        both = measure(U, lambda x: x[0]+x[i])
        out.append(tuple(a-b for a, b in zip(both, r)))
    return tuple(out)


for U in dirs:
    assert recover_first(U) == first(U)
    assert recover_second(U) == second(U, U)
for U, V in combinations(dirs, 2):
    p = recover_second(add((1, U), (1, V)))
    m = recover_second(add((1, U), (-1, V)))
    assert add((F(1, 4), p), (F(-1, 4), m)) == second(U, V)
print("Exact centre reconstructions: 6 first columns, 21 symmetric second pairs.")

rho, duration, eta, A, L = F(1, 10), F(1, 100), F(1, 10**12), F(1, 10**5), F(1, 500)
eps = (eta + A*duration**3)/(duration**2 * rho**3/2) + L*rho
assert eps == F(42, 100000)
print("Illustrative vector bound %.8f, Hessian %.8f, third derivative %.8f at gamma=1."
      % (eps, sqrt(18)*float(eps), 18*eps))

# Three finite-width plateaux. These weights are integrals of the three
# disjoint lobes of the smoothed tent's second derivative.
normals = [(1/sqrt(3), sqrt(2/3)*cos(t), sqrt(2/3)*sin(t)) for t in (0, 2*pi/3, 4*pi/3)]
for a in range(3):
    for b in range(3):
        assert abs(sum(x*y for x, y in zip(normals[a], normals[b]))-int(a == b)) < 1e-14
for U in dirs:
    left, mid = B(X0), B(add((1, X0), (F(1, 3), U)))
    jumps = add((1, mid), (-1, left))
    lobes = add((1, left), (-2, mid), (1, left))
    reads = [[n[0]*sum(n[i]*lobes[i][j] for i in range(3)) for j in range(3)]
             for n in normals]
    for i in range(3):
        for j in range(3):
            estimate = -sqrt(3)/2*sum(n[i]*r[j] for n, r in zip(normals, reads))
            assert abs(jumps[i][j]-estimate) < 1e-13
    assert sum(z**2 for row in jumps for z in row) <= 2.25*max(sum(z*z for z in row)
                                                               for row in reads)+1e-13
print("Three-orientation plateau reconstructions: 6 gradient differences recovered.")


def integrated(delta, n):
    # A one-dimensional section with unit transverse window integral.
    # V=(1+x)(1-x*x)^8, on [-1,1], extended by zero.
    # Check integration by parts numerically. h_rod metrics stay flat.
    d4 = delta**4
    data = []
    for i in range(n+1):
        x = 2*i/n-1
        v = 1-x*x
        V = (1+x)*v**8
        Vpp = -32*x*v**7+(1+x)*(-16*v**7+224*x*x*v**6)
        b = -2*delta*x/sqrt(x*x+d4)
        bpp = 6*delta*d4*x/(x*x+d4)**2.5
        w = (1 if i in (0, n) else 2 if i % 2 == 0 else 4)*2/(3*n)
        data.append((w*V*bpp, w*Vpp*b, w*abs(Vpp)))
    A0, A1, norm = map(fsum, zip(*data))
    assert abs(A0 - A1) < 1e-8
    assert abs(A0) <= 2*delta*norm
    return A0, 2*delta*norm


print("Resolution example: delta, charge, profile bound, Hessian mismatch, best fit error")
for d in (1., .5, .125, .03125):
    result, limit = integrated(d, 32768)
    again, _ = integrated(d, 65536)
    assert abs(again-result) < 1e-8
    print("%.5f %.7f %.7f %.4f %.4f" % (d, result, limit, 3/d, 2/d))

print("Unknown scale: delta, gamma, smallest kinetic Hessian error, value lower bound")
for d in [F(1, 10), F(1, 100), F(1, 1000)]:
    gamma = d*d
    a, b = (-1+d/2)/gamma, 2/gamma
    t = (b-a)/3  # equal signed errors in the trace and trace-free eigenspaces
    assert a+t == b-2*t == d/(3*gamma)
    print("%.5f %.7f %.5f %.5f" % (d, gamma, a+t, (a+t)/4))
