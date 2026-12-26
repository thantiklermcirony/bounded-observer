"""R226. Exact rational samples of curvature and complete wave operators.

Coordinates (u,v,theta,phi), signature +---. No conformal curvature or
conformal wave transformation formula is used to calculate the operators.
"""
from fractions import Fraction as Q
from itertools import product


D = range(4)
P = tuple(product(D, repeat=2))


def mul(x, y):
    """Product of value, first and second u derivative triples."""
    a, b, c = x
    d, e, f = y
    return a*d, b*d+a*e, c*d+2*b*e+a*f


def reciprocal(x):
    a, b, c = x
    return 1/a, -b/a**2, 2*b*b/a**3-c/a**2


def geometry(scale, radius2, sn, cs, strength):
    # strength=None gives H=0. A triple gives H=C(u) P(theta).
    s = scale[0]
    unit = (Q(1), Q(0), Q(0))
    angular = tuple(-x for x in mul(scale, radius2))
    sin2 = (sn**2, 2*sn*cs, 2*(cs**2-sn**2))
    g = dict.fromkeys(P, Q(0))
    dg = dict.fromkeys(product(D, repeat=3), Q(0))
    ddg = dict.fromkeys(product(D, repeat=4), Q(0))
    # P=-log(1+cos(theta)) plus a free constant absorbed by shifting v.
    # Choose the local constant so P=2 here, retaining exact rational jets.
    profile = (Q(2), sn/(1+cs), 1/(1+cs))
    coeff = mul(scale, strength or (Q(0),)*3)
    for i, j, f, b in [(0, 0, coeff, profile), (0, 1, scale, unit), (1, 0, scale, unit),
                       (2, 2, angular, unit), (3, 3, angular, sin2)]:
        g[i,j] = f[0]*b[0]
        dg[0,i,j], dg[2,i,j] = f[1]*b[0], f[0]*b[1]
        ddg[0,0,i,j], ddg[2,2,i,j] = f[2]*b[0], f[0]*b[2]
        ddg[0,2,i,j] = ddg[2,0,i,j] = f[1]*b[1]
    # The null block has inverse entries 0, 1/s, 1/s, -H/s.
    inv = {ij: 1/z if z else Q(0) for ij, z in g.items()}
    inv[0,0], inv[1,1] = Q(0), -g[0,0]/s**2
    assert all(sum(g[i,k]*inv[k,j] for k in D) == (i == j) for i,j in P)
    di = {(k,i,j): -sum(inv[i,m]*dg[k,m,n]*inv[n,j] for m,n in P)
          for k in D for i,j in P}

    def lower(d, a, i, j):
        return (dg[i,a,j]+dg[j,a,i]-dg[a,i,j])/2 if d is None else (
            ddg[d,i,a,j]+ddg[d,j,a,i]-ddg[d,a,i,j])/2

    gamma, deriv = {}, {}
    for r,i,j in product(D, repeat=3):
        gamma[r,i,j] = sum(inv[r,a]*lower(None,a,i,j) for a in D)
        for k in D:
            deriv[k,r,i,j] = sum(di[k,r,a]*lower(None,a,i,j)
                                 + inv[r,a]*lower(k,a,i,j) for a in D)

    def riemann(r, i, k, j):
        return deriv[k,r,j,i]-deriv[j,r,k,i] + sum(
            gamma[r,k,a]*gamma[a,j,i]-gamma[r,j,a]*gamma[a,k,i] for a in D)

    ric = {(i,j): sum(riemann(r,i,r,j) for r in D) for i,j in P}
    assert all(ric[i,j] == ric[j,i] for i,j in P)
    R = sum(inv[ij]*ric[ij] for ij in P)
    G = {ij: ric[ij]-R*g[ij]/2 for ij in P}
    assert all(isinstance(v, Q) for table in (gamma, deriv, G) for v in table.values())

    # Substitute phi=y/sqrt(s) into s^(3/2)(box + m^2 + (b-1/6)R)phi.
    # c and d are the first and second u derivatives of the inverse gain
    # divided by the inverse gain itself, so no square root is needed.
    c = -scale[1]/(2*s)
    d = 3*c**2-scale[2]/(2*s)
    principal = {ij: s*inv[ij] for ij in P}
    drift = tuple(-sum(principal[i,j]*gamma[k,i,j] for i,j in P) for k in D)
    first = tuple(drift[k]+2*c*principal[0,k] for k in D)

    # Scalar chi=u and wave map (theta,phi) into the unit sphere.
    assert drift[0]==0
    assert drift[2] - principal[3,3]*sn*cs == 0
    assert drift[3] + 2*principal[2,3]*cs/sn == 0
    if strength:
        kinetic = dict.fromkeys(P,Q(0))
        kinetic[0,0],kinetic[2,2],kinetic[3,3] = Q(1), Q(1), sn**2
        trace=sum(inv[ij]*kinetic[ij] for ij in P)
        delta={ij:G[ij]-kinetic[ij]+g[ij]*trace/2 for ij in P}
        assert all(d==0 for ij,d in delta.items() if ij!=(0,0))
        if s<=1:
            assert delta[0,0]==0
    def wave(m2, b):
        assert m2 > 0
        zero = d*principal[0,0]+c*drift[0]+s*(m2+(b-Q(1,6))*R)
        assert all(isinstance(v, Q) for v in (*principal.values(), *first, zero))
        return principal, first, zero

    return R, G, g, wave


def check(u, half_tan, matter=False):
    sn = 2*half_tan/(1+half_tan**2)
    cs = (1-half_tan**2)/(1+half_tan**2)
    u2 = (u**2, 2*u, Q(2))
    radius2 = mul(tuple(2*x for x in u2), reciprocal((8-u**2,-2*u,Q(-2))))
    strength = None
    if matter:
        den = reciprocal((8-u**2,-2*u,Q(-2)))
        ratio = tuple(48*z for z in mul(den,den))
        ratio = (ratio[0]+1,ratio[1],ratio[2])
        strength = tuple(2*z for z in mul(radius2,ratio))
    x = reciprocal(u2)
    R, G, _, wave = geometry((Q(1),0,0), radius2, sn, cs, strength)
    Rp, Gp, _, wp = geometry(x, radius2, sn, cs, strength)
    Rm, Gm, gm, wm = geometry((1+x[0],x[1],x[2]), radius2, sn, cs, strength)
    assert R == 1-8/u**2 and Rp == -8+u**2 and Rm == R/(1+x[0])
    assert Gp == G
    phi = 1 if matter else -48/(8-u**2)**2
    assert G[0,0] == phi+ (2*strength[0]/radius2[0] if matter else 0)
    assert G[0,1] == 1/radius2[0]
    assert G[3,3] == 0
    assert all(G[i,j]==0 for i,j in P if (i,j) not in {(0,0),(0,1),(1,0)})
    if matter:
        assert cs > Q(1,2) and phi>0
    diff = {ij: Gm[ij]-G[ij] for ij in P if Gm[ij] != G[ij]}
    assert diff == {(0,0): -6/(1+u**2)**2}
    # Gm + Lambda gm = kappa G would force Lambda=0, then kappa=1.
    assert Gm[2,2] == G[2,2] == 0 and gm[2,2] != 0
    assert Gm[0,1] == G[0,1] != 0
    for m2, b in [(1,0), (2,1)]:
        assert wave(m2,b) == wp(8*m2,b+m2) == wm(Q(8*m2,9),b+Q(m2,9))
        assert wave(m2,b)[2]+R/6 == m2+b*R
    return R, Rp, diff[0,0]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    points = [Q(9,8), Q(4,3), Q(3,2), Q(7,4), Q(15,8)]
    rows = []
    for u in points:
        row, = {check(u,t) for t in (Q(1,3), Q(1,2), Q(4,3))}
        for t in (Q(1,5), Q(1,3), Q(1,2)):
            assert check(u,t,True) == row
        rows.append(row)
        print(f"u={u}: R={row[0]}, R'={row[1]}, mixed delta G_uu={row[2]}")
    assert all(len({r[j] for r in rows}) == len(rows) for j in (0,1))
    assert rows[0][0] != rows[-1][0]  # determinant test for rows 1 and 2+R
    print("30 exact samples including wave map, free scalar and stress tensor, three metrics, two full wave operators. Checks passed.")
