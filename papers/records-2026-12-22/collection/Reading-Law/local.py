"""Smooth change of a hyperbolic reading metric outside a finite test ball.

Standard Python. Units a = w = b = 1. We check both s = 1 and s = 0.
The expanding sign is used. The opposite sign negates both eigenvalues.
"""

from math import cosh, exp, expm1, sinh, sqrt
from typing import NamedTuple


F = 1.0
A = F + 0.25
B = A + 1
EPS = 1 / (128 * sinh(B)**2)
END = 10


def bump(x):
    """Value and first two derivatives of the compact bump."""
    t = x - A
    if not 0 < t < 1:
        return 0., 0., 0.
    y = 1 / (t * (1-t))
    h = exp(4-y)
    return h, h*y*y*(1-2*t), h*y*y*(y*y-6*y+6)


def base_volume(x):
    if x < .1:
        t = x*x
        return x**3*(1/3 + t*(1/15 + t*(2/315 + t*(1/2835
                           + t*(2/155925 + t*2/6081075)))))
    return (sinh(2*x)-2*x)/4


def root(P):
    """Solve U^4 - U = P^2 on U >= 1 in the test range."""
    U = 1.
    for _ in range(7):
        U -= (U**4-U-P*P)/(4*U**3-1)
    return U


def primitive(values, h):
    """Integrate at even nodes by Simpson's rule with node spacing h."""
    result = [0.]
    for j in range(2, len(values), 2):
        result.append(result[-1] + h*(values[j-2]+4*values[j-1]+values[j])/3)
    return result


class Data(NamedTuple):
    S: float
    W: float
    D: float
    Df: float
    radial: float
    tangent: float
    U: float
    rho: float
    r: float
    p: float
    mu: float
    v: float
    k: float


def metric(n, eps, s):
    # W - W_hyp at half steps, then mu at full steps.
    correction = []
    for j in range(4*n*END + 1):
        f = j/(4*n)
        correction.append(sinh(f)**2 * expm1(2*eps*bump(f)[0]))
    delta = primitive(correction, 1/(4*n))
    vc = sqrt(2/3 + 1 + 5*s*s/27)
    centre = Data(0., 0., 0., 1/3, -1., -1., 1., 2., 0., 1., 0., vc, vc)
    rows = [centre]
    rates = [0.]
    for j in range(1, 2*n*END+1):
        f = j/(2*n)
        h, dh, ddh = bump(f)
        S = sinh(f)*exp(eps*h)
        W = base_volume(f) + delta[j]
        c = cosh(f)/sinh(f) + eps*dh
        dc = -1/sinh(f)**2 + eps*ddh
        D = W/S**2
        Df = 1-2*c*D
        Dff = -2*(dc*D+c*Df)
        U = root(s*D)
        Uf = 2*s*s*D*Df/(4*U**3-1)
        Uff = (2*s*s*(Df**2+D*Dff)-12*U**2*Uf**2)/(4*U**3-1)
        rho = .5 + U**2 + .5/U
        r = S*sqrt(U)
        q = U*c + Uf/2            # p/r
        dq = Uf*c + U*dc + Uff/2
        p = q*r
        rates.append(rho*r*r*p/U)
        if j % 2:
            continue
        mu = rows[-1].mu + (rates[-3]+4*rates[-2]+rates[-1])/(6*n)
        m = mu/r**3
        v = sqrt(q*q-1/r**2+m)
        k = v+(2*U*dq+2/r**2+rho-3*m)/(2*v)
        rows.append(Data(S, W, D, Df, -dc-c*c, 1/S**2-c*c,
                         U, rho, r, p, mu, v, k))
    return rows, delta[-1]


def residuals(rows, n, s):
    """Differentiate sampled data independently on 1/4 <= f <= 10-2/n."""
    checks = [0.]*4
    for i in range(n//4, len(rows)-2):
        y = rows[i]
        def diff(field):
            a, b, c, d = (getattr(rows[i+j], field) for j in (-2, -1, 1, 2))
            return n*((a-d) + 8*(c-b))/12
        errors = (y.U*diff("r")/y.p-1,
                  s*(diff("W")/y.S**2-1),
                  (1-y.p**2-2*y.r*y.U*diff("p"))/y.r**2
                  + y.v**2 + 2*y.v*y.k - y.rho,
                  y.U*diff("v") - y.p*(y.k-y.v)/y.r)
        checks = [max(x, abs(e)) for x, e in zip(checks, errors)]
    return checks


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def expansion_test(n, alpha):
    """Section 7. Homothetic readings, outside the finite-ball minimization."""
    # k = a = w = b = 1, s^2 = 24 alpha and t_* = 6 alpha.
    eps = alpha/(1200*cosh(B)**2)
    fine, _ = metric(2*n, eps, 0.)
    density = [2+12*alpha*y.D**2 for y in fine]
    mass = primitive([rho*y.S**2*y.p for y, rho in zip(fine, density)], 1/(2*n))
    H = sqrt(1 + 2/3 + alpha)
    rows = [fine[0]]
    margins = []
    for i in range(1, len(mass)):
        y, rho = fine[2*i], density[2*i]
        m = mass[i]/y.r**3
        v = sqrt(m-y.tangent)
        re_r = 2*(y.tangent-y.radial)
        k = v+(rho-3*m+re_r)/(2*v)
        rows.append(y._replace(rho=rho, mu=mass[i], v=v, k=k))
        avg = (2*v+k)/3
        deficit = 1-4*y.D**2
        margins.append(2*v*(H-avg)/(alpha*deficit))
        require(0 < avg < H and rho < 2+3*alpha, "Homothetic budget")
    error = max(residuals(rows, n, sqrt(24*alpha)))
    require(min(margins) > .25 and error < 1e-7, "Homothetic constraints or margin")
    print(f"alpha = {alpha:g}, epsilon = {eps:.7g}, H = {H:.9f},"
          f" H-theta(10)/3 = {H-avg:.4g}, max residual = {error:.3g}")


def main():
    print(f"F = {F:g}, shell ({A:g}, {B:g}), epsilon = {EPS:.12g}")
    print("   n   max relative dr   flux error    Hamiltonian     momentum")
    for n in (64, 128, 256, 512, 1024):
        rows, delta = metric(n, EPS, 1.)
        errors = residuals(rows, n, 1.)
        print(f"{n:4d}   " + "  ".join(f"{err:13.4g}" for err in errors))
    require(max(errors) < 1e-7, "Constraint or quadrature residual too large")
    base, _ = metric(n, 0., 1.)
    require(rows[:int(A*n)+1] == base[:int(A*n)+1], "Interior disagreement")
    require(all(y.p >= 1 and y.Df > 0 and 0 <= y.D < .5 for y in rows),
            "Radial monotonicity failed")
    require(all(y.radial < 0 and y.tangent < 0 for y in rows), "Curvature sign")
    require(max(abs(y.U**4-y.U-y.D**2) for y in rows) < 2e-14, "Quartic")
    require(max(abs(y.rho-(.5+(y.U**2+2/y.U+(y.D/y.U)**2)/2))
                for y in rows) < 2e-14, "Direct matter energy")
    peak = rows[int(n*(A+.5))]
    require(abs(peak.radial+1-32*EPS) < 1e-13, "Radial curvature at bump peak")
    require(0 < delta < .01, "Expected positive exterior volume correction")
    ratio = min(rows[i].Df/base[i].Df for i in range(int(B*n), len(rows)))
    print(f"Interior identical through f = {A:g}. Exterior W correction = {delta:.10g}")
    print(f"Smallest sampled exterior D'/D'_hyp = {ratio:.9f}")
    print("    f       K_rad       K_tan      D-D_hyp          D'         rho"
          "          v          b_K")
    for f in (1, 1.5, 1.75, 2.25, 3, 6, 10):
        index = int(n*f)
        y = rows[index]
        print(f"{f:5.2f}  {y.radial:11.7f} {y.tangent:11.7f}"
              f" {y.D-base[index].D:12.4g} {y.Df:11.4g}"
              f" {y.rho:11.7f} {y.v:11.7f} {y.k:11.7f}")
    U = root(.5)
    cap = .5 + U**2 + .5/U
    vlim = sqrt(U*U+cap/3)
    end = rows[-1]
    require(all(y.rho < cap for y in rows), "Density limit")
    require(max(abs(cap-end.rho), abs(vlim-end.v), abs(vlim-end.k)) < 1e-6,
            "End values differ from predicted limits")
    print(f"Limits at infinity, density = {cap:.10f}, v = b_K = {vlim:.10f}")
    control, _ = metric(n, EPS, 0.)
    require(all(y.rho == 2 and y.U == 1 for y in control), "Zero source control")
    require(max(residuals(control, n, 0.)) < 1e-7, "Control residual")
    print("Homothetic expansion optimum")
    for alpha in (.25, 1.):
        expansion_test(n, alpha)
    print("All checks passed, including the zero source control.")


if __name__ == "__main__":
    main()
