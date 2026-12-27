"""R243. Twist, marked trees and finite-mass phase space.
Standard library only. Fractions throughout the algebraic checks.
Numerical quadrature is a convergence diagnostic.
"""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import sqrt, pi, cos, fsum, log
from functools import lru_cache


def coefficients(a, T, A, lam):
    H, B = a+T, 1-lam+lam*A
    # Two rod labels 0,1 and two signals 2,3.
    blocks = [(T*lam, (1/H, 1/H, 0, 0)),
              (T*(1-lam), (1/H, 1/H, 1/(B*T), 1/(B*T))),
              (T*lam*A, (0, 0, 1/(B*T), 1/(B*T)))]
    d, e = {}, {}
    for i, j in product(range(4), repeat=2):
        d[i, j] = sum(t*c[i]*c[j] for t, c in blocks)
        for k in range(4):
            e[i, j, k] = sum(t*c[i]*c[j]*c[k] for t, c in blocks)
    dual = {(i, j, k): (v if i >= 2 else 2*d[i, j]*d[i, k]-v)
            for (i, j, k), v in e.items()}
    return H, B, blocks, d, dual


# Series in t through degree 6. Reconstruct the implicit solution of
# the cell action before comparing with the proposed dual vertices.
def add(*args):
    return tuple(sum(k) for k in zip(*args))


def mul(x, y):
    return tuple(sum(x[j]*y[i-j] for j in range(i+1)) for i in range(7))


def sc(a, x):
    return tuple(a*c for c in x)


def sq(x):
    return mul(x, x)


def rootinv(x):
    # (1 + u)^(-1/2) with u starting at degree 2.
    u = add(x, sc(-1, one))
    assert u[0] == u[1] == 0
    return add(one, sc(F(-1, 2), u), sc(F(3, 8), sq(u)),
               sc(F(-5, 16), mul(sq(u), u)))


one = (1, 0, 0, 0, 0, 0, 0)
t = (0, 1, 0, 0, 0, 0, 0)


def dual_check(a, configs, seed):
    H, B, blocks, d, dual = configs
    R = [F((7*seed+11*j) % 17-8, 7) for j in range(4)]
    D = [F((3*seed+9*j) % 19-9, 9) for j in range(4)]
    # t R and -t D solve the linear rod equations.
    ru = [sc(x, t) for x in R]
    rv = [sc(-x if i < 2 else x, t) for i, x in enumerate(D)]

    def dot(c, u, v):
        return add(*(sc(k, mul(x, y)) for k, x, y in zip(c, u, v)))

    def evaluate(U, V):
        # Exact canonical term + the first-order source. pu,pv are
        # derivatives with respect to U_i and V_i of the two rods.
        act = add(*(add(sc(2*a/H, mul(U[i], V[i])),
                        sc(2*D[i], mul(t, U[i])),
                        sc(-2*R[i], mul(t, V[i]))) for i in range(2)))
        pu = [add(sc(2*a/H, V[i]), sc(2*D[i], t)) for i in range(2)]
        pv = [add(sc(2*a/H, U[i]), sc(-2*R[i], t)) for i in range(2)]
        for tau, c in blocks:
            x, y, z = dot(c, U, U), dot(c, V, V), dot(c, U, V)
            w = add(one, sc(-2, z))
            det = add(sq(w), sc(-4, mul(x, y)))
            inv = rootinv(det)
            act = add(act, sc(tau, add(one, sc(-1, mul(det, inv)))))
            for i in range(2):
                O = sc(2*tau*c[i], inv)
                pu[i] = add(pu[i], mul(O, add(mul(w, V[i]), sc(2, mul(y, U[i])))))
                pv[i] = add(pv[i], mul(O, add(mul(w, U[i]), sc(2, mul(x, V[i])))))
        return act, pu, pv

    for _ in range(2):
        _, pu, pv = evaluate(ru, rv)
        # Newton iteration with the *quadratic* inverse.
        for i in range(2):
            ru[i] = add(ru[i], sc(F(-1, 2), pv[i]))
            rv[i] = add(rv[i], sc(F(-1, 2), pu[i]))
    val, pu, pv = evaluate(ru, rv)
    assert all(not any(v) for v in pu+pv)
    c2 = 2*sum(x*y for x, y in zip(R, D))
    c4 = 2*sum(c*R[i]**2*D[j]**2 for (i, j), c in d.items())
    c6 = 4*sum(c*R[i]*D[i]*R[j]**2*D[k]**2 for (i, j, k), c in dual.items())
    assert val == (0, 0, c2, 0, c4, 0, c6)
    return c6


# A direct differentiation of the dual action with labelled slots.
@lru_cache(None)
def assignments(labels):
    n = len(labels)
    good = []
    for p in permutations(range(n)):
        l = [labels[k] for k in p]
        if any(l[j] != l[j+1] for j in range(0, n, 2)):
            continue
        good.append((tuple(l[::2]), p))
    return good


def vertex(legs, d, e):
    lab, k = zip(*legs)
    value = 0
    for labels, perm in assignments(lab):
        p, q, r, l = perm[-4:]
        out = k[p][0]*k[q][0]*k[r][1]*k[l][1]
        if len(legs) == 4:
            value += 2*d[labels]*out
        else:
            v, w = perm[:2]
            value += 4*e[labels]*out*k[v][0]*k[w][1]
    return value


def direct(legs, d, e, mass2):
    ans = vertex(legs, d, e)
    terms = []
    for ab in combinations(range(1, 6), 2):
        ids = (0,) + ab
        first = [legs[j] for j in ids]
        second = [legs[j] for j in range(6) if j not in ids]
        u, v = [sum(p[k] for i, p in first) for k in range(2)]
        term = 0
        for label in range(4):
            left = vertex(first+[(label, (-u, -v))], d, e)
            right = vertex(second+[(label, (u, v))], d, e)
            if (1 in ids and label < 2) or (1 not in ids and label >= 2):
                den = 4*u*v - (mass2 if label < 2 else 0)
                if 1 in ids:
                    assert den > 0 and left == 0
                else:
                    assert den < 0
                term += left*right/den
            else:
                assert left*right == 0
        terms.append(term)
    return ans, sum(terms)


def check_tree(params, j, k, h, p, q, x, y):
    # Outgoing components are specified first. Signals then exactly
    # conserve momentum. h=M^2/4 and p,q are the two leading sums.
    a, T, A, lam = params
    H, B, blocks, d, dual = coefficients(*params)
    b = lam*A/B
    U = [x*p, (1-x)*p, h/(q*y), h/(q*(1-y))]
    V = [h/u for u in U]
    P, Q = sum(U), sum(V)
    s = 4*P*Q
    delta = 4*h/s
    z = [j, j, k, k]
    legs = [(3, (P, 0)), (3, (0, Q))]+[(z[i], (-U[i], -V[i])) for i in range(4)]
    assert all((U[i]*Q > V[i]*P) == (i < 2) for i in range(4))
    contact, exchange = direct(legs, d, dual, 4*h)
    N = angular(x, y, delta, j == k)
    w = s**3*N/(4*H**2)
    assert contact == w*(1-b)
    assert exchange == -w*(1-b)**2
    assert contact+exchange == w*b*(1-b)
    # Jacobian and branch from independently chosen momenta.
    J = 1-h*h/(p*p*q*q*x*(1-x)*y*(1-y))
    disc = (1-delta/(x*(1-x))-delta/(y*(1-y)))**2-4*delta**2/(x*(1-x)*y*(1-y))
    assert J > 0 and (J*p*q)**2 == (P*Q)**2*disc
    if j != k:
        assert 1 < angular(x, y, delta, True)/N < 3


def angular(x, y, delta, same):
    a, b = x*(1-x), y*(1-y)
    u, v = delta/a, delta/b
    base = a*b*(1-2*(u+v)+u*u+v*v)
    return base + (u*v*(1-2*a)*(1-2*b) if same else 0)


def momenta_checks():
    n = c = 0
    for k in range(1, 21):
        a, T, A = F(k, 4), F((k % 5)+1, 2), F((k % 7)+1, 3)
        lam = F(k % 6, 5)
        dual_check(a, coefficients(a, T, A, lam), k)
        n += 1
    print(n, "exact series eliminations with stationary equations through degree five and action through degree six.")
    for lam, A, h, j, k, x, y in product(
            [F(0), F(2, 7), F(1, 2), F(4, 5), F(1)], [F(1, 3), F(5, 2)],
            [F(1, 200), F(1, 1600)], range(2), range(2),
            [F(1, 7), F(1, 2)], [F(2, 9), F(3, 5)]):
        check_tree((F(2, 5), F(9, 8), A, lam), j, k, h, F(5, 4), F(7, 4), x, y)
        c += 1
    print(c, "rational on-shell contact, ten-partition and phase Jacobian checks.")

def support_checks():
    # Do both outgoing pairs have the assigned signs in the COM?
    # Test the derived one-dimensional boundary against direct momenta.
    count = 0
    for i, j, k in product(range(1, 20), range(1, 20), range(1, 20)):
        m, x, y = i/82.3, j/39, k/39
        a, b = sorted((x*(1-x), y*(1-y)))
        u, v = m*m/a, m*m/b
        test = False
        if sqrt(u)+sqrt(v)<1:
            r = (1+u-v+sqrt((1-u-v)**2-4*u*v))/2
            t = r+v-u
            test = min(min(x, y)*r, max(x, y)*t)>m
        analytic = b > m and a*(1-v)>m*(1-m)
        assert test == analytic
        count += 1
    print(count, "comparisons of COM cuts against reconstructed momenta.")


@lru_cache(None)
def gauss(n):
    # Gauss-Legendre nodes and weights on the unit interval.
    ans = []
    for i in range(1, n+1):
        t = cos(pi*(i-0.25)/(n+0.5))
        for _ in range(16):
            f, g = 1., t
            for j in range(2, n+1):
                f, g = g, ((2*j-1)*t*g-(j-1)*f)/j
            gp = n*(t*g-f)/(t*t-1)
            s = t-g/gp
            if abs(s-t)<2.e-15:
                break
            t = s
        ans.append(((1+t)/2, 1/((1-t*t)*gp*gp)))
    assert abs(fsum(w for _, w in ans)-1) < 1e-13
    return ans


def integrals(m, n):
    # m = M/sqrt(s), not delta. Integrate over the full sign cut.
    # Integrate the difference directly to retain small contrasts.
    delta = m*m
    def low(a):
        return 2*a/(1+sqrt(1-4*a))
    ymin = low(m)
    aa = []
    diff = []
    for v, w in gauss(n):
        y = ymin+v*(.5-ymin)
        b = y*(1-y)
        q = delta/b
        xmin = low(m*(1-m)/(1-q))
        for u, p in gauss(n):
            x = xmin+u*(y-xmin)
            a = x*(1-x)
            r = delta/a
            c = angular(x, y, delta, False)
            d = r*q*(1-2*a)*(1-2*b)
            J = sqrt((1-q-r)**2-4*q*r)
            f = 8*w*p*(y-xmin)*(.5-ymin)/(a*b*J)
            aa.append(c*c*f)
            diff.append(d*(2*c+d)*f)
    return fsum(aa), fsum(diff)


def phase_checks():
    print("M/sqrt(s)     Pdiff/P0       Psame/Pdiff    (1-Pdiff/P0)/delta")
    for m in [.2499, .24, .20, .10, .05, .01, .003, .001]:
        c, d = integrals(m, 144)
        cb, db = integrals(m, 88)
        assert abs(c-cb)<1e-10 and abs(d-db)<1e-10
        assert 1 < (c+d)/c < 9
        print("%9.4f   %12.8f    %12.8f    %10.5f"%(m,36*c,1+d/c,(1-36*c)/m**2))
    assert abs((1-36*c)/m**2-48)<.15
    # The first correction in the contrast uses log(1/delta)-2.
    r = d/(2*m**4*(log(1/m**2)-2)**2)
    print("Smallest sampled mass, contrast integral / log approximation %.5f"%r)
    assert .97 < r < 1.03
    # Central differential ratio at a prescribed finite mass.
    delta = F(1, 32)
    z = F(1, 2)
    ratio = (angular(z, z, delta, True)/angular(z, z, delta, False))**2
    assert ratio == F(19, 17)**2
    print("Central differential ratio for M^2/s=1/32:", ratio)


if __name__ == "__main__":
    momenta_checks()
    support_checks()
    phase_checks()
