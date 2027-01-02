"""R584. Synthetic finite clock and radar checks. Python 3.11, NumPy."""
from math import pi, log
import numpy as np

rng = np.random.default_rng(58403)


def phase():
    # Two-dimensional compactly supported target, projected to a finite
    # absolute-frequency cutoff. Compute the joint hit probability by the
    # exact arc kernels rather than by drawing clocks or timing outcomes.
    P, e = 32., .625
    print("Two readouts, target half-width", e)
    print("cutoff indices      cost   retained    both hit")
    for m in (48, 96, 192):
        k = np.arange(-m, m+1)
        c = np.sqrt(e/P)*(np.sinc(2*e*k/P-.5)+np.sinc(2*e*k/P+.5))
        a = np.outer(c, c)*(abs(k[:, None])+abs(k) <= m)
        mass = (a*a).sum()
        a = a/np.sqrt(mass)
        kernel = 2*e/P*np.sinc(2*e/P*(k[:, None]-k))
        hit = np.sum(a*(kernel@a@kernel.T))
        cost = 2*pi*m/P
        assert 1 >= hit >= mass-1.e-13
        assert 1-mass <= pi/(e*cost)
        print(f"{m:6d} {np.count_nonzero(a):7d} {cost:9.4f} {mass:10.7f} {hit:11.7f}")
    assert hit > .999
    # A clock level encodes signed contributions before or after each echo.
    omega = 2*pi/P
    k = rng.integers(-10, 11, (64, 2))
    q = np.array([[4, -1, 2], [2, 3, -3]])/8
    w = omega*k@q
    v = np.array([2.75, 5.125, 9.])
    horizon = 12
    actual = (np.maximum(w, 0)*v + np.maximum(-w, 0)*(horizon-v)).sum(axis=1)
    known = np.maximum(-w, 0).sum(axis=1)*horizon
    assert max(abs(actual-known-omega*(k@(q@v)))) < 2.e-14
    assert max(abs(w).sum(axis=1)-omega*abs(k).sum(axis=1)) < 2.e-14
    # Distinct orthogonal clock readings at a finite launch grid.
    n = 64
    ticks = np.arange(n+1)[:, None]
    states = np.exp(-1j*pi*ticks*np.arange(2*n)/n)/np.sqrt(2*n)
    assert np.max(abs(states@states.conj().T-np.eye(n+1))) < 2.e-14
    print("64 signed schedules and 65 orthogonal sender readings checked")


nodes, weights = np.polynomial.legendre.leggauss(24)


def profile(x):
    return 1.+.18*np.sin(pi*x/4)**2+.09*np.sin(pi*x)**2


def delay(x):
    return 1/np.sqrt(1-profile(x)/4)-1


def samples(n):
    # Only this routine is given the profile.
    base = np.linspace(0, 4, 129)
    def cost(x, y):
        return .5*(y-x)*(delay(.5*(y+x)[:, None]+.5*(y-x)[:, None]*nodes)@weights)
    u = np.r_[0., np.cumsum(cost(base[:-1], base[1:]))]
    grid = np.linspace(0., u[-1], n+1)
    panel = np.clip(np.searchsorted(u, grid)-1, 0, 127)
    l = base[panel]
    x = l.copy()
    for _ in range(6):
        x -= (u[panel]+cost(l, x)-grid)/delay(x)
    assert max(abs(u[panel]+cost(l, x)-grid)) < 2.e-14
    return grid, grid+2*x


def g(s):
    return 4*(1+2*s)/(1+s)**2


def H(s):
    a = np.log(g(s))
    b = 2/(1+2*s)-2/(1+s)
    c = -4/(1+2*s)**2+2/(1+s)**2
    return s*a, s*b+a, 2*b+s*c


def kernels(x, center=None, sigma=.125):
    if center is None:
        return 32-48*x+12*x*x, 24*x-48
    y = np.clip((x-center)/sigma, -1, 1)
    d2 = 8*(1-y*y)**2*(7*y*y-1)*315/256
    d3 = 48*y*(1-y*y)*(3-7*y*y)*315/256
    return d2/sigma**3, d3/sigma**4


def trial(n):
    # Fine grid n^2, pilot n. Test the deterministic first correction.
    N = n*n
    grid, v = samples(N)
    delta = grid[-1]/n
    x = (v-grid)/2
    p = x[::n].copy()
    p[1:-1] += (.15/n**3)*np.sin(2.2*np.arange(1, n))
    slope = np.gradient(p, delta, edge_order=2)
    panel = np.arange(0, N, 2)
    y = nodes[None, :]
    slot = (panel//n)[:, None]
    a, b = p[slot], delta*slope[slot]
    c = 3*(p[slot+1]-a)-2*b-delta*slope[slot+1]
    d = delta*(slope[slot+1]+slope[slot])-2*(p[slot+1]-a)
    t = ((panel % n)[:, None]+y+1)/n
    pos = a+t*(b+t*(c+t*d))
    s = (b+t*(2*c+3*d*t))/delta
    sp = (2*c+6*d*t)/delta**2
    assert s.min() > 0
    f_err = np.max(abs(g(s)-profile(pos)))
    H0, H1, H2 = H(s)
    l, m, r = (x[panel+i, None] for i in (0, 1, 2))
    xf = m+y*(.5*(r-l)+y*(.5*(r+l)-m))
    d2, d3 = kernels(pos)
    lam = d3*(s*H1-H0)+d2*H2*sp
    integ = lambda value: (grid[-1]/N)*np.sum(value@weights)
    raw = -integ(d2*H0)
    corr = raw+integ(lam*(xf-pos))
    # Ground truth only for scoring and for the scaled coefficient check.
    xp = (np.arange(128)[:, None]+.5*(1+y))/32
    truth = -np.sum((kernels(xp)[0]*np.log(profile(xp)))@weights)/64
    return f_err, abs(raw-truth), abs(corr-truth)


def smooth():
    print("Radar pilot and linear correction")
    print("pilot       f error      raw scalar   corrected scalar  corrected*n^4")
    for n in (8, 16, 32, 64, 128):
        f, a, b = trial(n)
        assert f*n*n < 20 and b*n**4 < 2000
        print(f"{n:5d} {f:14.6g} {a:15.6g} {b:17.6g} {b*n**4:15.6g}")
    # L1 norm of a midpoint detail in the third derivative of the kernel.
    x = np.linspace(.6, 1.4, 65537)
    z, sigma = 1., .125
    div = kernels(x, z)[1]
    print("Scaled midpoint details at depths 1 to 9")
    values = []
    for j in range(1, 10):
        a = sigma*2**(-j)
        err = abs(div-.5*(kernels(x, z+a)[1]+kernels(x, z-a)[1]))
        values.append(err.sum()*(x[1]-x[0])*sigma**3*4**j)
    print(" ".join("%.3f" % v for v in values))
    assert min(values) > 200 and max(values) < 2000


def flips():
    c = log(2)/4
    z = np.linspace(0., 1., 8193)
    b = np.where(z < .5, np.sin(2*pi*z)**6, 0.)
    print("A single flipped cell of width a=sigma/8")
    print("sigma    radar/a^3     smoothed gap      weak gap/a^4")
    for sigma in (.25, .125, .0625, .03125, .015625):
        a = sigma/8
        f = np.exp(c*a*a*b)
        h = 1/np.sqrt(1-f/4)-1
        u = a*np.r_[0, np.cumsum(h[1:]+h[:-1])]/(2*(len(h)-1))
        rev = u[-1]-u[::-1]
        tags = np.linspace(0, u[-1], 4097)
        dif = abs(np.interp(tags, rev, z)-np.interp(tags, u, z))
        gap = 2*a*dif.max()
        xc = 1.25
        def contrast(center):
            y = (.25*(1+nodes))
            d2 = lambda v: kernels(xc+a*(v-.5), center, sigma)[0]
            return .25*c*a**3*abs(weights@((d2(y)-d2(1-y))*np.sin(2*pi*y)**6))
        weak = contrast(None)
        local = contrast(xc-.375*sigma)
        assert abs(weak/a**4-5*c*abs(24*xc-48)/64) < 2.e-12
        assert 1.e-5 < local < .01 and .01 < gap/a**3 < .2
        print(f"{sigma:.6f} {gap/a**3:10.6f} {local:17.9f} {weak/a**4:16.8f}")


def progress():
    # Per-call overlap bound with an arbitrary conditional state per input.
    tests = 0
    for m in range(1, 7):
        for _ in range(12):
            y = np.arange(2**m)[:, None]
            beta = ((y >> np.arange(m)) & 1)
            z = rng.normal(size=(len(y), 20))+1j*rng.normal(size=(len(y), 20))
            z /= np.linalg.norm(z, axis=1)[:, None]
            w = rng.normal(size=(20, m))
            budget = np.max(abs(w).sum(axis=1))
            changed = z*np.exp(-1j*beta@w.T)
            shift = 0.
            for j in range(m):
                j2 = np.arange(len(y)) ^ (1 << j)
                shift += np.sum(abs((changed.conj()*changed[j2]).sum(axis=1)
                                    -(z.conj()*z[j2]).sum(axis=1)))
            assert shift <= len(y)*budget+1.e-12
            tests += 1
    print("Single-batch adversary bounds on random bit cubes", tests)



def volume():
    # Baseline r=1+x(4-x)/4, f=1 on [0,4]. All readings below are
    # high-order quadratures. Analytic adjustment is given in the paper.
    E, b, bp = 4., .79, .95
    def F(g):
        t = 1/np.sqrt(1-b*b*g)
        s = 1/np.sqrt(1-1/E**2-bp*bp*g)
        return np.array([np.ones_like(g), t, t*g, s, s*g])
    def base(x):
        return 1/(1+x*(4-x)/4)**2
    def bump(y):
        # Flat at the endpoints, positive in the interior.
        return np.exp(4-1/(y*(1-y)))
    def smooth(y):
        return 1/(1+np.exp(np.clip(1/y-1/(1-y),-700,700)))
    z, w = np.polynomial.legendre.leggauss(160)
    y, w = .5*(z+1), .5*w
    raw = base(4*y)
    obs = 4*F(raw)@w
    L, delay, A = obs[0], obs[1]-obs[0], 4*(raw@w)
    s = np.sqrt(1-(b/bp)**2)
    amin = s*(1+s)*delay/b**2
    lmax = E**2*(L*(1-(L/obs[3])**2)-bp*bp*amin)
    rmax = lmax/amin
    cap = 4*pi*rmax**2*np.sqrt(L*lmax)
    V = 16*pi*(w@(1/raw))
    assert 0 < amin <= A <= L/2 and V <= cap
    print("Three trajectories: L, delay, lower A, actual A, V, volume cap")
    print("%.6f %.6f %.6f %.6f %.6f %.6f" % (L, delay, amin, A, V, cap))
    # Five compensating weights for five observables, including length.
    C, V0 = [], []
    for lo, width in ((.005,.03),(.05,.08),(.18,.17),(.47,.35),(1.,.8)):
        g = base(lo+width*y)
        q = width*w*bump(y)
        C.append(F(g)@q)
        V0.append(q@(1/g))
    C = np.array(C).T
    d = 1.e-5
    print("No focusing prior: plateau g, volume, residual, maximum weight change")
    for eps in (1.e-4, 1.e-8, 1.e-12):
        delta = np.zeros(5)
        v = 0.
        for lo, t in ((2-1.5*d,smooth(y)),(2-.5*d,np.ones_like(y)),(2+.5*d,1-smooth(y))):
            g = base(lo+d*y)
            alt = (1-t)*g+t*eps
            delta += d*(F(alt)-F(g))@w
            v += d*w@(1/alt-1/g)
        a = np.linalg.solve(C, -delta)
        res = max(abs(delta+C@a))
        altV = V+4*pi*(v+np.dot(V0,a))
        assert res < 2.e-12 and max(abs(a)) < .5
        assert altV >= 4*pi*d/eps
        print("%.1e %.6f %.3e %.6f" % (eps, altV, res, max(abs(a))))



def negative_curvature():
    def step(t, a):
        if a == 0.:
            return np.array([[1., t], [0., 1.]])
        k = np.sqrt(a)
        c, s = np.cosh(k*t), np.sinh(k*t)
        return np.array([[c, s/k], [s*k, c]])
    def solve(d, width, amp):
        assert min(width) >= 0 and abs(sum(width)-d) < 1.e-13
        mats = [step(w, a) for w, a in zip(width, amp)]
        U = np.eye(2)
        for m in mats:
            U = m@U
        # Match two prescribed endpoint radii and integrate h^(-2)
        # independently on the constant-potential pieces.
        ra, rb = 1., 3.
        v = np.array([ra, (rb-U[0, 0]*ra)/U[0, 1]])
        integral = 0.
        for w, a, m in zip(width, amp, mats):
            radii = np.array([(step(w*(z+1)/2, a)@v)[0] for z in nodes])
            assert radii.min() > 0
            integral += (w/2)*(weights@(1/radii**2))
            v = m@v
        assert abs(v[0]-rb) < 1.e-9
        assert abs(integral*ra*rb/U[0, 1]-1) < 1.e-7
        return U[0, 1]
    print("Negative null curvature: d*K, sharp multiplier, largest random ratio")
    checks = 0
    for z in (0., .1, 1., 4., 16.):
        d = 1.3
        c = (1+np.sqrt(1+z))/d
        phi = 2*np.exp(c*d-2)/(d*c)
        w = [1/c, max(0., d-2/c), 1/c]
        a = [0., c*c, 0.]
        assert abs(d*np.dot(w, a)-z) < 1.e-12
        assert abs(solve(d,w,a)/(d*phi)-1) < 1.e-13
        best = 0.
        for _ in range(50):
            w = rng.uniform(.5, 1.5, size=10)
            w *= d/w.sum()
            a = rng.exponential(size=10)
            a *= z/(d*(w@a))
            value = solve(d,w,a)/(d*phi)
            best = max(best, value)
            assert value <= 1+2.e-13
            checks += 1
        print("%5.1f %12.7f %12.7f"%(z, phi, best))
    print("Independent interval checks", checks)


if __name__ == "__main__":
    phase()
    smooth()
    flips()
    progress()
    volume()
    negative_curvature()
    print("PASS")
