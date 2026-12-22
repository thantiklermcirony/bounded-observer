"""Exact local checks for Dynamics.md. Only Python's standard library is used."""
from fractions import Fraction as Q


def check(ok, name):
    if not ok:
        raise ArithmeticError(name)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mult(k, a):
    return tuple(k*x for x in a)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def hamiltonian(g):
    phi = (2, -3, 1)
    k = [(1, 3, -1), (2, 1, -1), (3, 1, 2)]
    v, e, b = (2, 1, -3), (1, 0, 1), (1, 3, -2)
    coeff = g/3

    def L(u, w):
        return coeff*dot(phi, cross(u, w))

    def electric(u, x):
        return add(x, [L(u, ki) for ki in k])

    B = add(b, [L(k[i-2], k[i-1]) for i in range(3)])
    D = electric(v, e)
    spatial = dot(B, B) + sum(dot(ki, ki) for ki in k)

    def lag(y):
        d = electric(y[:3], y[3:])
        return Q(dot(y[:3], y[:3])+dot(d, d)-spatial, 2)

    # Exact centred derivative for a quadratic velocity dependence.
    vel = v+e
    def shift(i, x):
        return vel[:i]+(vel[i]+x,)+vel[i+1:]
    mom = tuple((lag(shift(i, 1))-lag(shift(i, -1)))/2 for i in range(6))
    check(mom[3:] == D, "electric momentum")
    actual = tuple(mom[a]-sum(L(unit, ki)*di for ki, di in zip(k, D))
                   for a, unit in enumerate(((1,0,0), (0,1,0), (0,0,1))))
    check(actual == v, "scalar momentum")
    check(dot(mom, vel)-lag(vel) == (dot(v,v)+dot(D,D)+spatial)/2, "energy")
    check(add([dot(mom[:3], ki) for ki in k], cross(D, b)) ==
          add([dot(v, ki) for ki in k], cross(D, B)), "spatial momentum")


def sphere(g):
    r, f = Q(5, 4), Q(3, 2)
    n, a, b = (mult(Q(1, 3), x) for x in ((1,2,2), (2,1,-2), (-2,2,-1)))
    k = [mult(-3, n), mult(f/r, a), mult(f/r, b)]
    phi = mult(f, n)
    magnetic = [g*dot(phi, cross(k[i-2], k[i-1]))/3 for i in range(3)]
    check(magnetic == [g*f**3/(3*r*r), 0, 0], "shifted radial field")
    check(mult(g*magnetic[0], cross(k[1], k[2])) ==
          mult(g*g*f**5/(3*r**4), n), "unrestricted scalar force")


def null(g, ru, rv, constraint):
    # Values at one regular double null point. Differentiate (2) in u.
    r, f, E, lu = Q(7, 5), Q(-3, 2), Q(5, 4), Q(2, 3)
    pu, pv = (Q(3, 4), Q(-4, 5)), (Q(5, 6), Q(2, 3))
    U = g*g*f**6/(18*r**4)
    W = (f/r)**2+U
    Wf = 2*f/r**2 + g*g*f**5/(3*r**4)
    Wu = Wf*pu[1]-(2*W+2*U)*ru/r
    ruu = constraint+2*lu*ru-r*dot(pu, pu)/2
    ruv = -ru*rv/r+E*(r*W-1/r)/4
    luv = -ruv/r-dot(pu, pv)/2-E*U/4
    puv = add(mult(-1/r, add(mult(ru, pv), mult(rv, pu))), (0, -E*Wf/4))
    ruuv = (-(ruu*rv+ru*ruv)/r+ru**2*rv/r**2
            +E*(2*lu*(r*W-1/r)+ru*W+r*Wu+ru/r**2)/4)
    derivative = ruuv-2*luv*ru-2*lu*ruv+rv*dot(pu, pu)/2+r*dot(pu, puv)
    check(r*derivative+rv*constraint == 0, "null constraint propagation")
    mass_u = ru+4*(ru*ru*rv+r*(ruu*rv+ru*ruv-2*lu*ru*rv))/E
    check(mass_u == r*r*(W*ru-2*rv*dot(pu, pu)/E)+4*r*rv*constraint/E,
          "mass identity including residual")


def density(g, p):
    # Differentiate f^2 F_0 in the original wave equation, before grouping.
    a, w, r, z = Q(4, 3), Q(7, 5), Q(3, 5), Q(6, 5)
    y, f = z**3, a*r*z
    U = g*g*f**6/(18*r**4)
    rho = (w*w+a*a*(z**(-4)+2*z*z))/2+U
    pp = (1-p*p-r*r*rho)/(2*r)
    zp = (z**(-2)-p*z)/r
    zpp = (-2*z**(-3)*zp-pp*z-2*p*zp)/r
    fp = a/z**2
    fpp = -2*a*zp/z**3
    fppp = -2*a*zpp/z**3+6*a*zp*zp/z**4
    force = g*g*f**5/(3*r**4)
    F = fpp+2*p*fp/r-2*f/r**2-force
    Fp = (fppp+2*(pp*fp+p*fpp)/r-2*p*p*fp/r**2
          -2*fp/r**2+4*p*f/r**3-force*(5*fp/f-4*p/r))
    initial = w*w+U+2*F/f+Fp/fp
    defect = 2*y*y+p*y-3
    grouped = (-a*a*(z**(-4)+2*z*z)-U-2*(1-p*y)*defect/(r*r*y*y)
               -g*g*a**4*z**4*(7-4*p*y)/3)
    check(initial == grouped, "proper rod density, grouped equation")
    check(initial < -3*a*a-g*g*a**4, "strict dilution for sample jet")


if __name__ == "__main__":
    for g in (Q(0), Q(-7, 3), Q(4)):
        hamiltonian(g)
        sphere(g)
        for ru, rv in ((-2, 1), (0, 0), (-1, -2)):
            for residual in (0, Q(2, 7)):
                null(g, ru, rv, residual)
        for p in (Q(0), Q(1, 2)):
            density(g, p)
    print("PASS  Legendre transform, spatial momentum and spherical scalar force.")
    print("PASS  Null constraints and mass law on 18 jets, including nonzero residuals.")
    print("PASS  Proper rod density acceleration on 6 jets, including p = 0.")
