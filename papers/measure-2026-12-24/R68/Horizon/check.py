"""Reproduce Horizon with Python 3. Exact certificates use fractions.
The printed quadratures and trajectories are floating-point illustrations.
"""
from fractions import Fraction as F
from math import cos, cosh, exp, factorial, fsum, hypot, isqrt, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

h, Q, mass = F(1, 8), 8192, 8192
grid = 32, 16, 16


def exp_upper(x):
    # Remaining positive terms after degree 10 have ratio <= x/12.
    assert 0 < x < 1
    return sum(x**i / factorial(i) for i in range(11)) + x**11 / factorial(11) / (1-x/12)


def deadline(P):
    assert (9*h)**2 * (P**2 + Q**2) < 6 * P**2 * F(46, 100)**2
    assert exp_upper(F(46, 100)) < F(8, 5)
    return float(9*h) / sqrt(6) * hypot(P, Q) / P


def packet(P):
    # Varying-energy Duhamel estimate from Volume. e >= k, v <= 1.
    k = P*h
    scale = Q**2*h**4/k
    m, n, t = 72*scale, 30*scale, 25*scale
    d1 = 3*F(22, 7)+2*m
    d2 = d1**2+2*n
    d3 = d1**3+6*n*d1+2*t
    z0, z1 = d1+m, d2+m*d1+n
    z2 = d3+m*d2+2*n*d1+t
    return 9/k * (d2+2*z1+z2/k+2*m*z0)


def band_tail(P):
    width = 3*F(22, 7)/h
    dev = 2*P*width + width**2 + Q**2
    return (dev*100/(P**2+Q**2))**2


def tree():
    # Same line -> plane -> volume sweep as Network, using 2.1 slots per hop.
    layers = []
    for dim, length in enumerate(grid):
        for step in range(length-1):
            edges = []
            for i in range(grid[0] if dim > 0 else 1):
                for j in range(grid[1] if dim > 1 else 1):
                    u, v = [i, j, 0], [i, j, 0]
                    u[dim], v[dim] = step, step+1
                    edges.append((tuple(u), tuple(v)))
            layers.append((edges, F(21, 10*length)))
    assert len(layers) == 61
    slots = sum(w for _, w in layers)
    assert slots*3+F(1,10) < 24*F(7, 8) and slots+F(1,10) < 24*(F(17, 2)-F(65, 8))
    assert F(21, 10)*F(99, 100) > 2
    assert F(4,100) + 2/F(99,100) < F(209,100)
    assert F(212,100)/F(99,100) < 3
    assert F(7, 8) + F(1, 16) + F(9, 256) < 1
    assert F(65, 8) - F(1, 16) - F(9, 256) > 8
    for label in range(3):
        origin = (0, 0, 0)
        states = {origin: label}
        for edges, _ in layers:
            assert len({c for uv in edges for c in uv}) == 2*len(edges)
            for u, v in edges:
                assert u in states and v not in states
                states[v] = states[u]
        assert len(states) == 8192 and set(states.values()) == {label}
        for edges, _ in reversed(layers):
            for u, v in edges:
                assert (states.pop(v) - states[u]) % 3 == 0
        assert states == {origin: label}
    print("Grid 32 x 16 x 16, 61 layers, 8191 edges per sweep. Three basis labels restored.")
    print(f"One sweep {float(slots):.6f}, three {float(slots*3):.6f} < 21, return < 9.")


def blocked():
    P = 2**24
    A = deadline(P)
    # V_in=P, a0=256 exactly. Use sqrt(6) < 49/20.
    a = 256
    eta = sqrt(6)*a*a*(exp(2*A)-1)/(2*hypot(P, Q))
    top = F(49, 20)*a*a*(exp_upper(F(92, 100))-1)/(2*P)
    assert a**3 == P and top < F(73, 10000)
    assert top*F(100, 99) < F(74, 10000) < F(1, 32)
    assert band_tail(P) < F(9, 10**7)
    # Flat law, torus antipode D=sqrt(3)/2 > 6/7.
    X2 = F(6, 7)*P/h
    X = isqrt(int(X2))
    min_load = 2*mass*X**3
    assert 49*min_load > 15*(P**2+Q**2)
    assert 49*h**2*min_load > 6*P**2
    # The return-only bound, using exp(A) < 8/5. No preparation constraint.
    assert 64*min_load*F(5, 8)**3 > 50*17*(P**2+Q**2)
    print(f"R67 classical central ray. Full no-load reach {eta:.9f} < 0.0073 < 1/32.")
    print("One-percent squared-energy band. Lost spectral mass < 9e-7. Mode reach < 0.0074.")
    print("At P=2^24 even with J=0, M=8192 exceeds the necessary budget at any launch size.")
    print("Lower factors, deadline %.3f and unlimited %.3f." %
          (49*min_load/(15*(P**2+Q**2)), float(49*h*h*min_load/(6*P**2))))
    print("A fresh remote datum at x=8 violates the late return budget by a factor over 50.")


def feasible():
    P = 2**62
    A = deadline(P)
    a2 = 24*P/h
    upper = isqrt(int(a2))+1
    Jmax = F(mass*upper, 16)
    Lmax = 2*(Jmax*(F(8, 5)*upper)**2+mass*(F(8, 5)*upper)**3)
    assert 289*Lmax < 35*(P**2+Q**2)
    assert Lmax < F(86387, 10**6)*(P**2+Q**2)
    rho = (P**2+(3*F(22, 7)/h)**2+2*Q**2)/(2*a2**3)+Jmax/a2**2+mass*upper/a2**2
    assert rho < F(16, 10**27)
    assert packet(P) < F(5, 10**15)
    assert band_tail(P) < F(2, 10**29)
    a0 = sqrt(a2)
    J = mass*a0/16
    print("P=2^62, N=M=8192, J=M*a0/16, h=1/8, Q=8192.")
    print("a0 %.8g, J %.8g, volume multiplier %.8f." % (a0, J, exp(3*A)))
    print("End load ratio < 0.086387 < 35/289.")
    print("Launch density < 1.6e-26. Homogeneous packet norm error < 5e-15.")
    print("One-percent squared-energy band. Lost spectral mass < 2e-29.")
    eta_upper = F(49,20)*a2*(F(8,5)**2-1)/(2*P)
    serial_lower = 2*F(8192-1,32)
    assert eta_upper < 367 < 511 < serial_lower
    assert 289*Lmax < 35*P**2
    assert P*1024**3 == 2**92 and F(21,10)*8191/16 < 1076 < 9*1024
    print("Single causal round trip needs >= %.4f. Even the no-load flight allowance is < 367."
          % float(serial_lower))
    print("Diagnostic midpoint quadratures in log scale and upper bounds from monotonicity")
    # Speed decreases for x. The conformal rate increases, since L grows at most cubically.
    B = hypot(P, Q)
    for steps in (512, 4096, 32768):
        def rates(alpha):
            a = a0*exp(alpha)
            z = sqrt(6)/sqrt(B*B + 2*J*a*a + 2*mass*a**3)
            return z*P/float(h), z*a*a
        x_rate, eta_rate = zip(*(rates((i+.5)*A/steps) for i in range(steps)))
        x, eta = fsum(x_rate)*A/steps, fsum(eta_rate)*A/steps
        x0, e0 = rates(0)
        xf, ef = rates(A)
        assert x > 8.5 and eta >= 24*x
        print("n=%5d x=%.8f eta=%.8f widths %.3g %.3g" %
              (steps, x, eta, (x0-xf)*A/steps, (ef-e0)*A/steps))


def drift():
    # The envelope covers all laws and launch offsets. Check selective samples too.
    def G(law, s):
        return 1/(cos(s) if law == 1 else cosh(s) if law == -1 else 1)**2
    P = 32*Q
    lo, hi = 1, 1
    for law in (-1, 0, 1):
        for start in (-5-1/16, -4+1/16):
            g0 = G(law, start/8)
            for j in range(-240, 241):
                g = G(law, j/320)
                for load in (0, P**2/16, P**2, P**2*1000):
                    n = 1+Q**2*(g0-g)/P**2
                    d = 1+Q**2*(g0-1)/(P**2+Q**2+load)
                    v = sqrt(n/d)
                    lo, hi = min(lo, v), max(hi, v)
    assert 255/256 < lo <= hi < 257/256
    print("Sampled dy/dx at P=32Q, three laws, four loads [%.9f, %.9f]." % (lo, hi))


if __name__ == "__main__":
    blocked()
    tree()
    feasible()
    drift()
