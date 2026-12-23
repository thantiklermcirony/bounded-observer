"""R64 checks in ordinary double precision. Standard library, no input files."""
from cmath import exp as cexp
from math import sqrt, exp, pi, cos, sin, cosh, sinh

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

D = range(3)
A = range(6)
WIND = ((-1, 2/3, 0), (1, 2/3, 0), (0, -4/3, 0))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(x, y):
    return [x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]


def det(m):
    return dot(m[0], cross(m[1], m[2]))


def transpose(m):
    return list(zip(*m))


def inv(m):
    d = det(m)
    return transpose([[x/d for x in cross(m[(i+1)%3], m[(i+2)%3])] for i in D])


def mul(m, n):
    t = transpose(n)
    return [[dot(row, col) for col in t] for row in m]


def hamilton(v, z, K, eps, beta, a):
    """Positive root, phase-space gradient, Hessian and derivative in a."""
    u, r, s, pu, pr, P = z[:6]
    if K < 0:
        f, df = cosh(s), sinh(s)
    elif K > 0:
        f, df = cos(s), -sin(s)
    else:
        f, df = 1., 0.
    F = (2-v)**3
    w = F*v
    L = 1/16
    b = beta*eps**4*(v-1)**2
    rad = (pu**2+3*pr**2/4+P**2/2+15*v/16
           + w*(L*(1+.75*u*u+r*r)+b*(.75*u-.5*r)+a*u))
    grad = [w*(1.5*L*u+.75*b+a), w*(2*L*r-.5*b), 0, 2*pu, 1.5*pr, P]
    H = [[0.]*6 for _ in A]
    for i, x in enumerate([1.5*w*L, 2*w*L, 0., 2., 1.5, 1.]):
        H[i][i] = x
    for j, vec in enumerate(WIND):
        vj = .5*eps*eps*v**(4/3)*exp(dot(vec, z[:3]))
        l0, l1, l2 = (f*f, 2*f*df, 2*(df*df-K*f*f)) if j == 0 else (1., 0., 0.)
        rad += vj*l0
        for m in D:
            grad[m] += vj*(l0*vec[m]+l1*(m == 2))
            for n in D:
                H[m][n] += vj*(l0*vec[m]*vec[n]+l1*((m == 2)*vec[n]+(n == 2)*vec[m])
                                +l2*(m == n == 2))
    factor = 1/(v*sqrt(3*rad))
    return (2*sqrt(rad)/(sqrt(3)*v), [factor*x for x in grad],
            [[factor*(H[i][j]-grad[i]*grad[j]/(2*rad)) for j in A] for i in A],
            factor*w*u)


def linear(y):
    return [y[8+3*i:11+3*i] for i in A]


def rhs(v, y, par):
    energy, grad, hessian, ha = hamilton(v, y, *par)
    qp = grad[3:]+[-x for x in grad[:3]]
    ds = dot(y[3:6], qp[:3])-energy
    flow = linear(y)
    df = mul(hessian[3:]+[[-x for x in r] for r in hessian[:3]], flow)
    logder = mul(df[:3], inv(flow[:3]))
    return qp+[ds, ha]+[x for row in df for x in row]+[sum(logder[i][i] for i in D)]


def propagated(par, n):
    y = [0.]*5+[par[1], 0., 0.]
    y += [(1 if i < 3 else 1j)*int(i%3 == j) for i in A for j in D]+[0j]
    step = 1/n
    for k in range(n):
        v = 1+k*step
        a = rhs(v, y, par)
        b = rhs(v+step/2, [p+step*x/2 for p, x in zip(y, a)], par)
        c = rhs(v+step/2, [p+step*x/2 for p, x in zip(y, b)], par)
        d = rhs(v+step, [p+step*x for p, x in zip(y, c)], par)
        y = [p+step*(j+2*k0+2*l+m)/6 for p,j,k0,l,m in zip(y,a,b,c,d)]
    return y


def geometry(y):
    flow = linear(y)
    X, Y = flow[:3], flow[3:]
    Z = mul(Y, inv(X))
    b = mul(transpose([[x.conjugate() for x in r] for r in X]), Y)
    defect = max(abs(b[i][j]-b[j][i].conjugate()-2j*(i == j)) for i in D for j in D)
    symmetry = max(abs(Z[i][j]-Z[j][i]) for i in D for j in D)
    phase = abs(cexp(y[-1])-det(X))
    y0 = [[x.imag for x in r] for r in Z]
    assert y0[0][0] > 0 and y0[0][0]*y0[1][1] > y0[0][1]**2 and det(y0)>0
    mass = abs(det(y0)*abs(det(X))**2-1)
    return max(defect, symmetry, phase, mass)


def verify_derivatives():
    z = [.2, -.07, .18, .12, .03, .91]
    v = 1.36
    delta = 1e-5
    err = 0.
    for K in (-1, 0, 1):
        par = (K, .81, .11, -.037)
        _, grad, H, _ = hamilton(v, z, *par)
        for m in A:
            p = hamilton(v, [x+delta*(m == i) for i,x in enumerate(z)], *par)
            q = hamilton(v, [x-delta*(m == i) for i,x in enumerate(z)], *par)
            err = max(err, abs((p[0]-q[0])/(2*delta)-grad[m]),
                      *(abs((p[1][i]-q[1][i])/(2*delta)-H[i][m]) for i in A))
    assert err < 1e-9
    print("Three off-trajectory gradient and Hessian tests passed (absolute tolerance 1e-9).")


def check_paths():
    estimates = {-1: 3.835880859e-7, 0: 0., 1: -3.844377909e-7}
    print("K | epsilon | beta | a | action | partial-a integral | Gaussian scalar phase")
    for K, eps, beta, a in [(-1, 1, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0),
                             (-1, .5, .1, .01), (1, 0, 0, 0)]:
        par = (K, eps, beta, a)
        y = propagated(par, 256)
        rough = propagated(par, 128)
        assert max(abs(x-t) for x,t in zip(y, rough)) < 2e-8
        assert geometry(y) < 1e-9
        if eps == 1:
            assert abs(y[7]-estimates[K]) < 2e-14
        print("%+d  %.3f  %.3f  %.3f   % .9f  % .9e  % .9f" %
              (K, eps, beta, a, y[6], y[7], -.5*y[-1].imag))
    print("128/256-step agreement <2e-8. Width, determinant, normalization and symplectic errors <1e-9.")
    # The carrier subtracts p.dq. It is essential to include this term.
    h = 0.001
    ys = {k:propagated((-1,1,0,k*h),256) for k in (-2,-1,0,1,2)}
    def delta(i):
        return (ys[-2][i]-8*ys[-1][i]+8*ys[1][i]-ys[2][i])/(12*h)
    action = delta(6)
    endpoint = dot(ys[0][3:6], [delta(i) for i in D])
    assert abs(action-endpoint+ys[0][7]) < 1e-10
    print("Action derivative %.7e, endpoint %.7e, corrected %.7e." %
          (action,endpoint,action-endpoint))
    print("Corrected action derivative plus integrated Hamiltonian derivative <1e-10 in magnitude.")


def overlap():
    # Product widths 6+i and i. det(D) crosses the principal branch cut.
    Z = 6+1j
    D0 = -1j*(Z+1j)
    cc = 1+0j
    power = 1.
    measured = 1+0j
    for d,e in ((.6,.4),(-.15,.45),(.4,-.3)):
        v = e-Z*d
        cc *= cexp(.5j*(Z*d*d-e*d)-.5*v*v/D0)
        # Minimize y²+xi²+(y-d)²+(xi-e-6(y-d))².
        x0 = e-6*d
        y = (2*d-6*x0)/40
        xi = (x0+6*y)/2
        loss = y*y+xi*xi+(y-d)**2+(xi-e-6*(y-d))**2
        power *= exp(-loss)/sqrt(10)
        step=.005
        amp = 0j
        for j in range(-2500,2500):
            t = j*step
            amp += cexp(-t*t/2+.5j*Z*(t-d)**2+1j*e*(t-d/2))
        measured *= amp*step/sqrt(pi)
    predicted = cc*sqrt(8)/(D0**.5)**3
    wrong = cc*sqrt(8)/(D0**3)**.5
    assert abs(measured-predicted)<1e-12 and abs(measured+wrong)<1e-12
    assert abs(abs(measured)**2-power)<1e-12
    print("Shifted Gaussian overlap: continued root and real fidelity agree with quadrature.")
    print("Principal root of the determinant has the opposite sign in this example.")


def sine():
    limit = sqrt(15/8)/6
    print("Sine multiplication: h, L2 error / sqrt(h)")
    for k in (2, 4, 6, 8):
        h = 10.**(-k)
        s = 0.
        step = .002
        for j in range(5000):
            y = (j+.5)*step
            x = sqrt(h)*y
            s += exp(-y*y)*(2*sin((x-sin(x))/(2*h)))**2
        ans = sqrt(2*step*s/(sqrt(pi)*h))
        print("%.0e  %.7f" % (h,ans))
    assert abs(ans-limit) < 1e-6
    print("Analytic limit %.7f." % limit)


if __name__ == "__main__":
    verify_derivatives()
    check_paths()
    overlap()
    sine()
