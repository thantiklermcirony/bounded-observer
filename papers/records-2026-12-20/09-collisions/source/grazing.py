"""Grazing elastic encounters against one common target at rest.

Three momentum coordinates are used. Each reported response is the
pairing of the conserved total momentum p with the change of total
energy current. This pairing needs no length calibration.

The generator chooses coordinates with the target response at zero
momentum equal to the identity. It solves only energy and momentum
conservation. The predicted response never enters the scattering solve.
"""
import csv
import math

import numpy as np


M = 1.4
N = np.array([.8, .6, 0.])
D = np.diag([2., .5, 1.])
CHANGE = np.array([[1.2, -.4, .2], [.3, .7, .2], [.1, 0., 1.4]])
CASES = ("shared", "quadratic", "deformed", "anisotropic")


def projectile(p, case):
    """Energy, velocity, current and current derivative for each model."""
    A = D if case == "anisotropic" else np.eye(3)
    Ap = A @ p
    s = p @ Ap
    z = math.sqrt(1+s)
    if case == "quadratic":
        E, v, curvature = 1+s/2, p, np.eye(3)
    else:
        # E=f(z), derivatives of f entered directly.
        d = .2 if case == "deformed" else 0.
        E = z+d*(z-1)**2/z
        f1, f2 = 1+d*(1-1/z**2), 2*d/z**3
        v = f1*Ap/z
        curvature = f1*A/z+(f2/z**2-f1/z**3)*np.outer(Ap, Ap)
    derivative = np.outer(v, v)+E*curvature
    return E, v, E*v, derivative


def transfer(p, u, h, case):
    """q=h u+l n, where u is tangent and n is the incident direction.

    Bracket the small root in l and use rationalized energy differences
    to avoid cancellation. Outgoing momenta are p-q and q.
    """
    r = np.linalg.norm(p)
    n = p/r
    A = D if case == "anisotropic" else np.eye(3)
    z = math.sqrt(1+p @ A @ p)

    def gap(l):
        q = h*u+l*n
        t = q @ q
        delta = q @ A @ q-2*p @ A @ q
        if case == "quadratic":
            diff = delta/2
        else:
            qz = math.sqrt(z*z+delta)
            d = .2 if case == "deformed" else 0.
            diff = delta/(qz+z)*(1+d-d/(z*qz))
        return diff+t/(math.sqrt(M*M+t)+M)

    lo, hi = 0., r/4
    assert gap(lo) > 0 > gap(hi)
    for _ in range(64):
        mid = (lo+hi)/2
        if gap(mid) > 0:
            lo = mid
        else:
            hi = mid
    return h*u+(lo+hi)/2*n


def event(p, u, h, case):
    E, _, J, _ = projectile(p, case)
    q = transfer(p, u, h, case)
    H, _, j, _ = projectile(p-q, case)
    Ht = math.sqrt(M*M+q @ q)
    jt = Ht*(q/Ht)
    balance = abs((E+M)-(H+Ht))
    assert balance < 4e-15 and np.linalg.norm((p-q)+q-p) < 1e-15
    delta = j+jt-J
    response = p @ delta
    # Change momentum coordinates nonorthogonally. Current transforms
    # dually. No geometric length enters this recorded number.
    dual = np.linalg.solve(CHANGE.T, delta)
    chart = abs((CHANGE @ p) @ dual-response)
    assert chart < 2e-15
    return q, response, balance, chart


def predict(p, u, case):
    E, v, j, dJ = projectile(p, case)
    r = np.linalg.norm(p)
    n = p/r
    slope = p @ (np.eye(3)-dJ) @ u
    if case == "anisotropic":
        # J_s(p)=D p, J_t(q)=q. Only the normal part of q
        # contributes at second order to this path derivative.
        second = (p @ (np.eye(3)-D) @ n)*(u @ D @ u/E+1/M)/(v @ n)
    else:
        speed, amplitude, derivative = v @ n, j @ n, n @ dJ @ n
        second = r*(1-derivative)/(M*speed)+1-amplitude/r
        defect = amplitude-r
        # u_j = amplitude-r obeys u_j' + (M H'/r^2)u_j = -(M H'/r)F.
        assert abs(derivative-1+M*speed*defect/r**2+M*speed*second/r) < 2e-14
        if case == "quadratic":
            assert abs(second+r*r*(1+3/M)/2) < 2e-14
    return slope, second


def run():
    rows = []
    for case in CASES:
        for r in (.5, 1., 1.75):
            p = r*N
            _, v, _, _ = projectile(p, case)
            u = np.cross([0., 0., 1.], v)
            u /= np.linalg.norm(u)
            assert abs(v @ u) < 1e-14
            first, second = predict(p, u, case)
            errors = []
            for k in range(4, 11):
                h = r*2.**(-k)
                q, plus, e1, c1 = event(p, u, h, case)
                w, minus, e2, c2 = event(p, u, -h, case)
                s1 = (plus-minus)/(2*h)
                s2 = (plus+minus)/h**2
                errors.append(abs(s2-second))
                assert abs(s1-first) < max(1e-10, 2*h*h)
                if case == "shared":
                    assert max(abs(plus),abs(minus)) < 3e-15
                rows.append(dict(case=case, radius=r, step=h,
                    px=p[0], py=p[1], ux=u[0], uy=u[1],
                    qpx=q[0], qpy=q[1], qmx=w[0], qmy=w[1],
                    plus=plus, minus=minus, slope=s1, slope_theory=first,
                    slope_error=abs(s1-first), second=s2,
                    second_theory=second, second_error=abs(s2-second),
                    balance_max=max(e1,e2), chart_max=max(c1,c2)))
            if case != "shared":
                assert errors[-1] < 1e-4 and errors[-1] < errors[0]/3000
            if r == 1.:
                print(case, "slope %.10g theory %.10g second %.10g theory %.10g" %
                      (s1, first, s2, second))
    for key in ("balance_max","chart_max"):
        print(key, "%.7g" % max(row[key] for row in rows))
    for key in ("slope_error","second_error"):
        print("finest",key, "%.7g" % max(row[key] for row in rows
              if row["step"] == row["radius"]/1024))
    with open("grazing.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("PASS  4 models, 3 radii, 7 resolutions and 2 deflection signs.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
