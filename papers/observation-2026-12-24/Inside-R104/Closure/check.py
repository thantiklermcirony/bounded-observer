"""R104. Local tests of the matter bracket and an exact polynomial root count."""
from fractions import Fraction as Q
import numpy as np

# Mixed two-field P = tr(A Z) + lam tr(B Z)^2.
A = np.array([[1.2, -.25], [-.25, 1.7]])
B = np.array([[.8, .2], [.2, 1.1]])
lam = .4


def energy(v, G, qi):
    """Evaluate h by solving the Legendre map for each perturbed argument."""
    X = G @ qi @ G.T / 2
    u = np.linalg.solve(A, v)
    for _ in range(20):
        Z = np.outer(u, u) / 2 - X
        t = np.trace(B @ Z)
        K = A + 2 * lam * t * B
        J = K + 2 * lam * np.outer(B @ u, B @ u)
        r = K @ u - v
        if np.max(np.abs(r)) < 1e-14:
            assert np.linalg.eigvalsh(K)[0] > 0 and np.linalg.eigvalsh(J)[0] > 0
            return v @ u - np.trace(A @ Z) - lam * t**2
        u -= np.linalg.solve(J, r)
    raise ArithmeticError("outside the tested chart")


def derivative(fun, x):
    # Central difference. In particular do not insert the expected h_X or h_v.
    df = np.empty_like(x)
    for idx in np.ndindex(x.shape):
        dx = np.zeros_like(x)
        dx[idx] = 1e-5
        df[idx] = (fun(x + dx) - fun(x - dx)) / 2e-5
    return df


def bracket():
    rng = np.random.default_rng(104)
    worst = 0.
    for _ in range(128):
        S = rng.normal(size=(3, 3))
        qi = np.eye(3) + S @ S.T / 6
        volume = np.linalg.det(qi)**(-.5)
        v = rng.normal(size=2) * .5
        G = rng.normal(size=(2, 3)) * .11
        N, M = rng.normal(size=2)
        dN, dM = rng.normal(size=(2, 3))
        b = rng.normal(size=2)  # h_phi minus the flux divergence / volume
        hv = derivative(lambda w: energy(w, G, qi), v)
        flux = derivative(lambda H: energy(v, H, qi), G)
        phin, phim = volume * (N*b - flux @ dN), volume * (M*b - flux @ dM)
        direct = phin @ (M * hv) - phim @ (N * hv)
        expected = volume * v @ G @ qi @ (N*dM - M*dN)
        worst = max(worst, abs(direct-expected))
    assert worst < 1e-8, worst
    print("128 mixed two-field bracket samples |absolute residual| < 1e-8: PASS")
    # h = 2 E1 + 3 E2 at v = (1,1), X arbitrary, beta = +1.
    residual = np.array([2, 3])**2 - 1
    assert list(residual) == [3, 8]
    print("Matter-only scaling (2,3): vector defect (3,8) at v=(1,1)")
    # Homogeneous P = Z11 + Z22 + Z11^2 at u1=1.
    # d^2(u^2/2+u^4/4)/du^2 = 1+3u^2, dP/dZ = 1+u^2
    K, J = np.diag([2., 1.]), np.diag([4., 1.])
    assert np.array_equal(np.linalg.eigvalsh(np.linalg.solve(J, K)), [.5, 1.])
    print("Closed nonlinear example at u1=1: squared speeds 1/2 and 1")


def clocks():
    # The explicit covariant clock that imitates c1 from c2. Units 2 rho_c = 1.
    def lag(u, X):
        Z = np.outer(u, u) / 2 - X
        a = 1 - 1.5*Z[0, 0]
        return (1+a*a)*Z[0, 0] + Z[1, 1] - 2*a*Z[0, 1]

    def mat(k):
        return np.array([[1+k*k, -k], [-k, 1.]])

    zero = np.zeros((2, 2))
    for y in np.linspace(.01, 1, 100):
        t = np.sqrt(y)
        a = 1 - .75*y
        b = 1 - 2.25*y
        delta = b-a
        v = np.array([t, 0])
        u, w = np.array([t, t*a]), np.array([1., b])
        K, J = mat(a), mat(b)
        assert np.max(np.abs(derivative(lambda l: lag(l, zero), u)-v)) < 1e-8
        dX = derivative(lambda x: lag(u, x), zero)
        assert np.max(np.abs(K+(dX+dX.T)/2)) < 1e-8
        assert abs(v @ u-lag(u, zero)-y/2) < 1e-12
        assert np.max(np.abs(K @ u-v)) < 1e-12
        assert np.max(np.abs(J @ w-[1, 0])) < 1e-12
        assert abs(w @ K @ w - 1 - delta**2) < 1e-12
        top = np.max(np.linalg.eigvals(np.linalg.solve(J, K)))
        assert abs(top-(np.hypot(1, delta/2)+abs(delta)/2)**2) < 1e-12
        assert top > 1 + delta**2
        # Check the second variation of L at fixed X in three directions.
        for d in ([1., 0], [0., 1.], [1., 1.]):
            step = 1e-4*np.array(d)
            numeric = (lag(u+step, zero)+lag(u-step, zero)-2*lag(u, zero))/1e-8
            assert abs(numeric-d @ J @ d) < 2e-7
    assert abs(top-4.) < 1e-12
    print("100 stiff drifting-clock cases: PASS, fastest squared speed at y=1 is 4")

    # Exact Rayleigh identity for homogeneous drift at v=t*n.
    for i in range(1, 11):
        t = Q(i, 7)
        for j in range(1, 15):
            a = Q(j, 3)
            d = Q(7-j, 5)
            b = a+d
            k = Q(i*j, 10)
            # K quadratic form (x,z) -> x^2 + k (z - a*x)^2
            form = lambda x, z: x**2 + k*(z-a*x)**2
            assert form(1, b) == 1+form(0, d)
            assert form(t, a*t) == t**2 and (form(1, b) <= 1) == (a == b)
            # For arbitrary positive k the two squared speeds multiply to 1.
            def entries(x):
                return 1+k*x*x, -k*x, k
            p, q, r = entries(a)
            s, m, l = entries(b)
            assert p*r-q*q == s*l-m*m == k
            assert (l*p-2*m*q+s*r)/k == 2+k*d*d
    print("140 rational Rayleigh identities, saturation and speed polynomials: PASS")


def projection():
    # Use an arbitrary positive D, a transverse drift and the expanding root of H.
    G = .927
    n = np.array([2., -3.])
    rho_c = 1.7
    count = 0
    for D in (.5, 1.2, 8.):
        for c in (-3., 0., .75):
            for z in (.01, .15, .8, 1.5, 2., 5.):
                y = 1 / np.cosh(z)**2
                t = np.sqrt(rho_c*y/D)
                H = np.sqrt(8*np.pi*G/3 * rho_c*y * (1-y)*(1-c*y)**2)
                u = t*(2*D*n/(n @ n) + .3*y*np.array([3., 2.]))
                for lapse in (.4, 1., 5.):
                    phidot = lapse*u
                    xdot = 3*lapse*H / (np.tanh(z)*(1-c*y))
                    assert abs(n @ phidot / xdot - np.sqrt(D/(6*np.pi*G))) < 1e-10
                    count += 1
    print(f"{count} charge projection tests with common lapse and drift: PASS")


def coeffs(c):
    # F' and F'+2yF'', coefficients in ascending degree.
    a = [Q(1), -2*(1+2*c), 3*(2*c+c*c), -4*c*c]
    return a, [(1+2*i)*x for i, x in enumerate(a)]


def first_root(a):
    """Exact sign brackets for these cases. Descartes bounds total root count."""
    def val(t):
        return sum(x*t**i for i, x in enumerate(a))
    nz = [x for x in a if x]
    changes = sum(x*y < 0 for x, y in zip(nz, nz[1:]))
    xs = [Q(i, 100) for i in range(501)]
    roots = [(x, x) for x in xs if not val(x)]
    roots += [(x, y) for x, y in zip(xs, xs[1:]) if val(x)*val(y) < 0]
    assert len(roots) == changes
    l, r = min(roots)
    for _ in range(55):
        m = (l+r)/2
        if val(m) > 0:
            l = m
        else:
            r = m
    assert val(l) >= 0 >= val(r)
    return l, r


if __name__ == "__main__":
    bracket()
    clocks()
    projection()
    print("q      c      first radial zero    first maximum of F")
    for q in (Q(0), Q(1, 3), Q(-1, 3)):
        c = 4*q/(1+q)**2
        a, b = coeffs(c)
        m, k = first_root(a), first_root(b)
        assert 0 < k[0] <= k[1] < m[0] <= m[1] < 1
        assert sum(a) == -(1-c)**2
        if not c:
            assert k[0] <= Q(1, 6) <= k[1] and m[0] == m[1] == Q(1, 2)
        print(f"{str(q):6} {str(c):6} {float(k[0]):.10f}         {float(m[0]):.10f}")
    print("Exact sign brackets, Descartes root counts and order checks: PASS")
