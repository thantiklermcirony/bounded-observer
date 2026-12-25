"""R178. Fixed-background, quadratic mode checks with no external packages."""
from fractions import Fraction as Rat
from math import cos, cosh, fsum, log, log1p, pi, sin, sinh, sqrt


def simpson(fun, lo, hi, steps):
    assert steps > 0 and steps % 2 == 0
    h = (hi - lo) / steps
    middle = fsum((2 if i % 2 == 0 else 4) * fun(lo + i*h)
                  for i in range(1, steps))
    return (fun(lo) + fun(hi) + middle) * h / 3


def advance(rhs, y, steps):
    """Two complex components. Classical fourth-order RK from a=1 to a=2."""
    h = 1 / steps
    def shift(x, v, r):
        return x[0] + r*v[0], x[1] + r*v[1]
    for j in range(steps):
        a = 1 + j*h
        r = rhs(a, *y)
        s = rhs(a+h/2, *shift(y, r, h/2))
        t = rhs(a+h/2, *shift(y, s, h/2))
        u = rhs(a+h, *shift(y, t, h))
        y = tuple(y[n] + (h/6)*(r[n] + 2*(s[n]+t[n]) + u[n]) for n in range(2))
    return y


def hubble(a):
    return sqrt(1 + 0.5/a**6)


def z4(a, b):
    return a**4 + b/a**2


def ds_da(a, b):
    return 1 / (hubble(a) * sqrt(z4(a, b)))


def dlogz_da(a, b):
    u = b/a**6
    return (2-u)/(2*a*(1+u))


def mode(b, k, steps):
    """Instantaneous oscillator, compared with an independent field integration."""
    def osc(a, plus, minus):
        phase = 1j*k*ds_da(a, b)
        w = dlogz_da(a, b)
        return w*minus - phase*plus, w*plus + phase*minus
    p, m = advance(osc, (1+0j, 0j), steps)

    # u = z_i sqrt(2k) U, v = sqrt(2k) Pi / (k z_i).
    zi2 = sqrt(z4(1, b))
    ratio = (z4(2, b)/z4(1, b))**0.25
    def field(a, u, v):
        coeff = k / hubble(a)
        return coeff*zi2*v/z4(a, b), -coeff*u/zi2
    u, v = advance(field, (1+0j, -1j), steps)
    p2, m2 = (ratio*u+1j*v/ratio)/2, (ratio*u-1j*v/ratio)/2
    error = max(abs(p-p2), abs(m-m2), abs(abs(p)**2 - abs(m)**2 - 1))
    return m, error


def crossing_checks():
    # Exact ingredients in the lower bound for the expanding matched example.
    assert z4(Rat(1), 20) == z4(Rat(2), 20) == 21
    assert max(z4(Rat(5, 4), 20), z4(Rat(7, 4), 20)) < 16
    assert 3**3*10**2 > Rat(27, 2)**3  # z(min)^4 > 27/2
    assert Rat(3, 2)*21 < 6**2 and 5**2*8**2 > 4*21*16
    assert 5**2*4**2 < 6**2*14
    print("Expanding background, a = 1 to 2, p = a^-3, H_Lambda = 1")
    print("Exact scalar inequalities for the interval bounds passed.")
    for b in (0, 20):
        z2i = sqrt(z4(1, b))
        length = simpson(lambda a: ds_da(a, b), 1, 2, 1024)
        total = simpson(lambda a: dlogz_da(a, b)**2/ds_da(a, b), 1, 2, 1024)
        variation = log(2) if b == 0 else 0.5*log(7/10**(2/3))
        soft = sinh(0.25*log(z4(2, b)/z4(1, b)))
        print(f"b={b:2d}  L={length:.9f}  M={variation:.9f}  "
              f"trace={pi*total/2:.9f}  beta(0)={soft:.9f}")
        if b == 20:
            dip = simpson(lambda a: (z2i/sqrt(z4(a, b)) - sqrt(z4(a, b))/z2i)
                           * ds_da(a, b)/2, 1, 2, 1024)
            print(f"  dip integral D={dip:.9f}, proven D > 1/96")
            assert dip > 1/96
            soft_ratio = mode(b, 1e-3, 1024)[0].imag / 1e-3
            assert abs(soft_ratio + dip) < 1e-8
        maxerr = 0.0
        for j in range(9):
            k = 0.5 + j/16
            m1, e1 = mode(b, k, 128)
            m, e2 = mode(b, k, 256)
            maxerr = max(maxerr, e1, e2, abs(m-m1))
            if b == 20:
                assert k/96 - k**3/192 < abs(m) < 1/8
            else:
                assert abs(m) > 3/8
            if j in (0, 4, 8):
                print(f"  k={k:.2f}  beta={m.real:+.9f}{m.imag:+.9f}i  "
                      f"n={abs(m)**2:.9f}")
        assert maxerr < 1e-8
        print("  field/oscillator, Wronskian and step-doubling errors < 1e-8")
    print("At k=1, 1/192 < |beta_20| < 1/8, |beta_free| > 3/8")


def pulse_beta(k, steps):
    """Midpoint exponential for w = sin(2 pi s) on [0,1]."""
    a, b = 1+0j, 0j
    h = 1/steps
    for j in range(steps):
        w = sin(2*pi*(j+0.5)*h)
        r2 = w*w - k*k
        if r2 == 0:
            c, d = 1, h
        else:
            r = sqrt(abs(r2))
            if r2 > 0:
                c, d = cosh(h*r), sinh(h*r)/r
            else:
                c, d = cos(h*r), sin(h*r)/r
        a, b = c*a + d*(-1j*k*a+w*b), c*b + d*(w*a+1j*k*b)
    assert abs(abs(a)**2 - abs(b)**2 - 1) < 1e-9
    return b


def pulse_checks():
    print("Prescribed smooth-interior pulse, w=sin(2*pi*s), 0<s<1")
    h, n, A = pi, 4, 4.5
    x = A/(2*(n+1)*h)
    remainder = A*A/(4*n*h)*(sinh(x)/x)**2
    bound = (pi/4 - remainder)/(n*h)
    assert bound > 0.03
    print(f"Lower bound on max n(j*pi) for j=1..4: {bound:.9f}")
    steps_k = 512
    cutoff = 16*pi
    print(f"Exact trace={pi/4:.9f}. Truncated k interval [0, 16*pi].")
    for steps in (256, 512, 1024):
        values = [abs(pulse_beta(cutoff*j/steps_k, steps))**2
                  for j in range(steps_k+1)]
        def integrate(seq):
            factors = [1 if i in (0, steps_k) else 4 if i % 2 else 2
                       for i in range(steps_k+1)]
            return fsum(v*c for v, c in zip(seq, factors))*cutoff/(3*steps_k)
        trace = integrate([log1p(v) for v in values])
        total = integrate(values)
        samples = values[steps_k//16::steps_k//16]
        grid = h*fsum(samples)
        print(f"steps={steps:4d}  trace={trace:.9f}  "
              f"integral(n)={total:.9f}  pi*sum(n_j)={grid:.9f}")
    print("First four n(j*pi):", " ".join(f"{v:.9f}" for v in samples[:4]))
    assert max(samples[:4]) > bound
    assert abs(trace - pi/4) < 2e-4 and abs(total-grid) < 2e-4


def regulated(b, eps, steps):
    """Homogeneous semiclassical closure with 32 nonzero box momenta."""
    shells = [(sqrt(j)/2, m) for j, m in enumerate((6, 12, 8, 6), 1)]
    V = (4*pi)**3
    weight = fsum(k*m for k, m in shells)
    p0 = 1.0
    for _ in range(14):
        p0 = 1/(1+eps*b*weight/(2*V*(1+b*p0*p0)**1.5))
    zi2 = sqrt(1+b*p0*p0)

    def background(a, y):
        q = a**-3
        pi2 = fsum(k*m*abs(y[2*j+1])**2 for j, (k, m) in enumerate(shells))
        pi2 *= zi2/(2*V*a**6)
        grad = fsum(k*m*abs(y[2*j])**2 for j, (k, m) in enumerate(shells))
        grad /= 2*V*a*a*zi2
        p = q
        for _ in range(14):
            p = q/(1+eps*b*pi2/(1+b*p*p)**2)
        K = 1+b*p*p
        kinetic = pi2/K**2
        assert abs(p*(1+eps*b*kinetic) - q) < 1e-12
        rho = 1 + p*p/2 + eps*((1+3*b*p*p)*kinetic+grad)/2
        X = rho - 1 + p*p/2 - p*q
        return sqrt(rho), K, X

    def flow(a, y):
        H, K, _ = background(a, y)
        out = []
        for j, (k, _) in enumerate(shells):
            out += [k*zi2*y[2*j+1]/(H*a**4*K), -k*y[2*j]/(H*zi2)]
        return out

    def add(y, v, h):
        return [x+h*z for x, z in zip(y, v)]

    y = [1+0j, -1j]*4
    _, Ki, Xi = background(1, y)
    h = 1/steps
    for j in range(steps):
        a = 1+j*h
        r = flow(a, y)
        s = flow(a+h/2, add(y, r, h/2))
        t = flow(a+h/2, add(y, s, h/2))
        u = flow(a+h, add(y, t, h))
        y = add(y, [v+2*w+2*x+z for v, w, x, z in zip(r, s, t, u)], h/6)
    _, Kf, Xf = background(2, y)
    ratio = 2*(Kf/Ki)**0.25
    nbar = fsum(k*m*abs(ratio*y[2*j]-1j*y[2*j+1]/ratio)**2/4
                for j, (k, m) in enumerate(shells))/weight
    prediction = sqrt(Ki/Kf)*(1+2*nbar)
    if eps:
        assert abs(16*Xf/Xi - prediction) < 1e-8
    return prediction, nbar


def feedback_checks():
    print("Finite homogeneous semiclassical model, 32 momenta")
    for b in (0, 20):
        for eps in (0, 0.01):
            result, nbar = regulated(b, eps, 256)
            assert abs(result-regulated(b, eps, 128)[0]) < 1e-8
            assert (4 < result < 4.13) if b else (1 < result < 2.125)
            label = "limit" if not eps else "0.010"
            print(f"b={b:2d}  eps={label}  weighted n={nbar:.8f}  ratio={result:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run these checks")
    crossing_checks()
    pulse_checks()
    feedback_checks()
    print("PASS. Finite mode calculations only. No measured data.")
