"""Static fluid and neutral translation. Stdlib. See MetricBody.md."""
from fractions import Fraction as F
from math import exp, fsum


def margins():
    c, k, m = F(1, 6), F(1, 2), 38
    R, L = 1, F(1, 100)
    assert 2*L**2*R**2/3 < 1 and m-k**2/c >= 36
    assert 1-L*R >= F(99, 100) and F(1, 3)-L*R/3 >= F(1, 4)
    # Coefficients [1, div, quadratic determinant, div^2, speed^2].
    volume = [1, 1, 1, 0, 0]
    gas = [1, -F(1, 3), -F(1, 3), F(2, 9), -F(2, 3)]
    assert [p+3*q for p, q in zip(volume, gas)] == [4, 0, 0, F(2, 3), -2]
    for density in (F(1), F(2), F(37, 29)):
        rho, p = 1+3*density**4, density**4-1
        assert -rho+3*p == -4 and rho+p == 4*density**4
    print("Rational checks: determinant, trace, contraction, spring and radial margins pass")


def solve(n, L):
    # Dimensionless R=1. Integrate x^2 w(x) exactly on each cell for
    # piecewise constant midpoint w, then integrate u=s0' backwards.
    dr = 1/n
    r = [j*dr for j in range(n+1)]
    h = [0.]*(n+1)

    def gradient(h):
        acc = 0.
        u = [0.]
        for j in range(1, n+1):
            acc += exp(2*(h[j]+h[j-1]))*(r[j]**3-r[j-1]**3)/3
            u.append(L**2*acc/r[j]**2)
        return u

    for _ in range(40):
        u = gradient(h)
        new = [0.]*(n+1)
        for j in reversed(range(n)):
            new[j] = new[j+1]-dr*(u[j]+u[j+1])/2
        delta = max(abs(a-b) for a, b in zip(h, new))
        h = new
        if delta < 1.e-16:
            break
    else:
        raise AssertionError("background iteration")
    u = gradient(h)
    assert -L**2/6 <= h[0] < 0 and h[-1] == 0
    assert all(0 < a <= L**2*b/3*(1+1e-13) for a, b in zip(u[1:], r[1:]))
    # Independent energy integral. Outside u=u_R/r^2. The jump of u'
    # supplies the term at the surface required by the translation mode.
    energy = [0.]
    for t, v, z in zip(r[1:], u[1:], h[1:]):
        w = exp(4*z)
        slope = L**2*w - 2*v/t
        energy.append(t**2*slope**2+(2+4*L**2*t**2*w)*v**2)
    inside = dr*(fsum(energy[:-1])+energy[-1]/2)
    outside = 2*u[-1]**2
    surface = L**2*u[-1]
    assert inside > 0 and 0 < outside < surface
    rel = abs(inside+outside-surface)/surface
    return h[0], u[-1], rel


if __name__ == "__main__":
    margins()
    for L in (0.01, 0.4):
        # Both loads are contractive. The larger only checks the static identity.
        a, b, err1 = solve(1000, L)
        c, d, err2 = solve(2000, L)
        assert abs(a-c)+abs(b-d) < 1e-6*L**2
        assert err2 < err1/3 < 1e-6
        print(f"lambda R={L:g}  h(0)={c:.7g}  R s0'(R)={d:.7g}")
        print(f"translation identity, relative residual 1000/2000 cells: {err1:.3g} / {err2:.3g}")
    print("No nonlinear time evolution or measurement data.")
