"""Three identical particles. Direct integration in lab coordinates.
No imposed wall law, imposed motion, external clock or reduced equations
in the numerical integrator. The orbit is selected by a shooting solve.
Python standard library, run with assertions enabled.
"""
from fractions import Fraction as F
from math import comb, cos, pi, sqrt

s3 = sqrt(3.0)


def algebra():
    # C2 and C4 of the first velocity variation, low and top amplitude.
    for d, expected in [(0, -3), (F(1, 2), F(-29, 8))]:
        A = F(5)/(5-2*d)
        D = -1-2*A
        C2, C4 = -A+D/3, 2*(A+D/3)
        assert F(3, 2)*C2 == expected
        if d == 0:
            assert (C2, C4) == (-2, 0)
    # Birkhoff twist check at scaled radius one and delta = 1/2.
    w2, w3, w4 = F(5), F(-9), F(63)
    B = w4/(16*w2) - 5*w3*w3/(48*w2*w2)
    assert B == F(9, 20)
    twist = (1-4/w2)*w2 - (6 + 2*w3/w2) + 2*B
    assert twist == F(-1, 2)
    coeffs = [-F(4*(2*m-1)*comb(2*m-2, m-2), 4**(m-1)) for m in range(2, 7)]
    print('Twist in turns per action on full section:', twist)
    print('Small amplitude coefficients divided by pi for m = 2..6:',
          ' '.join(map(str, coeffs)))


def run(rho, beta, gamma, n=512, ledger=False):
    # gamma=None selects the square-root kinetic energy with m=3/2, c=1.
    if gamma is None:
        def K(k):
            return k*k/(1.5+sqrt(2.25+k*k))

        def v(k):
            return k/sqrt(2.25+k*k)
        a2 = -4/27
    else:
        def K(k):
            return k*k/3+gamma*k**4/4

        def v(k):
            return (2/3+gamma*k*k)*k
        a2 = gamma
    b = beta*s3/2

    def V(d, sign):
        return d*d*(.25 + d*(d/8 - sign*b))

    def grad(d, sign):
        return d*(.5 + d*(d/2 - sign*3*b))

    def energy(z):
        l, r, c, u, w, p = z
        return K(u)+K(w)+K(p)+V(c-l, 1)+V(r-c, 1)+V(r-l, -1)

    def rhs(z):
        # Positions are offsets from -6, +6, 0. Order left, right, bead.
        l, r, c, u, w, p = z
        assert max(abs(c-l), abs(r-c), abs(r-l)) < 2
        a, d, e = grad(c-l, 1), grad(r-c, 1), grad(r-l, -1)
        return v(u), v(w), v(p), a+e, -d-e, d-a

    E = rho*rho*(1+.75*rho*rho)

    def launch(y):
        lo, hi = 0., 4*rho
        for _ in range(55):
            p = (lo+hi)/2
            z = (-y/s3, y/s3, 0., -p/2, -p/2, p)
            if energy(z) > E:
                hi = p
            else:
                lo = p
        assert abs(energy(z)-E) < 2e-14
        return z

    def plus(z, f, h):
        return tuple(a+h*b for a, b in zip(z, f))

    sums = [0., 0., 0.]

    def evolve(z, t, count, audit=False, account=False):
        h = t/count
        for _ in range(count):
            if account:
                # Periodic trapezoid rule, Newtonian trajectory only.
                l, r, c, u, w, p = z
                sums[0] += h*sum(k**3 for k in z[3:])/(2*1.5**2)
                for j, gap, ref, sign in [(w,c-l,6,1), (u,r-c,6,1), (p,r-l,12,-1)]:
                    sums[1] -= h*j*V(gap,sign)/1.5
                    sums[2] -= h*j*(ref+gap)*grad(gap,sign)/1.5
            k1 = rhs(z)
            k2 = rhs(plus(z, k1, h/2))
            k3 = rhs(plus(z, k2, h/2))
            k4 = rhs(plus(z, k3, h))
            z = tuple(a+h/6*(i+2*(j+k)+l) for a, i, j, k, l in zip(z, k1, k2, k3, k4))
            if audit:
                assert abs(sum(z[3:])) < 2e-12
                assert abs(energy(z)-E) < 1e-9*E
        return z

    def residual(z):
        l, r, c, u, w, p = z
        return c-(l+r)/2, (w-u)/s3

    y, t = rho, pi/sqrt(1+rho*rho)
    for _ in range(9):
        z = evolve(launch(y), t, n)
        x, q = residual(z)
        if max(abs(x), abs(q)) < 2e-13*rho:
            break
        h = rho*1e-6
        xx, qq = residual(evolve(launch(y+h), t, n))
        a, c = (xx-x)/h, (qq-q)/h
        b1, d1 = residual(rhs(z))
        det = a*d1-b1*c
        y -= (d1*x-b1*q)/det
        t -= (a*q-c*x)/det
    else:
        raise RuntimeError('Half-period shooting did not converge')
    assert z[5] < 0 and z[1] < z[0]
    start = launch(y)
    out = evolve(start, 2*t, 2*n, True, ledger)
    rev = evolve(tuple(start[:3])+tuple(-p for p in start[3:]), 2*t, 2*n, True)
    drift = sum(out[:3])/3
    assert abs(drift+sum(rev[:3])/3) < 2e-10*rho
    for i in range(3):
        assert abs((out[i]-start[i])-drift) < 1e-9*rho
        assert abs(out[i+3]-start[i+3]) < 1e-9*rho
    delta = rho*rho/(1+rho*rho)
    leading = -pi/2*(1+25/(5-2*delta))*beta*a2*rho**4
    if leading:
        assert abs(drift/leading-1) < .08
    else:
        assert abs(drift) < 2e-10
    if ledger:
        assert gamma == 0.
        A, B, C = sums
        assert abs((C-B)/A-2) < 1e-7
        return B/A
    return 2*t, drift, leading


if __name__ == '__main__':
    algebra()
    print('Kinetic    amplitude   period       drift         drift/leading')
    for g, amps in [(.005, (1., .5, .25, .125)), (None, (.20, .10, .05, .025))]:
        for rho in amps:
            period, drift, leading = run(rho, .01, g)
            label = 'quartic' if g else 'sqrt'
            print(f'{label:8}   {rho:7.3f}   {period:8.5f}   {drift:+.5e}    {drift/leading:.5f}')
            if rho in (1., .025):
                fine = run(rho, .01, g, 1024)
                assert abs(fine[1]/drift-1) < 2e-6
    t, d0, _ = run(1, .01, .005)
    t, d1, _ = run(1, -.01, .005)
    assert abs(d0+d1) < 2e-10
    run(1., 0., .005)
    run(1., .01, 0.)
    print('Newtonian B/A at beta = 0.001. Numerical and limiting values')
    ratios = []
    for r, ratio in [(0.5, F(217,222)), (1., F(82,87))]:
        val = run(r, .001, 0., 1024, ledger=True)
        print(f'{r:.1f}  {val:.7f}    {float(ratio):.7f}')
        assert abs(val-float(ratio)) < 0.0001
        ratios.append(ratio)
    # Rescaled unknowns (8a, 8b). Solve B(8a)+(2A+B)(8b)=2A.
    u, v = ratios
    det = u*(2+v)-v*(2+u)
    assert det != 0
    assert ((2*(2+v)-2*(2+u))/det, (2*u-2*v)/det) == (-1, 1)
    print('First-order pair coefficients: -1/8, +1/8.')
    print('Energy, momentum, internal return, common translation, time reversal,')
    print('two mesh comparisons, beta reversal and zero controls passed.')
