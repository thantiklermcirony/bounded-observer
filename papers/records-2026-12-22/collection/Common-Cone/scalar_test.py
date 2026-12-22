"""Exact examples for Scalars.md. Run with Python 3, standard library only."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import prod


def check(ok, label):
    if not ok:
        raise AssertionError(label)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def det(rows):
    n = len(rows)
    return sum((-1)**sum(p[i] > p[j] for j in range(n) for i in range(j))
               * prod(rows[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def omit(rows, i):
    return [r[:i]+r[i+1:] for r in rows]


def metric(v):
    # G = I + 11^T is positive definite and couples every pair of fields.
    return tuple(x+sum(v) for x in v)


def inverse_metric(q):
    offset = Q(sum(q), len(q)+1)
    return tuple(x-offset for x in q)


# Flat coordinates consist of four rows of five entries, then five field
# values. Row zero is velocity for L and canonical momentum for F.
X = ((2, 1, -1, 1, 1), (0, 1, 1, 2, -1),
     (1, 0, 1, 0, 2), (-1, 1, 0, 1, -1))
PHI = (0, 1, 2, 3, Q(2, 3))


def unpack(z):
    return [z[i:i+5] for i in range(0, 20, 5)]


def form(z, field=4):
    # phi^(field+1) dphi^1 wedge ... wedge dphi^4
    return z[20+field]*det([r[:4] for r in unpack(z)])


def lagrangian(z):
    rows = unpack(z)
    return form(z)+sum(sign*dot(r, metric(r))
                       for sign, r in zip((1, -1, -1, -1), rows))*Q(1, 2)


def shift(z):
    spatial = [r[:4] for r in unpack(z)[1:]]
    return tuple(z[24]*(-1)**i*det(omit(spatial, i)) for i in range(4))+(0,)


def energy(z):
    q, *spatial = unpack(z)
    p = tuple(a-b for a, b in zip(q, shift(z)))
    return (dot(p, inverse_metric(p))+sum(dot(k, metric(k)) for k in spatial))*Q(1, 2)


def derivatives(f, z):
    # Every polynomial used here has degree <= 2 in EACH coordinate.
    # Hence the centred first derivative is exact, also when applied twice.
    value = lru_cache(None)(f)

    def diff(*axes):
        def rec(x, slots):
            if not slots:
                return value(x)
            i, *rest = slots
            low = x[:i]+(x[i]-1,)+x[i+1:]
            high = x[:i]+(x[i]+1,)+x[i+1:]
            return Q(rec(high, rest)-rec(low, rest), 2)
        return rec(z, axes)

    return diff


def force(z, field):
    # Euler derivative for affine profiles. The full second-jet contribution
    # of the four-form vanishes by the symbol check below.
    d = derivatives(lambda x: form(x, field), z)
    return tuple(d(20+a)-sum(d(5*mu+a, 20+field)*z[5*mu+field]
                             for mu in range(4)) for a in range(5))


def example(rows):
    z = sum(rows, ())+PHI
    v, *k = rows
    b = shift(z)
    q = tuple(a+c for a, c in zip(metric(v), b))
    state = q+z[5:]
    dL, dF = derivatives(lagrangian, z), derivatives(energy, state)
    check(tuple(dL(a) for a in range(5)) == q, "momentum shift")
    check(tuple(dF(a) for a in range(5)) == v, "inverse Legendre map")
    check(energy(state)+lagrangian(z) == dot(q, v), "Legendre value")
    flux = []
    for i, ki in enumerate(k, 1):
        flux.append(sum(dF(a)*dF(5*i+a) for a in range(5)))
        check(flux[-1] == dot(q, ki) and dot(b, ki) == 0, "flux")

    # All 250 field-pair and symmetric spacetime-slot coefficients.
    for a in range(5):
        for c in range(5):
            for mu, sign in enumerate((1, -1, -1, -1)):
                for nu in range(mu, 4):
                    lhs = dL(5*mu+a, 5*nu+c)+dL(5*nu+a, 5*mu+c)
                    rhs = 2*sign*(1+int(a == c)) if mu == nu else 0
                    check(lhs == rhs, "principal symbol")
    # For phi^4 as coefficient the form is closed. For phi^5 its derivative
    # is the five-volume form, with Euler derivative the signed minors.
    check(force(z, 3) == (0,)*5, "closed four-form")
    bulk = force(z, 4)
    check(bulk == tuple((-1)**a*det(omit(rows, a)) for a in range(5)), "bulk force")
    check(all(dot(r, bulk) == 0 for r in rows), "stress identity")
    return tuple(flux), bulk, b, form(z)


def controls():
    # F = sqrt((1+q^2)(1+|k|^2))-1. Use exact rational square roots.
    q = Q(3, 4)
    for k, root in [((0, 0, 0), Q(5, 4)), ((0, q, 0), Q(25, 16))]:
        check(root**2 == (1+q*q)*(1+dot(k, k)), "square root")
        fq = q*(1+dot(k, k))/root
        check(all(fq*ki*(1+q*q)/root == q*ki for ki in k), "nonlinear flux")
    # At k=0, speed squared = F_qq F_kk in any unit direction.
    gamma = Q(5, 4)
    speed2 = gamma**(-3)*gamma
    check(speed2 == Q(16, 25), "unequal speed")
    print("PASS  Nonlinear flux control. Loaded speed squared", speed2, "vs 1.")

    # Singular F = q sqrt(1+|k|^2). At zero spatial gradient the
    # longitudinal principal matrix has only its lower left entry q.
    k = (Q(3, 4), 0, 0)
    check(gamma**2 == 1+dot(k, k), "singular square root")
    check(all(gamma*(q*ki/gamma) == q*ki for ki in k), "singular flux")
    singular = derivatives(lambda x: gamma*x[0], (q,))
    check(singular(0, 0) == 0, "singular momentum Hessian")
    print("PASS  Singular flux control. Momentum Hessian vanishes.")

    # L = m(du,dw)+Y_u^2 at du=(1,0,0,0). Its symbol has determinant
    # -(lambda^2-1)^2. The companion square contains -G^(-1)D twice.
    G, D = ((3, 1), (1, 0)), ((-1, -1), (-1, 0))
    Ginv = ((0, 1), (1, -3))
    check(all(dot(r, c) == int(i == j) for i, r in enumerate(Ginv)
              for j, c in enumerate(zip(*G))), "inverse kinetic matrix")
    # Equality at three points fixes this quadratic in lambda squared.
    for t in (0, 1, 4):
        symbol = [[t*x+y for x, y in zip(r, s)] for r, s in zip(G, D)]
        check(det(symbol) == -(t-1)**2, "characteristic determinant")
    defect = [[-dot(row, col)-int(i == j) for j, col in enumerate(zip(*D))]
              for i, row in enumerate(Ginv)]
    check(any(map(any, defect)), "nonzero Jordan defect")
    check(all(dot(r, c) == 0 for r in defect for c in zip(*defect)), "nilpotence")
    print("PASS  Repeated light roots control. M^2-I is nonzero and squares to zero.")


def main():
    flux, bulk, b, value = example(X)
    check(flux == (13, 19, -1) and bulk == (4, 8, 4, -8, -4), "full rank")
    reflected = (X[0], tuple(-a for a in X[1]), X[2], X[3])
    _, reverse, _, reverse_value = example(reflected)
    check(reverse == tuple(-x for x in bulk) and reverse_value == -value != 0, "parity")
    _, lower, shift3, _ = example(((0,)*5,)+X[1:])
    check(not any(lower) and shift3 == b and any(b), "rank-three momentum shift")
    check(not any(example(((0,)*5,)*4)[2]), "zero gradients")
    print("PASS  Five coupled fields. Flux (13, 19, -1), 1000 symbol coefficients.")
    print("PASS  Closed form has zero force. Active force (4, 8, 4, -8, -4) flips under reflection.")
    print("PASS  Rank three retains momentum shift and loses force. Zero gradients are regular.")
    controls()


if __name__ == "__main__":
    main()
