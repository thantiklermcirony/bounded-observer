"""R52 expanding branch. Python 3 and NumPy, assertions enabled.

Exact rational bounds first. The separate small spin checks form the
square root in the physical basis and rotate to the moving eigenbasis.
They check algebraic identities, without a many-particle time integration.
"""
from fractions import Fraction as F
from math import comb, sqrt, atan2, cos, sin
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

OMEGA = 10**6


def certificates():
    e, r, a = F(1, 50), F(1, 2), F(".56")
    v = 1 + e*e
    gmin = 2*e*r/v
    # g^2 = (v x - r)^2 + 4 e^2 r x. Hence theta' <= 1/(4e).
    rate = 1/(4*e)
    comm = F(22, 7)*rate/(4*OMEGA)
    assert comm < F(".000020")
    # d(x/g^3)/dx has the sign of r^2 + r(1-e^2)x - 2v^2 x^2.
    assert r*r > 0 and r*r + r*(1-e*e) - 2*v*v < 0
    assert (12 + 3*(r+v) + v)/2 < 9
    assert (1-e*e)*a-r > F(".059")
    C = F(0)
    for name, top, gap, f, h in (
            ("high", F(1), F(".059"), F(".000049"), F("2.35")),
            ("low", a, gmin, F(".000702"), F("1.26"))):
        raw = e*r*top/(OMEGA*gap**3)
        assert raw < f
        assert (1+top**3)**2 + top**3*(r+v*top) < h*h
        C += f*(2*h+3*top**3)
        print(f"{name} x piece, f <= {float(raw):.12g} < {float(f):.9g}")
    print(f"theta' <= {float(rate)}, integrated commutator <= {float(comm):.12g}")
    print(f"Endpoint and variation budget <= {C} = {float(C):.12g}")
    c, remainder = F(".0026"), F(".000020")
    assert C < c
    # p0 = (1 - d/g(1))/2. Both sides are positive before squaring.
    d = 1-e*e-r
    pmin, pmax = F(".00158"), F(".0016")
    assert d > 0 and (1-2*pmax)**2 < d*d/(d*d+4*e*e) < (1-2*pmin)**2
    z = F(".044")
    rhs = pmax + 2*c*z + remainder
    assert z > c and rhs < z*z
    jinv = F(1, 10000)  # upper bound on 1/sqrt(J), J >= 10^8
    err = pmax-pmin + F(".04")*jinv + (2*z+jinv)*c + remainder
    assert err < F(".00028")
    print(f"At z = 0.044, RHS <= {float(rhs):.10g} < {float(z*z):.10g}")
    print(f"J >= 10^8, state-norm bound <= {float(err):.10g}")
    # Same proof with less rounding. The local certificate can keep its
    # more conservative hypothesis even if this check is omitted.
    lo, hi = F(".00159489"), F(".00159490")
    assert (1-2*hi)**2 < d*d/(d*d+4*e*e) < (1-2*lo)**2
    c, remainder, z = F(".0025162"), F(".000009822"), F(".04266")
    assert C < c and comm < remainder
    assert z > c and hi + 2*c*z + remainder < z*z
    err = pmax-lo + F(".04")*jinv + (2*z+jinv)*c + remainder
    assert err < F(".000234")
    print(f"Less rounding gives z < {float(z):g} and state-norm bound < {float(err):.12g}.")


def power(U, n):
    A = np.ones((1, 1), complex)
    for _ in range(n):
        A = np.kron(A, U)
    return A


def test(n, x, load, rng):
    e, r = .02, .5
    I = np.eye(2**n)
    X, Y = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]])

    def site(B, i):
        return np.kron(np.kron(np.eye(2**i), B), np.eye(2**(n-1-i)))

    def total(B):
        return sum(site(B, i) for i in range(n))

    T = np.array([[x, e*x], [e*x, r+e*e*x]])
    detuning = T[0, 0] - T[1, 1]
    theta = .5*atan2(2*e*x, detuning)
    Q = np.array([[cos(theta), -sin(theta)], [sin(theta), cos(theta)]])
    lo, hi = np.linalg.eigvalsh(T)
    gap = hi-lo
    rate, f = e*r*x/gap**2, e*r*x/(OMEGA*gap**3)
    c = np.arange(n+1)/n
    h = np.sqrt((1+x**3)**2 + load*x**3*((1-c)*hi+c*lo))
    avg = (h[:-1]+h[1:])/2
    weight = f*avg
    count = np.array([j.bit_count() for j in range(2**n)])
    A = np.diag(count/n)
    B = np.zeros_like(I, dtype=complex)
    for i in range(n):
        excluded = count - ((np.arange(len(count)) >> (n-1-i)) & 1)
        B += site(Y, i)*weight[excluded]/n

    # Compute the square root independently in the physical L,S basis.
    arg = (1+x**3)**2*I + (load*x**3/n)*total(T)
    ev, V = np.linalg.eigh(arg)
    coeff = 2*n*OMEGA/(load*x**3)
    root = (V*np.sqrt(ev)) @ V.T
    U = power(Q, n)
    D = U.T @ root @ U
    root_err = np.max(abs(D-np.diag(h[count])))
    # Subtract a common scalar. Independently rationalize the analytic gaps.
    D = coeff * (D - h[0]*I)
    stable = -2*OMEGA*gap*np.arange(n+1)/(h[0]+h)
    gap_err = np.max(abs((stable[:-1]-stable[1:])*avg/(OMEGA*gap)-1))
    Xsum, Ysum = total(X), total(Y)
    conn = -1j * Q.T @ (rate*np.array([[-sin(theta), -cos(theta)],
                                         [cos(theta), -sin(theta)]]))
    assert np.max(abs(conn+rate*Y)) < 2e-14

    def comm(L, R):
        return L @ R - R @ L

    target = rate*Xsum/n
    sign_err = np.max(abs(1j*comm(-rate*Ysum, A)+target))/rate
    # The independently diagonalized root has roundoff amplified by coeff.
    dyn_err = np.max(abs(1j*comm(D, B)-target))/rate
    assert np.max(abs(1j*comm(np.diag(stable[count]), B)-target))/rate < 1e-12
    scale = f*load*x**3*gap/2
    remainder = np.linalg.norm(comm(Ysum, B), ord=2)/scale
    assert remainder <= (n-1)/n + 1e-10

    # Direct projection onto normalized equal-weight Hamming shells.
    shells = np.eye(n+1)[count]/np.sqrt([comb(n, j) for j in range(n+1)])
    k = np.arange(n)
    upper = -1j*weight*np.sqrt((n-k)*(k+1))/n
    Bs = np.diag(upper, 1) + np.diag(upper.conj(), -1)
    shell_err = np.max(abs(B @ shells-shells @ Bs))/max(weight)
    start = U.T[:, 0]
    p0 = sin(theta)**2
    exact = sqrt((p0-.0016)**2+p0*(1-p0)/n)
    assert abs(np.linalg.norm((A-.0016*I) @ start)-exact) < 1e-13
    for _ in range(5):
        w = rng.normal(size=n+1) + 1j*rng.normal(size=n+1)
        v = shells @ (w/np.linalg.norm(w))
        z = sqrt(np.vdot(v, A @ v).real)
        assert abs(np.vdot(v, B @ v)) <= (2*z+1e-13)*max(weight)
        assert np.linalg.norm(B @ v) <= (2*z+1/sqrt(n)+1e-13)*max(weight)
    return root_err, gap_err, sign_err, dyn_err, shell_err, remainder


if __name__ == "__main__":
    certificates()
    rng = np.random.default_rng(52128)
    cases = [test(n, x, load, rng) for n in range(1, 7)
             for x in (1., .56, .50, .47, .25) for load in (.25, 1.)]
    errors = np.max(cases, axis=0)
    assert np.all(errors[:5] < [1e-12, 1e-12, 1e-12, 1e-9, 1e-12])
    print("Full tensor matrices, J=1..6, 60 cases, 300 symmetric test states.")
    for name, value in zip(("Square root absolute error", "Relative neighboring-gap error",
                            "Rotation commutator error / theta'",
                            "Root commutator error / theta'", "Symmetric action error / max weight",
                            "Commutator norm / bound before dropping load"), errors):
        print(f"{name}: {value:.6g}")
    print("All checks passed. These are local matrix tests and rational certificates.")
