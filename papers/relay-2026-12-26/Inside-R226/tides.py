"""R226 Tides. Synthetic optical data, double precision, NumPy, no file writes."""
from math import acosh, cos, sin, pi, exp, log, sqrt
import numpy as np


I = np.eye(2)
inv = np.linalg.inv
det = np.linalg.det


def norm(A):
    return np.linalg.norm(A, 2)


def tf(A):
    return (A + A.T - np.trace(A)*I)/2


def rotate(a):
    return np.array([[cos(a), -sin(a)], [sin(a), cos(a)]])


def distance(A, B):
    return acosh(max(1., np.trace(inv(A) @ B)/2))


def check_triangle():
    # Constant H=1, three shape samples. Any fixed input calibration L
    # cancels. A scalar Ricci term may supply the required beam area.
    tide = .6
    L = np.array([[1., .45], [-.25, 1.5]])
    points = []
    for t in (0., .5, 1.):
        f = tide*t*(1-t)
        S = np.diag([exp(f), exp(-f)])
        points.append(L.T @ S @ L/abs(det(L)))
    A, B, C = points
    assert norm(A-C) == 0.
    certified = 4*distance(A, B)
    assert abs(certified-tide) < 1.e-12
    radius = .002
    print(f"Three cuts: exact lower bound {certified:.6g},"
          f" radius {radius} leaves {certified-8*radius:.6g}")


def tidal(u):
    # Optical profile of a plane wave. The axes rotate along the ray.
    a = .25 + .18*u
    b = -.32 + .23*u*u
    return np.array([[a, b], [b, -a]]) + (.19 + .12*sin(2*u))*I


def integrate(start, end, steps=256):
    # Independent forward or backward RK4 integration for a vertex beam.
    step = (end-start)/steps
    D = np.zeros_like(I)
    V = np.sign(step)*I
    for j in range(steps):
        t = start+j*step
        T0 = tidal(t)
        T1 = tidal(t+step/2)
        T2 = tidal(t+step)
        d1, v1 = V, -T0 @ D
        d2, v2 = V + step*v1/2, -T1 @ (D + step*d1/2)
        d3, v3 = V + step*v2/2, -T1 @ (D + step*d2/2)
        d4, v4 = V + step*v3, -T2 @ (D + step*d3)
        D += step*(d1 + 2*d2 + 2*d3 + d4)/6
        V += step*(v1 + 2*v2 + 2*v3 + v4)/6
    return D


def beam(t):
    # t is not affine. Cameras at different cuts have arbitrary rotations
    # and different units. No such factors are supplied to the inversion.
    u, speed = t + .15*t*t, 1 + .30*t
    D = integrate(0., u)
    backward = integrate(u, 0.)/speed
    assert norm(D.T - speed*backward) < 2.e-10
    R = rotate(.27*t*t)
    unit = exp(.4*cos(11*t) + .8*t)
    F, G = unit*R @ D, backward @ R.T/unit
    M = F/sqrt(abs(det(F)))
    H = sqrt(abs(det(F)*det(G)))
    assert abs(H - abs(det(D))/speed) < 1.e-9
    return M, M.T @ M, log(H)


def invert(rows, h, delta=0., smooth=(0., 0., 0.)):
    # Triples of M, S, log H for the left, central and right cut.
    (unused, Sl, ll), (M, S, unused), (unused, Sr, lr) = rows
    P, U = (Sr-Sl)/(2*h), (Sr+Sl-2*S)/(h*h)
    q = (lr-ll)/(2*h)
    X, N = inv(S), inv(M)
    Z = U - P @ X @ P + q*P
    estimate = tf(-N.T @ Z @ N/2)
    omitted = tf(-N.T @ (Z-q*P) @ N/2)
    c3, c4, cl = smooth
    e1, e2 = c3*h*h/6 + delta/h, c4*h*h/12 + 4*delta/(h*h)
    el = cl*h*h/6 + delta/h
    x, n, p = norm(X), norm(N), norm(P)
    assert max(x, n)*delta < 1
    xp, np_ = x/(1-x*delta), n/(1-n*delta)
    ez = e2 + e1*xp*(2*p+e1) + p*p*x*xp*delta + (p+e1)*el + abs(q)*e1
    bound = (np_**2*ez + (n+np_)*n*np_*delta*norm(Z))/2
    return estimate, omitted, bound


def check_beam():
    t = .9
    R = rotate(.27*t*t)
    target = (1+.3*t)**2*R @ tf(tidal(t+.15*t*t)) @ R.T
    errors = []
    center = beam(t)
    for h in (.12, .06, .03, .015):
        rows = [beam(t-h), center, beam(t+h)]
        W, omitted, _ = invert(rows, h)
        errors.append(norm(W-target))
    assert all(3.8 < x/y < 4.2 for x, y in zip(errors, errors[1:]))
    assert errors[-1] < .001 and norm(omitted-target) > .1
    print("Rotating beam errors (h=.12 halved):", *(f"{x:.5g}" for x in errors))
    print(f"Error without log H at last cut: {norm(omitted-target):.6f}")


def check_certificate():
    # An interval away from the vertex. S=diag(exp(2t),exp(-2t)),
    # H=exp(3t), M=diag(exp(t),exp(-t)). Target at t=0.
    h, delta = .04, 1.e-6
    rows = []
    for t, sign in zip((-h, 0., h), (1, -1, 1)):
        M = np.diag([exp(t), exp(-t)])
        perturbation = sign*delta*np.diag([1., -1.])
        rows.append((M + perturbation, M.T @ M + perturbation, 3*t+sign*delta))
    W, _, bound = invert(rows, h, delta, (8*exp(2*h), 16*exp(2*h), 0.))
    err = norm(W - np.diag([-3., 3.]))
    assert err <= bound < .02
    print(f"Noisy stencil: error {err:.6g} <= bound {bound:.6g}")


def weyl(Q):
    # Build all 256 entries separately from electric and magnetic parts.
    E, B = Q.real, -Q.imag
    C = np.zeros((4,)*4)
    eps = np.cross(np.eye(3)[:, None], np.eye(3)[None, :])
    C[0, 1:, 0, 1:] = E
    C[1:, 0, 0, 1:] = C[0, 1:, 1:, 0] = -E
    C[1:, 0, 1:, 0] = E
    mixed = np.einsum("ija,ak->ijk", eps, B)
    C[1:, 1:, 0, 1:] = mixed
    C[1:, 1:, 1:, 0] = -mixed
    C[0, 1:, 1:, 1:] = mixed.transpose(2, 0, 1)
    C[1:, 0, 1:, 1:] = -mixed.transpose(2, 0, 1)
    C[1:, 1:, 1:, 1:] = -np.einsum("ija,klb,ab->ijkl", eps, eps, E)
    assert np.max(abs(C + C.transpose(0, 3, 1, 2) + C.transpose(0, 2, 3, 1))) < 1.e-12
    assert np.max(abs(np.einsum("a,abad->bd", [-1, 1, 1, 1], C))) < 1.e-12
    return C


def projection(C, z):
    den = 1 + abs(z)**2
    k = np.array([1, 2*z.real/den, 2*z.imag/den, (2-den)/den])
    m = np.array([0, 1-z*z, 1j*(1+z*z), -2*z])/(sqrt(2)*den)
    return np.einsum("abcd,a,b,c,d", C, k, m, k, m)


def recover(values):
    p0, p1, p2, p3, p4 = 4*np.fft.fft(values)/5
    zz, diff = p2/6, (p0+p4)/2
    xx, yy = (diff-zz)/2, (-diff-zz)/2
    xy, xz, yz = (p0-p4)/(4j), (p3-p1)/8, -(p1+p3)/(8j)
    return np.array([[xx, xy, xz], [xy, yy, yz], [xz, yz, zz]])


def check_sky():
    Q = np.array([[1+2j, 4-1j, 3+.4j], [4-1j, .8-.3j, -2j],
                  [3+.4j, -2j, -1.8-1.7j]])
    C = weyl(Q)
    samples = np.array([projection(C, z) for z in np.exp(2j*pi*np.arange(5)/5)])
    Qhat = recover(samples)
    err = np.linalg.norm(Q-Qhat)
    assert err < 1.e-12
    held = -.62+.1j
    assert abs(projection(C, held)-projection(weyl(Qhat), held)) < 1.e-12
    gain = np.linalg.norm(recover(np.ones(5)))
    assert abs(gain-2) < 1.e-12
    print(f"Five directions: Frobenius error {err:.3g}, sharp noise gain {gain:.4g}")


def check_alias():
    # Piecewise compact P(u)=d^5 phi(u/d), phi(x)=x^3(1-x^2)^8 for |x|<1.
    # Finite smoothness suffices for this numerical test. The text gives
    # a smooth bump variant with the same third derivative at the centre.
    x = np.polynomial.Polynomial([0., 1.])
    phi = x**3*(1-x**2)**8
    assert phi.deriv(3)(0.) == 6.
    for order in (0, 1, 2):
        assert max(abs(phi.deriv(order)(np.array([-1., 0., 1.])))) < 1.e-12
    grid = np.linspace(-1., 1., 501)
    for d in (.2, .1, .05):
        t = grid*d
        a = (1+d**4*phi.deriv()(grid))**(-.5)
        # Fixed source at u=-1, target near u=0, affine rate one.
        Dxx = a*(1+t+d**5*phi(grid))
        Dyy = 1+t
        deviation = max(abs(Dxx/Dyy-1))
        tide = d*d*phi.deriv(3)(0.)/4
        assert .02 < deviation/d**4 < 1.
        print(f"Hidden layer d={d:.2f}: shape excursion {deviation:.6g}, tide {tide:.6g}")


def check_focusing():
    # Constant trace-free plane wave profile diag(w^2,-w^2), affine L=1.
    w = 1.7
    nodes, weights = np.polynomial.legendre.leggauss(80)
    u = (1+nodes)/2
    q = u*(1-u)
    vx, vy = w/np.tan(w*u), w/np.tanh(w*u)
    fprime = (vx+vy)/2-1/u
    budget = (weights/2) @ (q*(fprime**2 + (vx-vy)**2/4))
    A = sqrt(np.sin(w)*np.sinh(w))/w
    assert abs(budget + log(A)) < 1.e-11
    cuts = np.array([.2, .45, .72, .91])
    s = np.log(cuts/(1-cuts))
    rapidity = np.log(np.sin(w*cuts)/np.sinh(w*cuts))
    finite = np.sum(np.diff(rapidity)**2/np.diff(s))/4
    assert 0 < finite < budget
    print(f"Null convergence: finite cost {finite:.7g}, -log(area radius ratio) {budget:.7g}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_triangle()
    check_beam()
    check_certificate()
    check_sky()
    check_alias()
    check_focusing()
    print("Tidal checks passed.")
