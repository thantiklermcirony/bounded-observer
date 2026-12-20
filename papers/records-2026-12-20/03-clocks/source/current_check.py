"""NumPy check on a periodic matter chain with g=K=1. No geometry evolves.

The current is tested as energy transfer, not identified with a generator
of spatial translations. The old swapped placement appears only as a control.
"""
import numpy as np


def right(x):
    return np.roll(x, -1, axis=-1)


def left(x):
    return np.roll(x, 1, axis=-1)


def fields(z, h):
    phi, p = np.split(z, 2, axis=-1)
    w = (right(phi) - phi)/h
    return p/h, w, (w*w + left(w)**2)/2


def responses(q, X):
    # Solve the rest-density constraint by Newton. This form is analytic
    # near the real states, so complex steps can differentiate the energies.
    n = q.copy()
    for _ in range(12):
        u = 1 + 2*n
        t = np.sqrt(1 + X/u**2)
        n = n - (n*t-q)*t/(1 + X/u**3)
    v = np.sqrt((1+2*n)**2 + X)
    if np.max(abs(n*v/(1+2*n) - q)) > 2e-13:
        raise ArithmeticError("Constraint residual")
    return q*v - n*n, v, q/(2*v)


def energies(z, h, swapped=False):
    q, w, X = fields(z, h)
    f = responses(q, X)[0]
    if swapped:
        a = q/(2*(1+2*q))
        diff = (right(a)-a)*w**2
        f += (diff-left(diff))/2
    return h*f


def measured(q, X):
    # A separate single-cell energy calculation using bisection. Each slope
    # is measured by changing just q or just X. All probes keep X nonnegative.
    def price(q, X):
        lo, hi = np.zeros_like(q), q.copy()
        for _ in range(58):
            r = (lo+hi)/2
            low = r*np.sqrt(1 + X/(1+2*r)**2) < q
            lo, hi = np.where(low, r, lo), np.where(low, hi, r)
        return q*np.sqrt((1+2*r)**2 + X) - r*r
    d = .0005
    v = (price(q-2*d,X) - 8*price(q-d,X) + 8*price(q+d,X) - price(q+2*d,X))/(12*d)
    A = sum(c*price(q,X+k*d) for k,c in enumerate((-25,48,-36,16,-3)))/(12*d)
    return v, A


def currents(z, h, measure=False):
    q, w, X = fields(z, h)
    v, A = measured(q, X) if measure else responses(q, X)[1:]
    return w*(A*right(v) + right(A)*v)


def arithmetic(z, h):
    q, w, _ = fields(z, h)
    return w*(q+right(q))/2


def gradient(func, z):
    # Perturb every canonical coordinate separately. No bracket formula
    # or assumed spatial stencil enters these complex-step derivatives.
    return func(z + 1.e-24j*np.eye(z.size)).imag.T/1.e-24


def canonical(da, db):
    x, p = np.split(da, 2, axis=-1)
    y, q = np.split(db, 2, axis=-1)
    return x @ q.T - p @ y.T


def matrix(J):
    forward = np.roll(np.diag(J), 1, axis=1)
    return forward-forward.T


def jacobi(dH, dJ):
    # b[i,j] = {H_i, J_j}. Fill only the oriented neighbour pairs (j,k).
    b = canonical(dH, dJ)
    B = np.array([matrix(row) for row in b])
    return B + B.transpose(1,2,0) + B.transpose(2,0,1)


def check_chain(z, h):
    dH = gradient(lambda y: energies(y,h), z)
    B = canonical(dH, dH)
    J = currents(z,h,True)
    dJ = gradient(lambda y: currents(y,h), z)
    cycle = jacobi(dH,dJ)
    i = np.arange(len(J))
    two = B[i,(i+2)%len(i)]
    velocity = flow(z,h)
    local = energies(z + 1.e-24j*velocity, h).imag/1.e-24
    return np.array([np.max(abs(B-matrix(J))), np.max(abs(two)),
                     np.max(abs(cycle)), np.max(abs(local-J+left(J)))])


def previous_controls():
    h = 1/8
    q = np.array([.4,.2,.6,.3,.5,.7,.3,.4])
    print("Normalized Jacobi checks, 2h/t^2. Last pair uses x=y=t.")
    print("   t        J(x=t,y=0)  old swapped D    J(x=y)    old original D   two-apart swapped/t^3")
    for t in (.2,.02,.002,.0002):
        rows = []
        for y in (0.,t):
            z = h*np.r_[0., t, np.full(6,t+y), q]
            dH = gradient(lambda a: energies(a,h), z)
            dS = gradient(lambda a: energies(a,h,True), z)
            for outer, inner in ((dH,currents), (dS if y == 0 else dH,arithmetic)):
                rows.append(2*h/t**2*jacobi(outer,gradient(lambda a: inner(a,h),z))[0,1,2])
        z = h*np.r_[0.,t,2*t,np.zeros(5),q]
        dS = gradient(lambda a: energies(a,h,True), z)
        dH = gradient(lambda a: energies(a,h), z)
        two = canonical(dS,dS)[0,2]/t**3
        np.testing.assert_allclose(canonical(dH,dH)[0,2],0,atol=1e-14)
        np.testing.assert_allclose(rows[::2],0,atol=3e-10)
        print(f"{t:7g}  {rows[0]:12.3g}  {rows[1]:14.10f} {rows[2]:11.3g}  {rows[3]:14.10f}  {two:18.10f}")
    a = q/(2*(1+2*q))
    da = .5/(1+2*q)**2
    np.testing.assert_allclose([rows[1],rows[3],two],
        [da[1]*(q[1]+q[2])/2,a[0]-a[2],a[1]*da[1]],rtol=1e-6)


def flow(z,h):
    # Hamilton's equations from the total energy alone.
    dx, dp = np.split(gradient(lambda y: energies(y,h),z).sum(axis=0),2)
    return np.r_[dp,-dx]


def evolve(z,h,steps,T=.3):
    # Evolve the canonical variables and integrate edge currents separately
    # with fourth-order Runge-Kutta. J_i denotes flow into i from the right.
    def rhs(Y):
        u = Y[:z.size]
        if min(u[z.size//2:]) <= 0:
            raise ArithmeticError("Left the positive-density regime")
        return np.r_[flow(u,h), currents(u,h)]
    Y = np.r_[z,np.zeros(z.size//2)]
    dt = T/steps
    for _ in range(steps):
        a = rhs(Y)
        b = rhs(Y+dt*a/2)
        c = rhs(Y+dt*b/2)
        d = rhs(Y+dt*c)
        Y += dt*(a+2*b+2*c+d)/6
    u, Q = Y[:z.size], Y[z.size:]
    change = energies(u,h)-energies(z,h)
    return u, np.max(abs(change-Q+left(Q))), abs(sum(change)), np.max(abs(change))


def main():
    rng = np.random.default_rng(2407)
    tests = []
    pairs = triples = 0
    for n in (5,8,13,24):
        h = 2*np.pi/n
        for strength in (.002,.25,1.5):
            z = h*np.r_[strength*rng.normal(size=n), rng.uniform(.12,.85,n)]
            tests.append(check_chain(z,h))
            pairs += n*n
            triples += n**3
    worst = np.max(tests,axis=0)
    print(f"{pairs} ordered clock pairs, {triples} triples including repeats.")
    print("Max errors, measured pair / two apart / exact-response Jacobi / measured continuity:")
    print(" ".join(f"{e:.4g}" for e in worst))
    if np.any(worst > [2e-8,1e-12,1e-10,4e-8]):
        raise ArithmeticError("Current check failed")
    previous_controls()
    n = 32
    h = 2*np.pi/n
    x = np.arange(n)*h
    q = .4 + .2*(-1.)**np.arange(n)
    z = np.r_[.002*np.sin(x),h*q]
    N, M = 1+.13*np.cos(2*x), np.sin(x)
    D = N @ matrix(arithmetic(z,h)) @ M
    error = (N @ matrix(currents(z,h,True)) @ M - D)/D
    print(f"Alternating 32, amplitude .002. Relative discrepancy vs arithmetic shift: {error:.10g}")
    np.testing.assert_allclose(error,-.129870097,atol=1e-8)
    h = .4
    z = h*np.r_[0.,.2,.1,-.3,.2,.5,.2,.1,.4,.2,.6,.3,.5,.7,.3,.4]
    print("RK4 at T=.3. Steps, local balance error, total energy drift, largest local energy change.")
    history = []
    for steps in (4,8,16,32):
        u, local, drift, change = evolve(z,h,steps)
        history.append(u)
        print(f"{steps:3}  {local:.6g}  {drift:.6g}  {change:.6g}")
    diff = np.max(abs(np.diff(history,axis=0)),axis=1)
    ratios = diff[:-1]/diff[1:]
    print("Successive state-difference ratios:", ratios)
    if not (np.all((ratios>12)&(ratios<20)) and local<1e-8 and drift<1e-8 and change>.001):
        raise ArithmeticError("Evolution check failed")
    print("PASS  Fixed-chain matter energy current. No spatial gauge closure is inferred.")


if __name__ == "__main__":
    main()
