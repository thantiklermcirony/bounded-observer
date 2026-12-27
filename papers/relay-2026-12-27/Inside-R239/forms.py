"""R239. Tensor, transport, clock and drift checks. Run python -B forms.py."""
from itertools import combinations, product
from math import expm1, log, sinh, sqrt
import sympy as s


def zero(x):
    remainder = s.simplify(x)
    if remainder != 0:
        raise AssertionError(remainder)


def equal(M, N):
    assert M.shape == N.shape
    for value in M - N:
        zero(value)


def stress(F, g):
    """Signature +---. Coupling constant squared left outside."""
    inv = g.inv()
    return -F * inv * F.T + g * s.trace(F.T * inv * F * inv)/4


t = s.Symbol("t", positive=True)
z, x, w = s.symbols("z x w", real=True)
chart = (t,z,x,w)
m = s.exp(2*s.Function("sigma")(t,z))
g = s.diag(m,-m,-t,-t)
vol = m*t
B, f, h = s.symbols("B f h", positive=True)
rate, e = s.symbols("lambda e", real=True)


def exterior(A):
    J = s.Matrix(A).jacobian(chart)
    return J.T - J


def maxwell():
    zero(vol**2 + g.det())
    P, Q = s.Function("p")(t-z), s.Function("q")(t+z)
    dt = s.Matrix([1,0,0,0])
    y = rate*s.log(t)
    zero((vol*y.diff(t)/m).diff(t))
    both = B*rate**2/t**2 * dt*dt.T
    scalar = B*rate**2/t**2 * dt*dt.T
    for direction, angle, coupling in ((1,P,f),(-1,Q,h)):
        F = exterior([0,0,angle,0])
        for i,j,k in combinations(range(4),3):
            zero(F[i,j].diff(chart[k]) + F[j,k].diff(chart[i])
                 + F[k,i].diff(chart[j]))
        density = vol*coupling**2 * g.inv() * F * g.inv()
        for j in range(4):
            zero(sum(density[i,j].diff(chart[i]) for i in range(4)))
        zero(s.trace(F.T*density))
        T = coupling**2 * stress(F,g)
        zero(s.trace(g.inv()*T))
        n = s.Matrix([1,-direction,0,0])
        equal(T, coupling**2 * angle.diff(t)**2 * n*n.T/t)
        both += T
        grad = s.Matrix([angle.diff(v) for v in chart])
        scalar += coupling**2 * s.exp(-y)*grad*grad.T
    equal(both.subs(rate,1), scalar.subs(rate,1))
    equal(both.subs(t,1), scalar.subs(t,1))
    # Independent longitudinal Ricci check using the component formula
    # established from the full metric in geometry.py.
    a = e + B*rate**2/2 - s.Rational(1,4)
    left, right = f**2 * P.diff(t)**2, h**2 * Q.diff(t)**2
    st, sz = a/t + left + right, -left + right
    zero(st.diff(z) - sz.diff(t))
    ric = s.zeros(4)
    ric[0,0] = -st.diff(t) + sz.diff(z) + st/t + 1/(2*t**2)
    ric[1,1] = st.diff(t) - sz.diff(z) + st/t
    ric[0,1] = ric[1,0] = sz/t
    equal(ric, both + 2*e*dt*dt.T/t**2)
    print("Both Maxwell waves: closure, divergence, null invariant and all stress entries")
    print("T_i=f_i^2 angle_i'^2/t d(t-/+z)^2, independent of clock rate")
    print("Free clock and Ricci match at every rate, A=e+B lambda^2/2-1/4")
    print("Scalar pullback agrees at lambda=1 or on the initial slice t=1")


def single_field():
    # Fold each local profile derivative into a real transverse vector.
    a = s.Matrix(s.symbols("a1 a2", real=True))
    b = s.Matrix(s.symbols("b1 b2", real=True))
    def field(a,b):
        F = s.zeros(4)
        F[0,2:] = (a+b).T
        F[1,2:] = (b-a).T
        return F-F.T
    O = s.zeros(2,1)
    cross = stress(field(a,b),g)-stress(field(a,O),g)-stress(field(O,b),g)
    C = a*b.T + b*a.T - a.dot(b)*s.eye(2)
    expected = s.zeros(4)
    expected[2:,2:] = -2*C/m
    equal(cross, expected)
    zero(s.trace(C.T*C) - 2*a.dot(a)*b.dot(b))
    print("One real field: transverse cross block = -2 exp(-2 sigma) C")
    print("C=ab^T+ba^T-(a.b)I, ||C||_F^2=2|a|^2|b|^2")
    # Stronger pointwise test: arbitrary real Maxwell two-form in a tetrad.
    eta = s.diag(1,-1,-1,-1)
    F = s.zeros(4)
    for i,j in combinations(range(4),2):
        F[i,j] = s.Symbol(f"F{i}{j}", real=True)
    mixed = eta * stress(F-F.T,eta)
    sq = mixed**2
    equal(sq.expand(), s.eye(4)*s.trace(sq).expand()/4)
    U,V = s.symbols("U V", positive=True)
    l,r = s.Matrix([1,-1,0,0]), s.Matrix([1,1,0,0])
    pair = eta * (U*l*l.T + V*r*r.T)
    equal(pair**2, s.diag(4*U*V,4*U*V,0,0))
    print("Any real Maxwell field: (T^a_b)^2 = I tr(T^2)/4 in an orthonormal frame")
    print("Two null streams instead give diag(4UV,4UV,0,0), impossible when UV>0")


def degree():
    # A fixed transverse polarization expands in coordinate wedges.
    # Compute inverse-metric minors for all basis wedges through d=6.
    count = 0
    for d in range(1,7):
        metric = s.diag(m,-m,*([-t**s.Rational(2,d)]*d))
        zero(metric.det() - (-1)**(d+1)*vol**2)
        inv = metric.inv()
        for p in range(d+1):
            for I in combinations(range(2,d+2),p):
                for i, sign in ((0,1),(1,-1)):
                    indices = (i,*I)
                    factor = vol*inv.extract(indices,indices).det()
                    zero(factor - sign*(-1)**p*t**(1-s.Rational(2*p,d)))
                    count += 1
    print(f"{count} inverse minors for d=1..6, all degrees and transverse basis wedges")
    d,p = s.symbols("d p", integer=True, positive=True)
    alpha = 1-2*p/d
    H = s.Function("H", positive=True)
    y = rate*s.log(t)
    weight = t**alpha * H(y)
    phase = s.Function("phase")(t-z)
    div = (weight*phase.diff(t)).diff(t) - (weight*phase.diff(z)).diff(z)
    zero(div - weight.diff(t)*phase.diff(t))
    Y = s.Symbol("Y", real=True)
    zero(t*weight.diff(t)/weight - alpha - rate*(H(Y).diff(Y)/H(Y)).subs(Y,y))
    l1,l2,al,u = s.symbols("l1 l2 alpha u")
    # Distinct rates and a common open range of y are required.
    matrix = s.Matrix([[1,l1],[1,l2]])
    zero(matrix.det()-(l2-l1))
    assert s.solve([al+l1*u, al+l2*u],(al,u),dict=True) == [{al:0,u:0}]
    zero(alpha.subs(d,2*p))
    print("Weight t^(1-2p/d) H(y), log derivative 1-2p/d + lambda H'/H")
    print("Two distinct rates on overlapping clock range force d=2p and H'=0")


def scalar():
    # A lifted angular coordinate. Work before imposing any time evolution.
    th, Y = s.Function("theta")(t,z), s.Function("Y")(t,z)
    weight = t*s.exp(-Y)
    div = ((weight*th.diff(t)).diff(t)-(weight*th.diff(z)).diff(z))/weight
    zero(div - (th.diff(t,2)-th.diff(z,2)+(1/t-Y.diff(t))*th.diff(t)
                + Y.diff(z)*th.diff(z)))
    a,b = s.symbols("slope curvature")
    for sign in (1,-1):
        data = {Y.diff(t):rate,Y.diff(z):0,th.diff(t):a,th.diff(z):-sign*a,
                th.diff(z,2):b,th.diff(t,z):-sign*b}
        acceleration, = s.solve(div,th.diff(t,2))
        second = acceleration.xreplace(data).subs(t,1)
        zero(second - b - (rate-1)*a)
        opposite = th.diff(t)+sign*th.diff(z)
        zero(opposite.xreplace(data))
        data[th.diff(t,2)] = second
        zero(opposite.diff(t).xreplace(data)-(rate-1)*a)
        zero((th.diff(t)**2-th.diff(z)**2).diff(t).xreplace(data)-2*(rate-1)*a**2)
        # The trace-reversed source difference itself starts to drift.
        # At t=1 the clock derivatives through order two agree between
        # theories by null initial data, and the same medium is used.
        grad = s.Matrix([th.diff(t),th.diff(z)])
        initial_grad = s.Matrix([a,-sign*a])
        light = s.Matrix([1,-sign])
        scalar_tensor = s.exp(-Y)*grad*grad.T
        scalar_dt = scalar_tensor.diff(t).xreplace({**data,Y:0})
        maxwell_dt = (2*a*b-a**2)*light*light.T
        equal(grad.xreplace(data),initial_grad)
        equal(scalar_dt-maxwell_dt,(rate-1)*a**2*s.diag(1,-1))
    print("Scalar first opposite characteristic derivative at t=1: (lambda-1) slope")
    print("Initial time derivative of theta_t^2-theta_z^2: 2(lambda-1) slope^2")
    print("Any launch profiles: d_t(Ric_scalar-Ric_Maxwell)=(lambda-1) S (dt^2-dz^2)")
    print("Here S=sum f_i^2 slope_i^2 and d_t(Rscalar-Rmaxwell)=2 exp(-2 sigma)(lambda-1) S")

    # A coupled, spatially homogeneous clock with balanced linear angular lifts.
    # theta_s = k_s (Phi(t)-s z), S=sum f_s^2 k_s^2, Phi'=exp(r),
    # Y=log(t)+r, and sum s f_s^2 k_s^2=0. No prescribed clock after launch.
    S = s.Symbol("S",positive=True)
    r = s.Function("r")(t)
    y = s.log(t)+r
    phi_t = s.exp(r)
    zero((t*s.exp(-y)*phi_t).diff(t))
    clock = y.diff(t,2)+y.diff(t)/t+S*s.exp(-y)*(phi_t**2-1)/(2*B)
    ode = r.diff(t,2)+r.diff(t)/t+S*s.sinh(r)/(B*t)
    zero((clock-ode).rewrite(s.exp))
    energy = t*r.diff(t)**2/2+S*s.cosh(r)/B
    zero(energy.diff(t)-t*r.diff(t)*ode+r.diff(t)**2/2)
    st = (e-s.Rational(1,4))/t+B*t*y.diff(t)**2/2+S*s.cosh(r)
    on_shell = {r.diff(t,2):-r.diff(t)/t-S*s.sinh(r)/(B*t)}
    Rzz = (st.diff(t)+st/t).xreplace(on_shell)
    Rtt = (-st.diff(t)+st/t+1/(2*t**2)).xreplace(on_shell)
    zero((Rzz-S*s.exp(-y)).rewrite(s.exp))
    zero((Rtt-(2*e/t**2+B*y.diff(t)**2+S*s.exp(-y)*phi_t**2)).rewrite(s.exp))
    initial = {r:0,r.diff(t):rate-1}
    def launch(expr):
        return expr.xreplace(on_shell).xreplace(initial).subs(t,1)
    zero(launch(st) - ((e+B*rate**2/2-s.Rational(1,4))+S))
    zero(launch(on_shell[r.diff(t,2)].diff(t)+2-2*rate)+S*(rate-1)/B)
    # At launch both conformal factors AND their first time derivatives
    # agree. Thus d(Rscalar-Rmaxwell) = exp(-2 sigma) d(trace numerator gap).
    gap = B*(y.diff(t)**2-rate**2/t**2)+2*S*s.sinh(r)/t
    zero(launch(gap))
    zero(launch(gap.diff(t))-2*S*(rate-1))
    print("Balanced lifts: coupled scalar clock and both longitudinal Einstein equations")
    print("r=Y-log t, r''+r'/t+S sinh(r)/(Bt)=0, energy derivative = -r'^2/2")
    print("At launch Y'''-2 lambda = -S(lambda-1)/B")
    print("At launch d_t(Rscalar-Rmaxwell) = 2 exp(-2 sigma) S (lambda-1)")


def late_clock():
    """Balanced lift extension on t>=1 with S>0 and lambda != 1.

    Set xi=2 sqrt(S t/B), u=sqrt(xi) r, eta=u/sqrt(xi). Then
    u'' + [sinh(eta)/eta + 1/(4 xi^2)] u = 0, primes now in xi.
    The square bracket extends continuously at zero and exceeds 1.
    The unwrapped angle of (u',u) has derivative
    (u'^2 + bracket*u^2)/(u'^2+u^2) >= 1, so zeros recur at gaps <= pi.
    Uniqueness excludes simultaneous zeros of u and u'.

    E= u'^2/2 + xi (cosh(eta)-1) + u^2/(8 xi^2) >= (u'^2+u^2)/2.
    E'=cosh(eta)-1-eta*sinh(eta)/2-u^2/(4 xi^3) <= 0
    by the power series in eta^2, starting at order eta^4.
    Thus u,u' are bounded globally and r=O(t^(-1/4)).
    On that bounded range, -E' <= C u^4/xi^2 + u^2/(4 xi^3)
    <= C' E/xi^2 since xi starts positive and u is bounded.
    Integrating the logarithmic inequality bounds E away from zero.
    At successive zeros u' therefore alternates sign at magnitude
    bounded below. The physical scalar clock has
    t Y_t = 1 + sqrt(xi) u'/2 there. It must reverse repeatedly,
    even for an arbitrarily small nonzero initial rate error.
    This is specific to permanent balanced gradients on unbounded
    area time. It does not assert reversal for compact signal pulses.
    """
    xi,c = s.symbols("xi c",positive=True)
    u = s.Function("u")(xi)
    eta = u/s.sqrt(xi)
    dxi_dt = 2*c/xi  # c=S/B, t=xi^2/(4c)
    dr = dxi_dt*eta.diff(xi)
    transformed = dxi_dt*dr.diff(xi)+4*c*(dr+c*s.sinh(eta))/xi**2
    force = s.sqrt(xi)*s.sinh(eta) + u/(4*xi**2)
    zero(transformed*s.sqrt(xi)/dxi_dt**2 - (u.diff(xi,2)+force))
    E = u.diff(xi)**2/2 + xi*(s.cosh(eta)-1) + u**2/(8*xi**2)
    zero(E.diff(xi).xreplace({u.diff(xi,2):-force})
         - (s.cosh(eta)-1-eta*s.sinh(eta)/2-u**2/(4*xi**3)))
    velocity = s.Symbol("velocity",real=True)
    zero((1+xi**2*dr/(4*c)).xreplace({u.diff(xi):velocity,u:0})
         - (1+s.sqrt(xi)*velocity/2))
    zero(1+xi**2*dr/(4*c) - (1+s.sqrt(xi)*u.diff(xi)/2-u/(4*s.sqrt(xi))))
    print("Permanent balanced gradients, xi=2 sqrt(S t/B), u=sqrt(xi)(Y-log t)")
    print("Rescaled oscillator and energy identity verified, see late_clock docstring")
    print("At each zero of u the clock reads t Y_t = 1 + sqrt(xi) u'/2")


def late_scan(rate, n):
    """S=B=1, xi from 2 to 120, sample t Y_t at xi=2,3,...,120."""
    u,v = 0.,sqrt(2)*(rate-1)
    rows = []
    def rhs(x,u,v):
        return v, -sqrt(x)*sinh(u/sqrt(x))-u/(4*x*x)
    h = 1/n
    for j in range(118*n+1):
        x = 2+j*h
        if j % n == 0:
            rows.append(1+sqrt(x)*v/2-u/(4*sqrt(x)))
        a,b = rhs(x,u,v)
        c,d = rhs(x+h/2,u+h*a/2,v+h*b/2)
        g,k = rhs(x+h/2,u+h*c/2,v+h*d/2)
        l,m = rhs(x+h,u+h*g,v+h*k)
        u += h*(a+2*c+2*g+l)/6
        v += h*(b+2*d+2*k+m)/6
    return rows


def drift(rate, T, n):
    """Fourth-order Runge-Kutta, S=B=1. Return clock and signal discrepancies."""
    def rhs(t,u,v):
        return v, -(v+sinh(u))/t
    dt = (T-1)/n
    u,v = 0.,rate-1
    for i in range(n):
        t = 1+i*dt
        a,b = rhs(t,u,v)
        c,d = rhs(t+dt/2,u+a*dt/2,v+b*dt/2)
        g,h = rhs(t+dt/2,u+c*dt/2,v+d*dt/2)
        l,m = rhs(t+dt,u+g*dt,v+h*dt)
        u += dt*(a+2*c+2*g+l)/6
        v += dt*(b+2*d+2*h+m)/6
    return u-(rate-1)*log(T),expm1(u)


def numerics():
    print("Balanced scalar drift against exact Maxwell, S=B=1")
    print("lambda   t    Y-lambda log(t)    (theta_t+s theta_z)/k_s")
    for lam,T in product((0.8,1.,1.2),(1.01,1.1,1.5,2.)):
        y,d = drift(lam,T,512)
        yy,dd = drift(lam,T,256)
        assert max(abs(y-yy),abs(d-dd)) < 1e-10
        if lam == 1:
            assert y == d == 0.
        if T == 1.01:
            assert abs(d/(T-1)-(lam-1)) < .002
            assert abs(6*y/(T-1)**3+(lam-1)) < .005
        print(f"{lam:.1f}    {T:4.2f}   {y:+.8e}    {d:+.8e}")
    print("Step doubling from 256 to 512 steps: all differences below 1e-10")
    print("Persistent gradients only, S=B=1, integer xi samples 2..120")
    print("lambda   min t Y_t    max t Y_t    Maxwell t Y_t")
    for lam in (0.8,1.,1.2):
        coarse,fine = late_scan(lam,64),late_scan(lam,128)
        assert max(abs(a-b) for a,b in zip(coarse,fine)) < 2e-7
        if lam != 1.:
            assert min(fine) < 0 < max(fine)
        print(f"{lam:.1f}    {min(fine):+.7f}   {max(fine):+.7f}      {lam:.1f}")


if __name__ == "__main__":
    print("SymPy",s.__version__)
    maxwell()
    single_field()
    degree()
    scalar()
    late_clock()
    numerics()
