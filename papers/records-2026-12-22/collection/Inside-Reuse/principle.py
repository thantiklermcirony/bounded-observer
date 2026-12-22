"""Principle.md. Deterministic standard-library checks of the spectral formulas."""
from cmath import exp
from math import acos, cos, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def near(x, y, tol=1e-10):
    assert abs(x-y) < tol, (x, y)


def average(seq):
    values = list(seq)
    return sum(values)/len(values)


def cost(A, c):
    return average(acos(a*c)**2 for a in A)


def optimum(A):
    def derivative(c):
        def term(a):
            x = c*a
            if x == 1:
                return -2*a
            if x == -1:
                return -a*float("inf")
            return -2*a*acos(x)/sqrt(1-x*x)
        return average(term(a) for a in A)
    if not any(A):
        return 0.0  # All c minimize here.
    if derivative(1) <= 0:
        return 1.0
    if derivative(-1) >= 0:
        return -1.0
    lo, hi = -1., 1.
    for _ in range(64):
        mid = (lo+hi)/2
        if derivative(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def analyze(name, A):
    c = optimum(A)
    best = cost(A, c)
    assert all(cost(A, i/400) >= best-1e-12 for i in range(-400, 401))
    beta = acos(c)
    all_modes = []
    for a in A:
        theta = acos(c*a)
        imbalance = 0 if theta == 0 else a*sin(beta)/sin(theta)
        assert abs(imbalance) <= 1+1e-12
        # One or two frequencies of the actual step, in H sign convention.
        spectrum = [((1+s*imbalance)/2, beta-s*theta) for s in (1, -1)]
        all_modes.extend(spectrum)
        F = [sum(w*exp(-1j*n*z) for w, z in spectrum) for n in range(17)]
        near(F[0], 1)
        near(F[1], a)
        near(F[2], a*a-exp(-2j*beta)*(1-a*a))
        for n in range(1, 16):
            near(F[n+1], 2*c*exp(-1j*beta)*a*F[n]-exp(-2j*beta)*F[n-1])
        if a == A[0]:
            first = F[2]
    mean = sum(w*z for w, z in all_modes)/len(A)
    var = sum(w*(z-mean)**2 for w, z in all_modes)/len(A)
    near(mean, beta)
    near(var, best)
    print(f"{name:16} {c: .8f}  {best:.8f}  {cost(A, 1):.8f}  "
          f"{first.real: .8f}{first.imag:+.8f}i")


def operator_counterexample():
    theta, alpha, beta = pi/3, pi/4, pi/6
    w = sin(beta)/(sin(alpha)+sin(beta))
    a = w*exp(1j*alpha)+(1-w)*exp(-1j*beta)
    b = w*exp(2j*alpha)+(1-w)*exp(-2j*beta)
    near(a.imag, 0)
    assert acos(a.real) < theta and max(alpha, beta) < theta
    assert b.real > 2*a.real*a.real-1
    print(f"\nSame optimal operator cap {theta:.8f} for both steps.")
    print(f"Second mode A={a.real:.8f}  Chebyshev F2={2*a.real**2-1:.8f}"
          f"  rival F2={b.real:.8f}{b.imag:+.8f}i")


def sharpness(a, h, count=2000):
    """Integrate the squared speed of the corrected two-column path."""
    theta = acos(a)
    def speed2(t):
        u, v = sin((1-t)*theta)/sin(theta), sin(t*theta)/sin(theta)
        du, dv = -theta*cos((1-t)*theta)/sin(theta), theta*cos(t*theta)/sin(theta)
        total = 0.0
        for sign in (-1, 1):
            z = a+sign*h*h/(1+sign*a)
            norm2 = u*u+v*v+2*z*u*v
            inner = u*du+v*dv+z*(u*dv+v*du)
            vel2 = du*du+dv*dv+2*z*du*dv
            total += (1+sign*a)*(vel2/norm2-(inner/norm2)**2)/2
        return total

    def integrate(fn):
        return (fn(0)+fn(1)+sum((4 if i % 2 else 2)*fn(i/count)
                                  for i in range(1, count)))/(3*count)
    driven = integrate(lambda t: sqrt(speed2(t)))**2-theta**2
    stationary = (acos(a-h)**2+acos(a+h)**2)/2-theta**2
    delta = 4*h*h
    assert driven+1e-14 >= delta*delta/48
    assert stationary+1e-14 >= delta/12
    print(f"{h:7.4f}  {delta:.7f}  {driven:.9g}  {driven/h**4:.6f}"
          f"  {stationary/h**2:.6f}")


if __name__ == "__main__":
    print("case             optimal c    min L^2    cost(c=1)  first-mode F2")
    analyze("positive", (1., .8, .2))
    analyze("with zero", (1., .8, 0.))
    analyze("balanced signs", (.8, -.8))
    analyze("unequal signs", (.95, -.65))
    analyze("all zero", (0.,))
    operator_counterexample()
    print("\nDriven path quadrature at a=0.5. Delta is the return excess.")
    print("      h  Delta      excess         excess/h^4  static/h^2")
    for j in range(4):
        sharpness(.5, .2/2**j)
    print("All checks passed.")
