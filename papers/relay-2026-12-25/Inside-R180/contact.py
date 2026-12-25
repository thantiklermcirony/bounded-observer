"""R180 Contact. Exact inequalities, then illustrative floating-point inversion."""

from fractions import Fraction as Q
from math import comb, cos, exp, factorial, fsum, pi, sqrt


def exp_sum(x, n):
    return sum((-x)**j / factorial(j) for j in range(n + 1))


def exact_checks():
    # Pi in (3, 22/7), e < 3. Gaussian Cauchy-Schwarz in Contact section 5.
    u = Q(22, 7)
    a2sq_lo = 2 / (9*u*u)
    assert a2sq_lo > Q(7, 50)**2
    assert a2sq_lo*Q(3, 8)**2 * 4/u**2 > Q(1, 800)
    p = Q(1, 5)
    alpha = p*p * (Q(1, 4) + u/32)
    assert alpha < Q(14, 1000)
    assert Q(35, 1000)**2 < Q(1, 800)
    assert p**4 * u**2/16 * Q(14, 1000)**2 < Q(2, 10**7)
    assert p**4 * 9/16 * Q(21, 1000)**2 > Q(39, 10**8)
    print("Rational checks with 3 < pi < 22/7, e < 3")
    print("  At t=pi/2 and p=1/5, 1-|C|^2 < 2e-7 for A, > 3.9e-7 for B")

    # r=1/4, T=12, V <= 1/4, m>=1. H sample error <= 10^-6.
    assert Q(3*7*16, 2*4*3) == 14 and Q(7, 4)**2 > 3
    bound = 14*(Q(1, 10**6) + Q(1, 32*128**2)) + Q(1, 41472)
    assert bound < (Q(3, 50)*Q(7, 50))**2
    # Alternating Taylor polynomial bounds on exp(-x) at these arguments.
    separation = (exp_sum(Q(1, 2), 9)
                  - Q(3, 8)*exp_sum(Q(1, 4), 10)
                  - Q(5, 8)*exp_sum(Q(5, 4), 10))
    assert separation > Q(13, 100) > 2*Q(3, 50)
    print("  1537 H samples at step 1/128 with error <= 1e-6")
    print("  Laplace error < 0.06 at r=1/4, separation > 0.13")


def hermite(count, steps):
    # a_(2n) at M=1, G=2 by the reciprocal integral and Simpson quadrature.
    assert steps % 2 == 0
    h = 40/steps
    grid = []
    for j in range(steps + 1):
        x = h*j
        wt = 1 if j in (0, steps) else (4 if j % 2 else 2)
        grid.append((h*wt/3 * exp(-x)/sqrt(1+2*x), 2*x/(1+2*x)))
    return [(-1)**n * sqrt(comb(2*n, n))/2**n *
            fsum(y*q**n for y, q in grid) for n in range(count+1)]


def energy_weights(coeff, q):
    # nu=(1-q)delta_1 + q delta_5 for B. A uses a single line at 2.
    out = {}
    for n, a in enumerate(coeff[1:], 1):
        if q is None:
            out[4*n] = a*a
        else:
            for j in range(2*n+1):
                e = 2*n + 4*j
                weight = a*a*comb(2*n, j)*q**j*(1-q)**(2*n-j)
                out[e] = out.get(e, 0.0) + weight
    return sorted(out.items())


def H(t, weights):
    return fsum(w*(1-cos(k*t))/(k*k) for k, w in weights)


def poisson_grid(vals, step, r):
    # Integrate K'' times the piecewise linear interpolant exactly per cell.
    def kernel(t):
        return 2*r/(pi*(t*t+r*r))

    def derivative(t):
        return -4*r*t/(pi*(t*t+r*r)**2)

    slopes = ((y-x)/step for x, y in zip(vals, vals[1:]))
    end = step*(len(vals)-1)
    return (vals[-1]*derivative(end) - vals[0]*derivative(0)
            - fsum(d*(kernel((j+1)*step)-kernel(j*step))
                   for j, d in enumerate(slopes)))


def transform(coeff, x):
    return fsum(a*a*x**(2*n) for n, a in enumerate(coeff) if n)


def invert(coeff, y):
    lo, hi = 0., 1.
    for _ in range(60):
        mid = (lo+hi)/2
        if transform(coeff, mid) > y:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def numerical_checks():
    a = hermite(48, 32768)
    assert max(abs(x-y) for x, y in zip(a, hermite(48, 16384))) < 1e-9
    F = a[0]
    V = .5 - F*F
    assert abs(a[1] - (1-2*F)/sqrt(2)) < 1e-10
    assert abs(transform(a, 1) - V) < 1e-8
    print("Illustrative floating-point replay, 48 even Hermite levels")
    print(f"  Common F={F:.9f}, a2={a[1]:.9f}, V={V:.9f}")
    step, end = 1/128, 12
    for name, nu, q in [("A", [(2, 1)], None),
                        ("B", [(1, 3/8), (5, 5/8)], 5/8)]:
        weights = energy_weights(a, q)
        assert abs(fsum(w for _, w in weights) - transform(a, 1)) < 1e-14
        ret = 2*H(pi/2, weights)/(pi/2)**2
        assert ret < 1e-14 if name == "A" else ret > 1/800
        vals = [H(i*step, weights) for i in range(int(end/step)+1)]
        print(f"  {name} R(pi/2)={ret:.9f}")
        print("    r    true Lnu   recovered Lnu  |Poisson error|")
        for r in [.25, .5, .75]:
            truth = fsum(w*exp(-k*r) for k, w in nu)
            y = fsum(w*exp(-k*r) for k, w in weights)
            assert abs(y - transform(a, truth)) < 1e-14
            estimate = poisson_grid(vals, step, r)
            err = abs(estimate-y)
            limit = ((3*sqrt(3)/(2*pi*r*r))*V*step**2/8
                     + 2*r*V/(pi*end**3))
            assert err < limit
            x = invert(a, estimate)
            assert abs(x-truth) < sqrt(limit)/abs(a[1])
            print(f"    {r:.2f} {truth:.9f}  {x:.9f}      {err:.2e}")

        # Recover L(j*h) from ideal Laplace data, then integrate to get mu,g0.
        # The finite duration grid above is not used for this separate check.
        def ideal(r):
            y = fsum(w*exp(-k*r) for k, w in weights)
            return invert(a, y)

        dx, cells = 1/32, 32*32
        data = [ideal(j*dx) for j in range(cells+1)]

        def integral(fn):
            return dx/3 * fsum(
                (1 if j in (0, cells) else (4 if j % 2 else 2))*v*fn(j*dx)
                for j, v in enumerate(data))

        mu = 1/integral(lambda r: 1)
        g0 = mu*integral(lambda r: 1-cos(r))
        assert abs(mu-2) < 2e-5 and abs(2/mu-1) < 1e-5
        assert abs(g0-(1/5 if name == "A" else 5/13)) < 1e-5
        print(f"    Ideal transform quadrature: mu={mu:.6f}, b={2/mu:.6f}, g0(1)={g0:.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    exact_checks()
    numerical_checks()
    print("PASS. Continuum identifiability is proved in Contact.md.")
