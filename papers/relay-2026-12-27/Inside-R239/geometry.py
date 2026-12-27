"""R239. Exact local component checks. Run python -B geometry.py with SymPy."""
from itertools import product
import sympy as s


def zero(value):
    value = s.simplify(value)
    if value != 0:
        raise AssertionError(value)


def tensors(chart, metric):
    """Diagonal chart. R^a_bcd is the a component of R(d_c,d_d)d_b."""
    n = range(len(chart))
    assert metric.is_diagonal()
    gamma = {}
    for a, b, c in product(n, repeat=3):
        gamma[a,b,c] = s.simplify(
            (metric[a,c].diff(chart[b]) + metric[a,b].diff(chart[c])
             - metric[b,c].diff(chart[a])) / (2 * metric[a,a]))
    R = {}
    for a, b, c, d in product(n, repeat=4):
        R[a,b,c,d] = s.expand(
            gamma[a,d,b].diff(chart[c]) - gamma[a,c,b].diff(chart[d])
            + sum(gamma[a,c,j] * gamma[j,d,b] - gamma[a,d,j] * gamma[j,c,b]
                  for j in n))
    return gamma, R


def main():
    print("SymPy", s.__version__, "exact local identities")
    t, B = s.symbols("t B", positive=True)
    z, x, w, y, a, b, e = s.symbols("z x w y a b e", real=True)
    tt = (t, z, x, w)
    sigma = s.Function("sigma")(t, z)
    m = s.exp(2*sigma)
    g = s.diag(m, -m, -t, -t)
    G, R = tensors(tt, g)
    four, three = range(4), range(3)
    Ric = s.Matrix(4, 4, lambda i, j: sum(R[k,i,k,j] for k in four))
    zero(g.det() + t**2 * m**2)
    print("Spacetime metric -> connection -> full Riemann -> contraction")

    # Coordinates on the three-dimensional image, in a nonsingular chart.
    # Allow nonconstant positive angular speed factors on each circle.
    f = s.Function("f", positive=True)
    h = s.Function("h", positive=True)
    image = (y, a, b)
    H = s.diag(B, s.exp(-y)*f(a)**2, s.exp(-y)*h(b)**2)
    C, K = tensors(image, H)
    for i, j, k, l in product(three, repeat=4):
        expect = -(s.KroneckerDelta(i,k)*H[l,j]
                   - s.KroneckerDelta(i,l)*H[k,j])/(4*B)
        zero(K[i,j,k,l] - expect)
    for i, j in product(three, (1, 2)):
        zero(K[i,0,0,j] - s.KroneckerDelta(i,j)/4)
        zero(C[i,0,j] + s.KroneckerDelta(i,j)/2)
    print("Induced metric: all 81 Riemann entries at sectional curvature -1/(4B)")
    print("Intrinsic R(d_y,d_i)d_y = d_i/4 for both angular coordinates")

    p = s.Function("p")(t-z)
    q = s.Function("q")(t+z)
    u = s.Matrix([s.log(t), p, q])
    J = u.jacobian(tt)
    pull = dict(zip(image, u))
    dp, dq = p.diff(t), q.diff(t)
    P, Q = f(p)**2 * dp**2, h(q)**2 * dq**2
    A = e + B/2 - s.Rational(1,4)
    # Differentiate the two first derivatives of sigma. Verify common mixed
    # derivative before replacing any of its jets in the tensor components.
    st, sz = A/t + P + Q, -P + Q
    zero(st.diff(z) - sz.diff(t))
    jets = {sigma.diff(t): st, sigma.diff(z): sz,
            sigma.diff(t, 2): st.diff(t), sigma.diff(z, 2): sz.diff(z),
            sigma.diff(t,z): st.diff(z)}
    dt = s.Matrix([1, 0, 0, 0])
    du, dv = s.Matrix([1,-1,0,0]), s.Matrix([1,1,0,0])
    rhs = J.T * H.subs(pull) * J + 2*e * dt * dt.T/t**2
    expected = (B+2*e)*dt*dt.T/t**2 + (P*du*du.T + Q*dv*dv.T)/t
    for i, j in product(four, repeat=2):
        zero(rhs[i,j] - expected[i,j])
        zero(Ric[i,j].xreplace(jets) - rhs[i,j])
    print("Mixed derivatives of sigma agree")
    print("All 16 Ricci entries equal the matter pullback plus 2e dt^2/t^2")
    print("Rtt=(B+2e)/t^2+(P+Q)/t  Rtz=(Q-P)/t  Rzz=(P+Q)/t")
    print("All entries with a transverse index vanish")
    # Recover the un-reversed tensor and check its conservation directly
    # even before inserting the sigma profile in the connection.
    stress = rhs - g*s.trace(g.inv()*rhs)/2
    for nu in four:
        divergence = sum((stress[i,nu].diff(tt[i]) - sum(
            G[k,i,i]*stress[k,nu] + G[k,i,nu]*stress[i,k]
            for k in four))/g[i,i] for i in four)
        zero(divergence)
    print("Matter tensor: all four covariant divergences vanish for arbitrary sigma")

    # The scalar wave operator is calculated from the spacetime connection.
    # Gram is the coefficient of the covariant Hessian of a general map F.
    gram = s.simplify(t**2 * m * J * g.inv() * J.T)
    box = []
    for i in three:
        box.append(s.simplify(t**2 * m * sum(
            (u[i].diff(tt[j], 2) - sum(G[k,j,j] * J[i,k] for k in four))
            / g[j,j] for j in four)))
    for i in three:
        residual = box[i] + sum(C[i,j,k].subs(pull)*gram[j,k]
                                for j,k in product(three, repeat=2))
        zero(residual)
    print("Wave-map residuals vanish in all three target coordinates")
    zero(box[0])
    print("An independent free log(t) scalar has zero wave residual")

    Y, U, V = s.symbols("F_y F_plus F_minus")
    c, r, l, n, d, k = s.symbols("Dyy Dyp Dym Dpm Dpp Dmm")
    Hess = s.Matrix([[c,r,l], [r,d,n], [l,n,k]])
    residual = sum(Hess[i,j]*gram[i,j] for i,j in product(three, repeat=2))
    residual += s.Matrix(box).dot(s.Matrix([Y,U,V]))
    X, Z = s.symbols("X Z")
    poly = s.Poly(s.expand(residual.xreplace({dp:X/t, dq:Z/t})), X, Z)
    zero(poly.as_expr() - (c + (U+2*r)*X + (V+2*l)*Z + 4*n*X*Z))
    forced, = s.solve(poly.coeffs(), (c,r,l,n), dict=True)
    assert forced == {c:0, r:-U/2, l:-V/2, n:0}
    print("General map jet with X=t p', Z=t q':", poly.as_expr())
    print("Every profile forces Dyy=0, Dyp=-F_plus/2, Dym=-F_minus/2, Dpm=0")

    # Constant linear combinations of five ambient vectors. The last two
    # stand for the unrestricted diagonal angular second derivatives.
    # They need not be tangent or independent.
    basis = (Y,U,V,d,k)
    second = Hess.subs(forced)
    def nabla(i, expression):
        assert not expression.has(d,k)
        return sum(expression.diff(basis[j])*second[i,j] for j in three)
    for i in (1,2):
        zero(nabla(0,second[i,0]) - nabla(i,second[0,0]) - basis[i]/4)
    # Build metric derivatives by compatibility, without supplying a warp.
    gram5 = s.Matrix(5,5,lambda i,j: s.Symbol(f"h{min(i,j)}{max(i,j)}"))
    def pair(expr, b_index):
        return sum(expr.diff(v)*gram5[j,b_index] for j,v in enumerate(basis))
    dh = [s.Matrix(3,3,lambda i,j: pair(second[r0,i],j)+pair(second[r0,j],i))
          for r0 in three]
    def derivative(index, expr):
        return sum(expr.diff(gram5[i,j])*dh[index][i,j] for i in three
                   for j in range(i,3))
    # Compute d_y d_i h_yy - d_i d_y h_yy.
    mixed = [derivative(0,dh[i][0,0])-derivative(i,dh[0][0,0]) for i in (1,2)]
    perpendicular, = s.solve(mixed,(gram5[0,1],gram5[0,2]),dict=True)
    assert perpendicular == {gram5[0,1]:0,gram5[0,2]:0}
    # Once h_y2 vanishes identically, its first angular derivative vanishes.
    orthogonal, = s.solve(dh[1][0,2],gram5[1,2],dict=True)
    assert orthogonal == {gram5[1,2]:0}
    for i in three:
        zero(dh[i][0,0].subs(perpendicular))
    for i in (1,2):
        zero(dh[0][i,i] + gram5[i,i])
        zero(dh[3-i][i,i])
    print("Ambient R(F_y,F_i)F_y=F_i/4 from the forced covariant derivatives")
    print("Metric transport: constant h_yy, off-diagonal zero, d_y h_ii=-h_ii")
    print("Each angular diagonal is independent of the other angle")

    # Proper-time derivative along z,x,w constant. Such curves generally
    # have acceleration, even when all the wave equations hold.
    speed = s.exp(-sigma)
    def proper(F):
        return speed * F.diff(t)
    zero(g[0,0]*speed**2 - 1)
    zero(G[1,0,0]*speed**2 - sigma.diff(z)*s.exp(-2*sigma))
    zero(proper(t**A * speed).xreplace(jets)
         + t**A * (f(p)**2*proper(p)**2 + h(q)**2*proper(q)**2))
    print("Comoving d(t^A dt/dtau)/dtau = -t^A (f^2 pdot^2 + h^2 qdot^2)")
    print("Comoving acceleration a^z = exp(-2 sigma) sigma_z")

    # Extension to moving observers. The t equation uses the t component
    # of covariant acceleration, not the coordinate second derivative.
    vt,vz,vx,vw,beta,at = s.symbols("vt vz vx vw beta at", real=True)
    vel = (vt,vz,vx,vw)
    tdd = at - sum(G[0,i,j]*vel[i]*vel[j] for i,j in product(four,repeat=2))
    wave = P*(vt-vz)**2 + Q*(vt+vz)**2
    transverse = (vx**2+vw**2)/(2*m)
    # d(t^beta vt)/dtau divided by t^beta
    scaled = beta*vt**2/t + tdd.xreplace(jets)
    extra = (A-beta)*vt**2/t + A*vz**2/t + transverse
    zero(scaled - (at-wave-extra))
    zero(extra.subs(beta,A) - (A*vz**2/t+transverse))
    zero(extra.subs(beta,2*A) - (-A*(vt**2-vz**2)/t+transverse))
    # A unit timelike tangent has vt^2-vz^2 = (1+t(vx^2+vw^2))/m > 0.
    print("Moving observer identity, v=dx/dtau, a^t=covariant acceleration")
    print("t^(-beta) d(t^beta vt)/dtau = a^t - sum f_i^2 theta_dot_i^2 - extra")
    print("extra=((A-beta)vt^2 + A vz^2)/t + exp(-2 sigma)(vx^2+vw^2)/2")
    print("beta=min(A,2A) gives nonnegative extra for every timelike tangent")
    print("Thus the same cost holds with exponent beta for timelike geodesics")
    # The exponent is maximal among monomial weights giving this universal
    # local inequality. At vx=vw=0 let s0=(vz/vt)^2 vary over [0,1).
    s0 = s.Symbol("s0", nonnegative=True)
    factor = s.cancel(t*extra.subs({vx:0,vw:0,vz:vt*s.sqrt(s0)})/vt**2)
    zero(factor - (A*(1+s0)-beta))
    zero(factor.subs(s0,0) - (A-beta))
    zero(s.limit(factor,s0,1,dir="-") - (2*A-beta))
    print("Sharp monomial power from longitudinal rest and near-null tangents")
    # Pointwise square and optimization for integrated Cauchy-Schwarz.
    R0, I = s.symbols("R0 I", positive=True)
    v1,v2,la,lb,L1,L2,drop = s.symbols("v1 v2 la lb L1 L2 drop")
    zero(R0*(v1**2+v2**2) - 2*(v1*la+v2*lb) + (la**2+lb**2)/R0
         - ((R0*v1-la)**2 + (R0*v2-lb)**2)/R0)
    bound = drop - 2*(L1*la+L2*lb) + I*(la**2+lb**2)
    zero(I*bound.subs({la:L1/I,lb:L2/I}) - (I*drop-L1**2-L2**2))
    print("Weighted square optimization: I drop >= L1^2 + L2^2")
    print("L_i = signed integral of f_i dtheta_i, one turn gives 2 pi f_i for constant f_i")


if __name__ == "__main__":
    main()
