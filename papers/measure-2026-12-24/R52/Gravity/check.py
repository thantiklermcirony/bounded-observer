"""R52 homogeneous transfer. Run with Python 3, no dependencies."""
from fractions import Fraction as Q
from math import pi, sqrt, sin, asin

if not __debug__:
    raise RuntimeError("Enable assertions for this check")

# Exact arithmetic for the three-reading discriminator.
# pi < 22/7, sqrt(5) < 9/4, exp(x) <= 1/(1-x) for 0 <= x < 1.
pi_hi = Q(22, 7)
B, delta = Q(25, 24), Q(7, 100)
assert 1 / (1 - pi_hi / 80) < B
assert Q(9, 4) * pi_hi**2 / 320 < delta
left = (Q(2, 5) + 4 / (5 * pi_hi)) / B**3 - delta
right = (Q(2, 5) - 4 / (5 * pi_hi)) * B**3 + delta
assert left > Q(1, 2) and right < Q(1, 4)
assert (1 - B / 4) / B**4 > Q(1, 2)
assert 3 / (200 * B**2) > Q(1, 80)
assert Q(320, 3000) < min(left-right, (1 - B/4)/B**4 - Q(1, 2))
print("Rational inequalities for the two secants of F/E_i")
print("first >", left, "  second <", right)
print("increase in volume-averaged 3v_i p / (H0 E_i) >",
      (1 - B / 4) / B**4 - Q(1, 2))

# The high-frequency parameters in the main transfer example.
def launch_bounds():
    rho, e, w = Q(1, 2), Q(1, 50), 10**6
    g2 = (1-e**2-rho)**2 + 4*e**2
    gmin, gmax = Q(1, 2), Q(51, 100)
    assert gmin**2 < g2 < gmax**2
    hmax, bmax, err = Q(9, 4), Q(25001, 25000), Q(3, 10000)
    umax = 5*pi_hi / (2*gmin)
    assert 1 / (1-hmax*umax/w) < bmax
    assert (1+e**2)*hmax*umax**2/(2*w) < err
    low = rho * ((4*e**2/gmax**2)*(Q(1, 2)+1/pi_hi)/bmax**3 - err)
    high = rho * ((4*e**2/gmin**2)*(Q(1, 2)-1/pi_hi)*bmax**3 + err)
    assert low > Q(23, 10000) and high < Q(75, 100000)
    assert (1-bmax*Q(75, 100000))/bmax**4 > Q(999, 1000)
    assert 2*3/(gmax*w*bmax**2) > Q(1, 100000)
    assert Q(400000, 10**9) < min(low-high, Q(999, 1000)-(1-low))
    print("\nHigh-frequency launch, 0 < lambda <= 1, rational checks")
    print("D1 > 0.0023, D2 < 0.00075, W1 < 0.9977, W2 > 0.999")
    print("Both exclusions survive absolute errors <= 1e-9 in each F at fixed scales.")


launch_bounds()

# Replicated independent two-state cells. omega = E_i = 200, lambda = 1.
# Time u = omega*sigma. Remove the common phase from R/omega = I + X.
omega = 200
T = pi / sqrt(5)


def energy(b, L, S):
    m = abs(S)**2
    r = abs(L + S)**2
    F = b * m + r
    h = sqrt((1 + b**-3)**2 + F / b**4)
    return m, r, F, h


def rhs(state):
    b, L, S, integral = state
    m, _, _, h = energy(b, L, S)
    db = b * h / omega
    return db, -1j * S / b, -1j * (S + L / b), m * db


def add(x, k, dt):
    return tuple(y + dt * v for y, v in zip(x, k))


def step(y, dt):
    k1 = rhs(y)
    k2 = rhs(add(y, k1, dt / 2))
    k3 = rhs(add(y, k2, dt / 2))
    k4 = rhs(add(y, k3, dt))
    return tuple(a + dt * (v + 2*w + 2*x + z) / 6
                 for a, v, w, x, z in zip(y, k1, k2, k3, k4))


def run(n):
    y = 1., 1.+0j, 0j, 0.
    norm_error = work_error = 0.
    rows = []
    for i in range(1, 5*n + 1):
        y = step(y, T / (2*n))
        b, L, S, integral = y
        m, r, F, h = energy(b, L, S)
        norm_error = max(norm_error, abs(m + abs(L)**2 - 1))
        work_error = max(work_error, abs(F - 1 - integral))
        assert 1 - 1e-8 <= F <= b + 1e-8
        theta = asin(min(sqrt(m), 1.))
        assert integral + 1e-8 >= (theta / 2 - sin(2*theta) / 4) / omega
        if i % n == 0:
            # Recover from b,h only, independently of the quadrature.
            recovered = b**4 * (h**2 - (1+b**-3)**2)
            assert abs(recovered - F) < 1e-12
            rows.append((i / (2*n), b, h, recovered, m, r, r/b**4))

    def secant(a, c):
        return (c[3]-a[3]) / (c[1]-a[1])

    s1 = secant(rows[0], rows[2])
    s2 = secant(rows[2], rows[4])
    assert s1 > float(left) and s2 < float(right)
    return rows, s1, s2, norm_error, work_error


if __name__ == "__main__":
    print("\nRK4, omega=200, lambda=1")
    print("steps      secant 1        secant 2      max norm err  max work err")
    for n in (64, 128, 256, 512):
        rows, a, c, ne, we = run(n)
        print(f"{5*n:5d}   {a:.11f}   {c:.11f}       {ne:.2e}      {we:.2e}")
    assert ne < 1e-11 and we < 1e-11
    print("\n u/T       b             h            F/E_i         m/E_i         r/E_i       r/(E_i b^4)")
    for row in rows:
        print(f"{row[0]:4.1f}   " + "   ".join(f"{v:.9f}" for v in row[1:]))
    (x, fx), (y, fy), (z, fz) = ((row[1], row[3]) for row in rows[::2])
    p1 = 3 * (fx/x - fy/y) / (y**3 - x**3)
    p2 = 3 * (fy/y - fz/z) / (z**3 - y**3)
    assert p1 < 0.5 and p2 > float((1 - B/4) / B**4)
    epsilon = (a-c) / (2/(y-x) + 2/(z-y))
    ep = (p2-p1) / (3*(1/x + 1/y)/(y**3-x**3) + 3*(1/y + 1/z)/(z**3-y**3))
    print(f"\nVolume-averaged scaled pressures: {p1:.9f}  {p2:.9f}")
    print("Equal absolute F/E_i error thresholds at exact scales")
    print(f"  rest secants {epsilon:.9f}, pressure averages {ep:.9f}")
    print("Separate ring example, per-cell energy variance at launch")
    # Full one-body trace Tr(P R^2)-Tr(P R P R), restricted to the L block.
    N = 8
    R = [[Q(3) if i == j else Q(1, 2) if (i-j) % N in (1, N-1)
          else Q(0) for j in range(N)] for i in range(N)]
    for signs, target in (("++++++++", 0), ("+-+-+-+-", Q(1, 2))):
        first = sum(x*x for row in R for x in row)
        second = sum(R[i][j]**2 for i in range(N) for j in range(N)
                     if signs[i] == signs[j])
        v = (first-second) / N
        assert v == target
        print(signs, v)
