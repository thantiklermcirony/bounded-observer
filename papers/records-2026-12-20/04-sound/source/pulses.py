"""Frozen interior shell pulses, Python 3 and NumPy. No stellar data are needed.

Run with --csv traces.csv for the finest-grid profiles. No files are written
by default. The domain and times are in local proper length and proper time.
The background coefficients are frozen. Curvature, variation of the sphere
area and other terms without spatial differences are dropped. This tests the
principal stencil on a periodic patch, not the stellar initial-boundary problem.

Index i is a cell for q=delta log(n) and its right face for u=delta U.
Only the dynamics are linearized. The pulse fit uses no predicted wave speed.
"""
import argparse
import csv
from math import ceil, pi, sqrt
import numpy as np


N0 = 0.2                   # particle density, g=K=G=1
U0 = -0.08                 # inward areal velocity, away from the turning point
GAMMA = 0.90               # dR/d(proper distance)
LAPSE = 1/(1+2*N0)
AREA = 4*pi
LENGTH = 24.0
SIGMA = 0.28
GRIDS = (256, 512, 1024, 2048, 4096)
TRANSFERS = (0.0, 8.0)


def next_site(x):
    return np.roll(x, -1)


def prev_site(x):
    return np.roll(x, 1)


def nonlinear(y, h, eta, speed=None):
    """Unlinearized difference terms used solely as a complex-step check.

    A uniform patch has Delta R=Gamma*h, particles b=A*n*h. Time derivatives
    are first formed in coordinate time, then divided by the background lapse.
    Holding Gamma fixed when perturbing the cell widths is sufficient here:
    all background spatial differences vanish.
    """
    if speed is None: speed = U0
    q, u = y
    n, U = N0*np.exp(q), speed+u
    width = GAMMA*h*np.exp(-q)
    b = AREA*N0*h
    a = b*(1+2*n)/2
    c = a + next_site(a)
    p = n*n
    pstar = (next_site(a)*p + a*next_site(p))/c
    lapse = 1/(1+2*np.sqrt(pstar))
    Rdot = lapse*U
    theta = AREA*(p-next_site(p))/c
    transfer = eta*AREA*pstar*U*next_site(U)*Rdot
    extra = (transfer-prev_site(transfer))/c
    Gdot = theta*Rdot + extra
    Udot = GAMMA*(lapse*theta + extra/U)
    qdot = (Gdot+prev_site(Gdot))/(2*GAMMA) - (Rdot-prev_site(Rdot))/width
    return np.array([qdot, Udot])/LAPSE


def rhs(y, h, eta, speed=None):
    """Actual staggered linearized stencil, not a discretized speed matrix."""
    if speed is None: speed = U0
    q, u = y
    qnext = next_site(q)
    qface = (q+qnext)/2
    # d ln lapse = -d ln(mu) = -c_s^2 qface
    c2 = 2*N0/(1+2*N0)
    dRdot = u-speed*c2*qface
    dtheta = -c2*(qnext-q)/h
    # dS/(A*N_background*(rho+p)), with S proportional to U_i^2 U_{i+1}.
    dS = eta*N0/(1+2*N0)*speed**2 * (
        (2-c2)*speed*qface + 2*u + next_site(u))
    extra = (dS-prev_site(dS))/h
    dGdot = speed*dtheta + extra
    return np.array([(dGdot+prev_site(dGdot))/(2*GAMMA)
                     - (dRdot-prev_site(dRdot))/(GAMMA*h),
                     GAMMA*(dtheta+extra/speed)])


def check_derivative(eta):
    rng = np.random.default_rng(1201)
    y = rng.standard_normal((2, 41))
    h = LENGTH/41
    numerical = nonlinear(1j*1.e-24*y, h, eta).imag / 1.e-24
    error = np.max(np.abs(numerical-rhs(y, h, eta)))
    if not error < 1.e-12:
        raise ArithmeticError("Finite stencil disagrees with complex step")
    return error


def check_nyquist(eta):
    """Check the alternating mode directly against the nonlinear stencil.

    Report h times the largest real part of the semidiscrete growth rates.
    A positive value grows like 1/h under spatial refinement.
    """
    alternating = (-1.)**np.arange(16)
    h = LENGTH/len(alternating)
    z = N0/(1+2*N0)
    for speed in (U0, -U0):
        modes = np.eye(2)[:, :, None]*alternating
        columns = []
        for mode in modes:
            out = nonlinear(1.e-24j*mode, h, eta, speed).imag*h/1.e-24
            columns.append(out[:, 0])
            if not np.allclose(out, out[:, :1]*alternating, rtol=0, atol=1.e-12):
                raise ArithmeticError("Nyquist mode was not invariant")
        matrix = np.column_stack(columns)
        expected = [[0, -2/GAMMA], [4*GAMMA*z, 2*GAMMA*eta*z*speed]]
        if not np.allclose(matrix, expected, rtol=0, atol=1.e-12):
            raise ArithmeticError("Nyquist symbol mismatch")
        growth = np.linalg.eigvals(matrix).real.max()
        if eta and not growth*eta*speed > 0:
            raise ArithmeticError("Unexpected sign of the Nyquist growth rate")
        print(f"  U={speed:+.2f}  h times max real Nyquist growth rate {growth:+.9f}")


def advance(y, h, eta, dt):
    a = rhs(y, h, eta)
    b = rhs(y+(dt/2)*a, h, eta)
    c = rhs(y+(dt/2)*b, h, eta)
    d = rhs(y+dt*c, h, eta)
    return y+(dt/6)*(a+2*b+2*c+d)


def centers(x, q):
    """Signed areas of q weight the two centroids after separation."""
    def at(mask):
        area = q[mask].sum()
        if not area > 0:
            raise ArithmeticError("Missing lobe")
        return x[mask] @ q[mask] / area
    return np.array([at(x < 0), at(x > 0)])


def peaks(x, q, h):
    """Quadratic interpolation through each half-domain's largest three-point peak."""
    def at(indices):
        i = indices[q[indices].argmax()]
        if i == indices[0] or i == indices[-1]:
            raise ArithmeticError("Peak clipped by observation window")
        a, b, c = q[i-1:i+2]
        return x[i] + h*(a-c)/(2*(a-2*b+c))
    return np.array([at(np.flatnonzero(x < 0)), at(np.flatnonzero(x > 0))])


def profile(x, t, eta):
    """Continuum q from translating a Gaussian in the two acoustic families."""
    left, right = prediction(eta)
    z = N0/(1+2*N0)
    l11 = -eta*(2*z)*(1-z)*U0**3/GAMMA
    weight = (l11-left)/(right-left)
    def packet(v):
        return np.exp(-0.5*((x-v*t)/SIGMA)**2)
    return (1-weight)*packet(left)+weight*packet(right)


def pulses(J, eta, writer=None):
    h = LENGTH/J
    x = (np.arange(J)+0.5)*h - LENGTH/2
    y = np.array([np.exp(-0.5*(x/SIGMA)**2), np.zeros(J)])
    sums = h*y.sum(axis=1)
    count = ceil(2/(0.40*h))
    dt = 2/count
    readings, crest = {}, {}
    for t in (0, 2, 4, 6, 8):
        if t:
            for _ in range(count):
                y = advance(y, h, eta, dt)
        if not np.isfinite(y).all() or np.max(np.abs(h*y.sum(axis=1)-sums)) > 2.e-11:
            raise ArithmeticError("Invalid state or lost periodic sum")
        if t >= 6:
            readings[t] = centers(x, y[0])
            crest[t] = peaks(x, y[0], h)
        if writer is not None:
            writer.writerows((eta, J, t, xc, q, xc+h/2, u, exact)
                             for xc, q, u, exact in zip(x, y[0], y[1], profile(x, t, eta)))
    exact = profile(x, 8, eta)
    relative = np.linalg.norm(y[0]-exact)/np.linalg.norm(exact)
    return (readings[8]-readings[6])/2, (crest[8]-crest[6])/2, relative


def prediction(eta):
    z = N0/(1+2*N0)
    c2 = 2*z
    trace = -eta*U0*(c2*(1-z)*U0**2/GAMMA + 3*z*GAMMA)
    det = c2*(eta*(1+2*z)*U0**2 - 1)
    gap = sqrt(trace*trace-4*det)
    return np.array([(trace-gap)/2, (trace+gap)/2])


def run(writer=None):
    if writer is not None:
        writer.writerow(["eta", "J", "proper_time", "cell_x", "delta_log_n",
                         "right_face_x", "delta_U", "continuum_log_n_perturbation"])
    for eta in TRANSFERS:
        print(f"eta={eta:g}  complex-step discrepancy {check_derivative(eta):.3e}")
        check_nyquist(eta)
        ref = prediction(eta)
        print("continuum", *[f"{s:+.10f}" for s in ref])
        print("  J      peak left      peak right   max peak err    centroid err   relative L2")
        errors, norms = [], []
        for J in GRIDS:
            cent, speeds, norm = pulses(J, eta, writer if J == GRIDS[-1] else None)
            norms.append(norm)
            errors.append(float(np.max(np.abs(speeds-ref))))
            centerr = np.max(np.abs(cent-ref))
            print(f"{J:4d}  {speeds[0]:+.10f}  {speeds[1]:+.10f}  {errors[-1]:.4e}"
                  f"      {centerr:.4e}     {norm:.4e}")
            if not centerr < 1.e-8:
                raise ArithmeticError("Centroid speeds disagree with theory")
        if not (errors[-1] < 2.e-4 and errors[-1] < errors[0]):
            raise ArithmeticError("Finest pulse velocities disagree with theory")
        if not all(a > b for a, b in zip(norms, norms[1:])):
            raise ArithmeticError("Profiles did not improve with refinement")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", help="Optional destination for finest-grid traces")
    args = parser.parse_args()
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as stream:
            run(csv.writer(stream))
    else:
        run()
