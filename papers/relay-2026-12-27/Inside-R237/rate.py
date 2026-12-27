"""R237. Regression checks for Rate.md. Run with plain Python 3."""
from fractions import Fraction as F
from itertools import product
from math import cos, cosh, exp, log, sin, sinh, sqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def checks():
    rng = Random(237)

    def draw():
        return F(rng.randint(-8, 8), rng.randint(1, 7))

    for _ in range(72):
        t, N, C = 1+abs(draw()), rng.randint(8, 512), 1+abs(draw())
        e = F(1, 4)+abs(draw())
        K, P, dK, dP = (F(0) for _ in range(4))
        source = []
        for c in (F(1), C):
            # S and S' are local jets. No evaluation of a hyperbolic
            # function is required by these polynomial identities.
            q, v = draw(), draw()
            k = F(N*N, c)
            s, h = draw(), draw()
            a = -v/t-k*s*h
            E, dE = v*v+k*s*s, 2*v*a+2*k*s*h*v
            assert dE == -2*v*v/t
            dH = (E+t*dE)/2
            vir = q*v+t*(v*v+q*a)
            assert 2*t*v*v == t*E+vir+t*k*(q*s*h-s*s)
            assert 2*dH == -v*v+k*s*s
            assert 2*dH == -(v*v+q*a)-q*v/t-k*(q*s*h-s*s)
            K += c*v*v
            P += N*N*s*s
            dK += 2*c*v*a
            dP += 2*N*N*s*h*v
            source.append((v*v, N*N*s*s))
            assert v*(a+v/t+N*N*s*h)+(c-1)*v*(a+v/t) == 0
        ds = (e-F(1, 4))/t+t*(K+P)/2
        dds = -(e-F(1, 4))/t**2+(K+P+t*(dK+dP))/2
        (vx, px), (vy, py) = source
        assert -dds+ds/t+1/(2*t*t)-vx == 2*e/t**2+C*vy
        assert dds+ds/t-px == py
        # General kinetic/spatial coefficients. Test the signed integral
        # decomposition and the limiting logarithmic speed coefficient.
        D = 1+abs(draw())
        dc, dd, L, grad = (draw() for _ in range(4))
        signed = L-D*grad/C
        assert dc*L-dd*grad == (dc-C*dd/D)*L+(C*dd/D)*signed
        dlogv = (dd/D-dc/C)/2
        assert (dc-C*dd/D)/(8*C) == -dlogv/4

        # Directional variation of density sqrt(-g) f K/2 at a point.
        # J density is held fixed. Use a rational Lorentz boost in z.
        beta = F(rng.randint(-6, 6), 9)
        u = ((1+beta**2)/(1-beta**2), 2*beta/(1-beta**2), 0, 0)
        g = (1, -1, -1, -1)
        lo = [m*v for m, v in zip(g, u)]
        assert sum(a*b for a, b in zip(u, lo)) == 1
        k0, f = abs(draw()), C-1
        for i, j in product(range(4), repeat=2):
            tr = F(g[i] if i == j else 0)
            dvol = -tr/2
            dnorm2 = -lo[i]*lo[j]
            derivative = f*k0*(dvol-dnorm2)/2
            stress = f*k0*(lo[i]*lo[j]-tr/2)
            assert 2*derivative == stress

        # Frozen rest-frame quadratic form. Target frame a=(a,0),
        # B w=(0,b), e.w=p, |w|^2 = p^2+u^2+v^2.
        a, b, h, j, p, u, v = (draw() for _ in range(7))
        mag = p*p+u*u+v*v
        for z in (F(-1), F(1), 1+abs(draw()), -1-abs(draw())):
            raw = z*z*(h*h+(j+b)**2+a*a*mag)-2*z*p*a*h
            completed = (z*h-p*a)**2+z*z*(j+b)**2+a*a*(z*z*mag-p*p)
            assert raw == completed and raw >= 0

    assert F(31, 32)*F(2, 9)/20 > F(1, 100)
    assert F(2, 5)-F(3, 16) > F(1, 5)
    print("72 exact rational jet pairs, stress balances and wave-speed identities")
    print("1152 metric-variation entries and 288 frozen symbol identities")


def run(N, r, I, Ir, factor, mode="kinetic"):
    coeff, deriv = 2+sin(I-0.5), cos(I-0.5)
    C, D, dc, dd = {
        "kinetic": (coeff, 1., deriv, 0.),
        "spatial": (1., 1/coeff, 0., -deriv/coeff**2),
        "signed": (1., 1., 1., 1.)
    }[mode]
    e = 0.25+(I*I+Ir*Ir)/2
    dx, dy = sqrt((1-r)/2), sqrt(r/(2*C))
    # State = x, x', y, y', sigma, proper time, integral t*y'^2,
    # integral t*N^2 S^2.
    q = (0., dx, 0., dy, 0., 0., 0., 0.)
    rt2 = sqrt(2)

    def rhs(t, state):
        x, v, y, w, sigma, _, _, _ = state
        a, b = rt2*x, rt2*y
        sx, sy = sinh(a)/rt2, sinh(b)/rt2
        ax = -v/t-N*N*sx*cosh(a)
        ay = -w/t-D*N*N*sy*cosh(b)/C
        ds = (e-0.25)/t+t*(v*v+C*w*w+N*N*(sx*sx+D*sy*sy))/2
        return v, ax, w, ay, ds, exp(sigma), t*w*w, t*N*N*sy*sy

    # Classical RK4. The two fixed gates are t=3/2 and t=2.
    steps = N*factor
    h = 1/steps
    result = []
    for i in range(steps):
        t = 1+i*h
        k1 = rhs(t, q)
        k2 = rhs(t+h/2, [z+h*k/2 for z, k in zip(q, k1)])
        k3 = rhs(t+h/2, [z+h*k/2 for z, k in zip(q, k2)])
        k4 = rhs(t+h, [z+h*k for z, k in zip(q, k3)])
        q = tuple(z+h*(a+2*b+2*c+d)/6
                  for z, a, b, c, d in zip(q, k1, k2, k3, k4))
        if i+1 in (steps//2, steps):
            T = 1+(i+1)*h
            _, _, _, _, sigma, tau, kin, grad = q
            defect = (e-0.25)*log(T)+(T-1)/4-sigma
            assert -1e-10 <= defect <= 45/(64*N*N)
            phase = (dc*kin-dd*grad)/2
            limit = (dc/C-dd/D)*r*(T-1)/8
            assert abs(phase-limit) < 1/N
            if mode == "kinetic":
                assert r/100 <= phase <= 3*r/14
                invfreq = sqrt(C)/N
                assert abs(kin-dy*dy*(T-1)/2) <= dy*dy*(invfreq/2+invfreq**2)+1e-12
            if mode == "signed":
                assert abs(2*phase) <= dy*dy/N+1.5*dy**4/N**2
            result.append((phase, sigma, tau))
    return result


def regress():
    for N, r, I in product((8, 16, 32), (0, .125, .5, 1), (.25, .5, .75)):
        run(N, r, I, I, 96)
    for I, Ir, trigger in product((.45, .5, .55), (.45, .5, .55), (.24, .26)):
        assert 1.5 <= exp(trigger/Ir) <= 2
    print("36 mixed or pure runs, 2 gates each, action interval endpoints and centre")
    print("I=Ir=1/2, r=1 compared with r=0, equal initial total excitation")
    print("C=2 kinetic sensor. Last two columns are separate C=1 experiments.")
    print("    N   phase(1.5)     phase(2)    N^2 dSigma      N^2 dTau  spatial(2)  signed(2)")
    worst = 0
    for N in (8, 16, 32, 64, 128, 256, 512):
        rows = []
        for factor in (96, 192):
            g = run(N, 0., .5, .5, factor)
            m = run(N, 1., .5, .5, factor)
            a = run(N, 1., .5, .5, factor, "spatial")
            s = run(N, 1., .5, .5, factor, "signed")
            assert abs(s[1][1]-g[1][1]) < 1e-12
            delta = [b-a for a, b in zip(g[1], m[1])]
            assert abs(delta[1]) <= 45/(64*N*N)
            assert abs(delta[2]) <= 45/(32*N*N)
            rows.append([m[0][0], m[1][0], *delta[1:], a[1][0], s[1][0]])
        worst = max(worst, max(abs(x-y) for x, y in zip(*rows)))
        early, final, ds, dtau, spatial, signed = rows[1]
        print(f"{N:5d} {early:12.8f} {final:12.8f} {N*N*ds:13.7f} "
              f"{N*N*dtau:13.7f} {spatial:11.7f} {signed:11.7f}")
    print("Largest unscaled step-doubling difference in table", f"{worst:.3g}")
    assert worst < 1e-7
    print("Limiting phases 0.03125 and 0.06250. Signed control tends to zero.")
    print("All checks passed. Numerical values are regressions, not error certificates.")


if __name__ == "__main__":
    checks()
    regress()
