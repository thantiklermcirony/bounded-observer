"""Direct metric variation of the local action density in four dimensions.

Differentiate with respect to the independent coordinate derivatives of the
covariant metric and use the ordinary Euler operator. Shared polynomial
arithmetic and sample metric from law.py. Standard library only.
"""
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod
from law import Jet, I, Q, M, pairs, sign, sg, det, evolve, curvature

two = list(combinations(I, 2))
jets = [()] + [(a,) for a in I] + pairs
polys = [a for d in (1, 2, 3) for a in combinations_with_replacement(I, d)]


def mul(A, B):
    """Matrix product, truncated after quadratic terms."""
    return [[sum(x*y for x, y in zip(row, col)).cut(2) for col in zip(*B)]
            for row in A]


def dot(A, B):
    return sum(x*y for row, col in zip(A, B) for x, y in zip(row, col)).cut(2)


def all_lower(g):
    """The six by six matrix of R_abcd and the raised connection."""
    assert all(g[i][j].val == sign[i]*(i == j) for i, j in pairs)
    # Rebuild the inverse and determinant factors through order two.
    eta = M(lambda i, j: Jet(sign[i]*(i == j)))
    e = M(lambda i, j: (g[i][j]-eta[i][j]).cut(2))
    f = mul(mul(eta, e), eta)
    t = mul(mul(f, e), eta)
    u = M(lambda i, j: eta[i][j]-f[i][j]+t[i][j])
    assert mul(g, u) == M(lambda i, j: Jet(int(i == j)))
    d = (-det(g)-1).cut(2)
    vol = (1+d*Q(1, 2)-d*d*Q(1, 8)).cut(2)
    invvol = (1-d*Q(1, 2)+d*d*Q(3, 8)).cut(2)
    ch = {(a,b,c): (g[a][b].d(c)+g[a][c].d(b)-g[b][c].d(a)).cut(2)*Q(1, 2)
          for a,b,c in product(I, repeat=3)}
    ga = {(a,b,c): sum(u[a][k]*ch[k,b,c] for k in I).cut(2)
          for a,b,c in product(I, repeat=3)}

    def riem(a,b,c,d):
        direct = (g[a][d].d(b).d(c)+g[b][c].d(a).d(d)
                  -g[a][c].d(b).d(d)-g[b][d].d(a).d(c))*Q(1, 2)
        return (direct+sum(ch[l,a,d]*ga[l,b,c]-ch[l,a,c]*ga[l,b,d]
                           for l in I)).cut(2)

    Y = [[riem(a,b,c,d) for c,d in two] for a,b in two]
    assert Y == list(map(list, zip(*Y)))
    return u, vol, invvol, ga, Y


def density(g):
    """Invariant jets and raw density derivatives for I = R, P, G, Q."""
    u, vol, invvol, ga, Y = all_lower(g)
    D = [[(u[a][c]*u[b][d]-u[a][d]*u[b][c]).cut(2)
          for c,d in two] for a,b in two]
    J = [[Jet(sg((a,b,c,d)) if len({a,b,c,d}) == 4 else 0)
          for c,d in two] for a,b in two]
    DY, JY = mul(D,Y), mul(J,Y)
    YDY, YJY = mul(Y,DY), mul(Y,JY)
    DYD, DYJ = mul(DY,D), mul(DY,J)

    def ricci(w):
        z = M(lambda i,j: Jet())
        for (a,b), row in zip(two, Y):
            for (c,d), y in zip(two, row):
                z[b][d] += w[a][c]*y
                z[b][c] -= w[a][d]*y
                z[a][d] -= w[b][c]*y
                z[a][c] += w[b][d]*y
        return M(lambda i,j: z[i][j].cut(2))

    ric = ricci(u)
    high, low = mul(mul(u, ric), u), mul(mul(ric, u), ric)
    R = 2*dot(D, Y)
    P = (4*invvol*dot(J, YDY)).cut(2)
    K = 4*dot(D, YDY)
    S = dot(ric, high)
    G = (K-4*S+R*R).cut(2)

    # Derivatives at fixed inverse metric with respect to the all-lower
    # curvature, for symmetric changes of its two antisymmetric index pairs.
    def change(y, z):
        a,b = two[y]
        c,d = two[z]
        dr = 2*D[y][z]
        dp = (8*invvol*DYJ[y][z]).cut(2)
        dk = 8*DYD[y][z]
        ds = 2*(u[a][c]*high[b][d]-u[a][d]*high[b][c]
                -u[b][c]*high[a][d]+u[b][d]*high[a][c]).cut(2)
        return tuple((vol*x).cut(2) for x in (dr, dp, dk-4*ds+2*R*dr, ds))

    partial = {(y,z): change(y,z) for y,z in product(range(6), repeat=2)}

    def raw(i,j,m):
        """Treat the unordered derivative m of one symmetric entry as a variable."""
        def h(a,b,*k):
            return int(((a,b) == (i,j) or (a,b) == (j,i)) and tuple(sorted(k)) == m)
        result = [Jet() for n in I]
        if not m:
            # Only the order-zero value of this derivative survives.
            du = M(lambda a,b: Jet(-sign[a]*sign[b]*h(a,b)))
            dv = Q(sign[i]*(i == j), 2)
            dD = [[(du[a][c]*u[b][d]+u[a][c]*du[b][d]
                    -du[a][d]*u[b][c]-u[a][d]*du[b][c])
                   for c,d in two] for a,b in two]
            dr = 2*dot(dD,Y).val
            dp = 4*dot(dD,YJY).val-P.val*dv
            dk = 8*dot(dD,YDY).val
            ds = 2*(dot(du,low)+dot(ricci(du),high)).val
            result = [Jet(x) for x in (dr, dp, dk-4*ds+2*R.val*dr, ds)]
        if len(m) == 1:
            dc = {(a,b,c): Q(h(a,b,c)+h(a,c,b)-h(b,c,a), 2)
                  for a,b,c in product(I, repeat=3)}

        for (y,z), coeff in partial.items():
            a,b = two[y]
            c,d = two[z]
            if len(m) == 2:
                v = Q(h(a,d,b,c)+h(b,c,a,d)-h(a,c,b,d)-h(b,d,a,c), 2)
            elif len(m) == 1:
                v = sum(dc[l,a,d]*ga[l,b,c]+dc[l,b,c]*ga[l,a,d]
                        -dc[l,a,c]*ga[l,b,d]-dc[l,b,d]*ga[l,a,c] for l in I).cut(1)
            else:
                v = -sum(ga[k,a,d].val*ga[l,b,c].val-ga[k,a,c].val*ga[l,b,d].val
                         for k,l in ([(i,j),(j,i)] if i != j else [(i,j)]))
            if v:
                for n in I:
                    result[n] += coeff[n]*v
        return tuple(x.cut(len(m)) for x in result)

    return (R,P,G,S), raw


def multi_factor(m):
    return prod(factorial(m.count(a)) for a in I)


def verify(label, bundle):
    from response import invariants, basis, operators
    g = bundle[0]
    inv, raw = density(g)
    # A third, elementary contraction at the frame origin. All four
    # indices are ordered, so there is no multiplicity factor.
    k = sum(sign[a]*sign[b]*sign[c]*sign[d]*bundle[3][a,b,c,d].val**2
            for a,b,c,d in product(I, repeat=4))
    assert k == inv[2].val + 4*inv[3].val - inv[0].val**2, (label, k)
    assert inv == tuple(invariants(bundle)), label
    print(label, "R P G Q K", *(x.val for x in inv), k)
    target = basis(bundle)
    operators_here = operators(bundle)
    weights = {(a,m): W(Jet({m:1})) for a,W in enumerate(operators_here) for m in jets}
    deltas = [x-x.val for x in inv]
    gradient = {}
    for t in polys:
        gradient[t] = {}
        for a in set(t):
            m = list(t)
            m.remove(a)
            gradient[t][a] = prod((deltas[b] for b in m), start=Jet(1))*Q(1,multi_factor(m))

    for i,j in pairs:
        coeff = {m: raw(i,j,m) for m in jets}
        factor = -sign[i]*sign[j]*(1 if i == j else 2)
        dv = Q(sign[i]*(i == j), 2)

        def euler(value, grad):
            """Coefficient of the covariant variation, converted to E_ij."""
            s = value*dv
            for m in jets:
                s += (-1)**len(m)*multi_factor(m)*sum(
                    (z*coeff[m][a]).get(m,0) for a,z in grad.items())
            return s/factor

        for t in polys:
            val = inv[t[0]].val if len(t) == 1 else Q(0)
            got = euler(val, gradient[t])
            assert got == target[t][i][j], (label, i, j, t, got, target[t][i][j])
        for (a,m), expected in weights.items():
            z = Jet({m:1})
            val = z.val*inv[a].val
            got = euler(val, {a:z})-z.val*target[a,][i][j]
            assert got == expected[i][j], (label, i, j, a, m, got, expected[i][j])
    print("10 rows x 34 action terms exact, including zero bulk variation of P and G.")
    print("10 rows x 4 weights x 15 scalar monomials exact.")


def synthetic():
    # This dense jet need not satisfy the Einstein or matter equations.
    # Perturb all ten metric components, including lapse and shift.
    g = M(lambda i,j: Jet(sign[i]*(i == j)))
    for k,(i,j) in enumerate(pairs):
        l = 0
        for order in range(1,5):
            for m in combinations_with_replacement(I,order):
                l += 1
                x = (11*(l+7)**2+13*k*l+5*k*k+17*k+3*l**3) % 31 - 15
                g[i][j] += Jet({m:x})
        g[j][i] = g[i][j]
    return (g,)+curvature(g)


if __name__ == "__main__":
    from patch import event
    for node in I:
        sample = event(node)
        if node == 0:
            assert sample[0] == evolve()[0]
        verify(f"Node {node}", sample)
    verify("Synthetic", synthetic())
