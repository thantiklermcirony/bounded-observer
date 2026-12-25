"""R173. Small exact checks of the field-balance calculation. Standard library."""
from fractions import Fraction as F
from math import comb

# 2 by 2 matrices in row-major order. L and the three symmetric B entries
# are unknowns in one linear homogeneous system evaluated at several loads.
I = (F(1), F(0), F(0), F(1))
D = (F(1), F(0), F(0), F(4))
B = (F(1), F(1, 3), F(2))
L_different = (F(1), F(0), F(1, 4))
L_common = (F(1), F(0), F(1))


def symmetric(u):
    x, y, z = u
    return x, y, y, z


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def scale(s, a):
    return tuple(s*x for x in a)


def mul(a, b):
    x, y, z, w = a
    t, u, v, r = b
    return x*t+y*v, x*u+y*r, z*t+w*v, z*u+w*r


def comm(a, b):
    return sub(mul(a, b), mul(b, a))


def potential(x, y):
    # V = (x^2 + 3 y^2 + x^2 y^2)/2
    return symmetric((1+y*y, 2*x*y, 3+x*x))


def equations(u, spatial, hessians):
    l = symmetric(u[:3])
    for a, b in zip(spatial, u[3:], strict=True):
        yield from sub(mul(l, a), scale(b, I))
    for v in hessians:
        yield from comm(l, v)


def kernel_dim(spatial, hessians):
    cols = []
    for k in range(6):
        u = tuple(F(i == k) for i in range(6))
        cols.append(tuple(equations(u, spatial, hessians)))
    a = list(zip(*cols, strict=True))
    p = 0
    for k in range(6):
        r = next((r for r in range(p, len(a)) if a[r][k]), None)
        if r is None:
            continue
        a[p], a[r] = a[r], a[p]
        a[p] = scale(1/a[p][k], a[p])
        for r in range(p+1, len(a)):
            a[r] = sub(a[r], scale(a[r][k], a[p]))
        p += 1
    return 6-p


def field_examples():
    free = (potential(F(0), F(0)),)
    probed = free + (potential(F(1), F(1)),)
    decoupled = tuple(scale(b, D) for b in B)
    common = tuple(scale(b, I) for b in B)
    split_shape = decoupled[:2] + (scale(F(2), (1, 0, 0, 5)),)
    cases = [
        ('common geometry, mixed loads', common, probed, 1, L_common),
        ('two speeds, vacuum only', decoupled, free, 1, L_different),
        ('two speeds, mixed loads', decoupled, probed, 0, None),
        ('different shapes, vacuum only', split_shape, free, 0, None)
    ]
    for label, spatial, hessians, dim, witness in cases:
        assert kernel_dim(spatial, hessians) == dim
        if witness is not None:
            assert not any(equations(witness+B, spatial, hessians))
        print(label, '  kernel dimension', dim)
    # Directional tests of the nonorthogonal common geometry.
    for x, y in [(1, 0), (0, 1), (1, 1), (1, -1)]:
        c = tuple(x*x*a+2*x*y*b+y*y*d for a, b, d in zip(*common))
        assert c == scale(x*x+F(2, 3)*x*y+2*y*y, I)
    print('common squared speeds for covectors (1,1), (1,-1):', 3+2*B[1], 3-2*B[1])
    # Stable obstruction using spectral norms and row-sum upper bounds.
    v = probed[-1]
    t = comm(D, v)
    assert t == (0, -6, 6, 0) and max(v[0]+v[1], v[2]+v[3]) == 6
    radius = abs(t[1])/(abs(t[1])+4*(2*6+4))
    assert radius == F(3, 35)
    print('minimum joint residual lower bound, Bxx=1:', radius)
    # Field metric ds^2+exp(2s)dt^2 at s=0. The curvature matrix is
    # d_s Gamma_t - d_t Gamma_s + [Gamma_s,Gamma_t].
    gamma_s = (0, 0, 0, 1)
    gamma_t = (0, -1, 1, 0)
    ds_gamma_t = (0, -2, 0, 0)
    turn = sub(ds_gamma_t, scale(-1, comm(gamma_s, gamma_t)))
    assert turn == (0, -1, 1, 0)
    # Responses to the trace, diagonal difference and off-diagonal basis.
    assert comm(I, turn) == (0, 0, 0, 0)
    assert comm((1, 0, 0, -1), turn) == (0, -2, -2, 0)
    assert comm((0, 1, 1, 0), turn) == (2, 0, 0, -2)
    print('hyperbolic target, symmetric parallel matrices have at most one parameter')
    # Christoffel identity. T[a][b][c] = derivative_a C_bc.
    T = [[[F((a+1)*(b+c+1), 7) for c in range(2)]
          for b in range(2)] for a in range(2)]
    def gamma(a, b, c):
        return (T[b][a][c]+T[c][a][b]-T[a][b][c])/2
    for a in range(2):
        for b in range(2):
            for c in range(2):
                assert gamma(b, a, c)+gamma(c, a, b) == T[a][b][c]


def fluid_example():
    # q = derivative of (1-x^2)^3 / 8. q^3 integrates to zero by parity.
    # Integrate q^2 exactly on [-1,1] in one spatial dimension.
    integral = F(36, 64)*sum((-1)**j*comb(4, j)*F(2, 2*j+3) for j in range(5))
    a, b, _, d = (F(52, 25), F(36, 25), F(36, 25), F(73, 25))
    assert a+d == 5 and a*d-b*b == 4
    for j in range(-32, 33):
        x = F(j, 32)
        q = -6*x*(1-x*x)**2/8
        k1, k2 = q, -q
        assert q*k1+q*k2 == (1+q)*(k1+k2) == 0
        phidot1 = (a+b)*q+k1*k1/2
        phidot2 = (d+b)*q+k2*k2/2
        flux = phidot1*(1+q)*k1+phidot2*(1+q)*k2
        assert flux == (a-d)*(1+q)*q*q
    assert integral > 0 and (a-d)*integral < 0
    print('interacting fluid, linear squared speeds:', 1, 4)
    print('momentum and mass transport:', 0, 0)
    print('integrated energy current:', (a-d)*integral)
    print('fluid kinetic matrix depends on q, outside the natural scalar theorem')


if __name__ == '__main__':
    field_examples()
    fluid_example()
    print('PASS')
