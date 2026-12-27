"""Causal budgets for R237. Standard Python, no network or external data.

Floating-point diagnostics. Geometry.md proves the inequalities analytically.
"""
from math import cos, cosh, exp, fsum, log, pi, sin, sinh, sqrt


def speed(t):
    return exp((t - 1 - log(t)) / 4)


def lapse(t):
    return sqrt(t) * speed(t)


def err(n, k, t):
    return ((3/16 + k/4)*(t-1) + 1/8) / n**2


def rule(a, b, m):
    """Composite Simpson weights."""
    assert m > 0 and m % 2 == 0
    d = (b-a)/m
    for i in range(m+1):
        c = 1 if i in (0, m) else 2 + 2*(i % 2)
        yield a+i*d, c*d/3


def volume(a, b, m, v=speed):
    """Unwrapped axisymmetric comparison cone, in tilt angle coordinates."""
    weights = [(v(t)**2, w) for t, w in rule(a, b, m)]

    def integrand(theta):
        s, c = sin(theta), cos(theta)
        r, dh = [], []
        for u, w in weights:
            den = s*s + u*c*c
            term = w*u*c/sqrt(den)
            r.append(term)
            dh.append(term/den)
        return fsum(r)**2 * fsum(dh)

    return 2*pi * fsum(w*integrand(th) for th, w in rule(0, pi/2, m))


def test_volumes():
    base = 4*pi/3
    ceiling = base * exp(1/8) * (1+sqrt(exp(1)/2))/2
    common = base * exp(1/8) * sqrt(exp(1)/2)
    print("Single event at T=2. Charge in carrier labels.")
    print(f"unwrapped inner floor at s=1: {base*exp(-1/8):.8f}")
    print(f"uniform outer bound at s=1:   {ceiling:.8f}")
    print(f"coefficient for (2-s)^3:      {common:.8f}")
    print(f"integrated dt/t, dt/t^2:      {common*(8*log(2)-16/3):.8f} {common*(17/2-12*log(2)):.8f}")
    print("s      lower (straight)   limiting charge   upper (Cauchy)")
    for s in (1, 1.25, 1.5, 1.75):
        d = 2-s
        v1 = fsum(w*speed(t) for t, w in rule(s, 2, 512))
        v2 = fsum(w*speed(t)**2 for t, w in rule(s, 2, 512))
        lo, hi = base*d*v1**2, base*d*d*v2
        q = volume(s, 2, 512)
        assert abs(volume(s, 2, 256)-q) < 1e-9
        assert lo < q < hi
        assert abs(volume(s, 2, 256, lambda t: 1.0)-base*d**3) < 1e-9
        print(f"{s:.2f}   {lo:16.9f}  {q:16.9f}  {hi:16.9f}")


def evolve(n, k, r, mesh, end=8):
    """Independent fourth-order integration of the two nonlinear modes.

    Last component integrates the loss in the completed energy K.
    """
    def rhs(t, state):
        h, loss = 0.0, 0.0
        slopes = []
        for (x, p, coupling) in ((state[0], state[1], 0), (state[2], state[3], k)):
            s, c = sinh(sqrt(2)*x)/sqrt(2), cosh(sqrt(2)*x)
            h += t/2*(p*p+n*n*s*s) + coupling*x*x/(2*t)
            loss += n*n*s*(x*c-s)/2 + (coupling+0.25)*x*x/(t*t)
            slopes.extend((p, -p/t-n*n*s*c-coupling*x/t**2))
        return slopes + [1/(4*t)+h, loss]

    step = 1/(n*mesh)
    state = [0, sqrt((1-r)/2), 0, sqrt(r/2), 0, 0]
    peak = 0.0
    for j in range((end-1)*n*mesh):
        t = 1 + j*step

        def plus(slope, scale):
            return [x + scale*step*p for x, p in zip(state, slope)]

        a = rhs(t, state)
        b = rhs(t+step/2, plus(a, 0.5))
        c = rhs(t+step/2, plus(b, 0.5))
        d = rhs(t+step, plus(c, 1))
        state = plus([(i+2*j1+2*k1+l)/6 for i, j1, k1, l in zip(a, b, c, d)], 1)
        t = 1 + (j+1)*step
        x, p, y, q, sigma, spent = state
        energy = fsum(t/2*((u+w/(2*t))**2 + n*n*sinh(sqrt(2)*w)**2/2)
                      + (lam+0.25)*w*w/(2*t)
                      for w, u, lam in ((x, p, 0), (y, q, k)))
        peak = max(peak, abs(energy+spent-0.25))
        gap = (log(t)+t-1)/4 - sigma
        assert -2e-8 < gap < err(n, k, t) + 2e-8
        assert sigma >= log(t)/2 - 2e-8
    return gap, peak


def test_modes():
    print("\nNonlinear modes to t=8. Peak absolute K balance residual.")
    print("N    kappa     r   lapse log-gap    dt=1/(64N)   dt=1/(128N)")
    for n, k, r in ((8, 0, 0), (16, 16*pi, 0.5), (32, 16*pi, 1), (16, 256, 1)):
        gap0, peak0 = evolve(n, k, r, 64)
        gap, peak = evolve(n, k, r, 128)
        assert abs(gap-gap0) < 1e-8 and peak < 2e-10 and peak*8 < peak0
        print(f"{n:2d} {k:8.3f}  {r:4.2f}  {gap:13.8f}   {peak0:11.3e}   {peak:11.3e}")


def integral(f, a, b, upper, m=4096):
    """Convex f. Trapezoids above, midpoints below in exact arithmetic."""
    d = (b-a)/m
    if upper:
        return d*((f(a)+f(b))/2 + fsum(f(a+i*d) for i in range(1, m)))
    return d*fsum(f(a+(i+0.5)*d) for i in range(m))


def return_gain(d):
    """Optimal transverse range in units of four initial transverse speeds."""
    if d <= pi:
        return 0.0
    z = exp(d/4)
    return sqrt((z-exp(pi/4))*(z-exp(-pi/4)))


def crossing(f, a, target, above):
    b = a + 128
    assert f(a) <= target <= f(b)
    for _ in range(42):
        mid = (a+b)/2
        if f(mid) < target:
            a = mid
        else:
            b = mid
    return b if above else a


def deadlines(n, s=2, k=16*pi):
    # Unit hbar, V=N^2. The far transverse corner is at D.
    D = n/sqrt(4*pi)
    q = 1/(2*n)
    early = crossing(lambda t: exp(q)*integral(speed, s, t, True), s, D, False)
    late = crossing(lambda t: exp(-q-err(n, k, t))*integral(speed, s+pi, t, False),
                    s+pi, D, True)
    t0 = exp(-err(n, k, early))*integral(lapse, 1, early, False)
    t1 = integral(lapse, 1, late, True)
    ret0 = crossing(lambda d: 4*exp(q)*speed(early)*return_gain(d), pi, D, False)
    ret1 = crossing(lambda d: 4*exp(-q-err(n, k, late+d))*speed(late)
                    * (late/(late+d))**0.25*return_gain(d), pi, D, True)
    assert early < late and t0 < t1 and early+ret0 < late+ret1
    return early, late, t0, t1, early+ret0, late+ret1


def test_deadlines():
    delta = 4*log(2*cosh(pi/4))
    print("\nEarliest full causal access from s=2. V=N^2, kappa<=16*pi.")
    print("Proper times count from t=1. Round-trip begins at s=2.")
    print("N          one-way area t        one-way proper time      round-trip area t")
    for n in (32, 128, 1024, 2**20, 2**32):
        a, b, u, v, c, d = deadlines(n)
        print(f"{n:10d} {a:9.5f} {b:9.5f}   {u:11.5g} {v:11.5g}    {c:9.5f} {d:9.5f}")
    D = n/sqrt(4*pi)
    approx = 4*log(D)+log(4*log(D))+1-4*log(4)
    assert b-a < 2e-5 and abs(a-approx) < 0.15
    assert abs(c-a-delta) < 0.15 and abs(d-b-delta) < 0.15
    assert abs(u/(sqrt(a)*D)-1) < 0.04
    assert abs(return_gain(delta)-1) < 1e-14
    print(f"Limiting round-trip increment {delta:.9f}, clock ratio {exp(delta/4):.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep numerical checks enabled")
    test_volumes()
    test_modes()
    test_deadlines()
    print("Numerical checks passed. Values are rounded, not interval certificates.")
