"""R224 Current.md. Independent numerical checks. NumPy only, no data files."""
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-10, atol=2e-10)


def rounded(x):
    return f"{0. if abs(x)<5e-7 else x:.6f}"


def tetrahedron():
    axes = np.array([[1., 1., 1.], [1., -1., -1.],
                     [-1., 1., -1.], [-1., -1., 1.]])
    s = np.sqrt(14.)
    a, b = (s+np.sqrt(6.))/2, (s-np.sqrt(6.))/2
    c = (s+np.sqrt(10.))/2
    one = np.array([[a, a, a, a**-3], [b, b, b, b**-3]])
    two = np.array([[c, c, 1/c, 1/c], [1/c, 1/c, c, c]])

    def readings(y):
        close(np.prod(y, axis=1), 1.)
        p = y @ axes/4
        energy = y.mean(axis=1)
        v = -((1/y) @ axes)/(1/y).sum(axis=1)[:, None]
        close(y, energy[:, None]+p @ axes.T)
        close(p.sum(axis=0), 0.)
        close(sum(energy), s)
        return energy @ v

    j1, j2 = readings(one), readings(two)
    close(j1, -150*s/301*axes[-1])
    close(j2, 0.)
    print(f"Tetrahedron: same energy {s:.8f} and zero momentum."
          f" First current component {j1[0]:.8f} versus {abs(j2[0]):.8f}.")


def releases():
    # Calculate accelerations from the field equations at one instant.
    theta = 2*np.pi*np.arange(128)/128
    co, si = np.cos(theta), np.sin(theta)
    a, b, lam = .4, .3, .5
    f, g = 1+a*co, 1+b*si
    df, dg = -a*si, b*co
    ddf, ddg = -a*co, -b*si
    A = np.array([[1., .2], [.2, 2.]])
    B = np.array([[4., -.1], [-.1, 2.]])
    for k in (np.array([1., 0.]), np.array([0., 1.]), np.array([2., -3.])):
        ftt = (k @ A @ k)*ddf-lam*g*g*f
        gtt = (k @ B @ k)*ddg-lam*f*f*g
        dj = -(A @ k)*np.mean(ftt*df)-(B @ k)*np.mean(gtt*dg)
        close(dj, -lam*a*b*((A-B) @ k))
        print(f"Quartic release k={tuple(k.astype(int).tolist())}:"
              f" ({rounded(dj[0])}, {rounded(dj[1])})")
    # Gradient energy k^2/2 + eta*k^4/4 on a one-dimensional circle.
    eta = .4
    k, u, ux = co, co+si, co-si
    X, dx = k+eta*k**3, 1+3*eta*k*k
    utt = -dx*si
    rest = -np.mean(utt*X)
    drift = -np.mean(utt*X + u*dx*ux)
    close(rest, 0.)
    close(drift, -3*eta/4)
    print(f"Nonlinear gradient: rest {abs(rest):.6f}, moving copy {drift:.6f}.")
    # Two incompatible internal rotations, with positive radial potential.
    q = np.stack([co, si, np.zeros_like(si)], axis=-1)
    qy = np.stack([-si, co, np.zeros_like(si)], axis=-1)
    x, y = np.eye(3)[:2]
    dxq = np.cross(x, q)
    dyq = qy + np.cross(y, q)
    qtt = (np.cross(x, dxq)-q+np.cross(y, qy)
           + np.cross(y, dyq)-q-.5*q*np.sum(q*q, axis=1)[:, None])
    bend = -np.mean(np.sum(qtt*dxq, axis=1))
    close(bend, -1.)
    print(f"Noncommuting rotations: transverse initial current slope {bend:.6f}.")


def plateau():
    # A smooth log-radius cutoff h(s), equal to zero for s<=0 and one
    # for s>=1. Compare the annular kinetic cost at three log widths.
    nodes, weights = np.polynomial.legendre.leggauss(128)
    s = (nodes+1)/2
    h = .5*(1+np.tanh(.5*(1/(1-s)-1/s)))
    derivative = h*(1-h)*(1/s**2+1/(1-s)**2)
    reference = .5*weights @ (derivative**2)
    radius = .25
    costs = []
    for width in (3., 9., 27.):
        r = radius*np.exp(-width*s)
        dr = r*width*weights/2
        radial = -derivative/(width*r)
        cost = np.pi*np.sum(r*dr*radial**2)
        close(cost*width, np.pi*reference)
        costs.append(cost)
    print("Two-dimensional plateau gradient energy at log widths 3,9,27: "
          + ", ".join(rounded(z) for z in costs))


def lump():
    # Integrate a degree-two spinning map on the plane. In the moving
    # tangent basis the derivatives have two real components. Angular
    # dependence is trigonometric of degree at most two in the integrals.
    nodes, weights = np.polynomial.legendre.leggauss(128)
    t = (nodes+1)/2
    R, omega = 1.3, .7
    r = (R*t/(1-t))[:, None]
    dr = (R*weights/(2*(1-t)**2))[:, None]
    theta = (2*np.pi*np.arange(16)/16)[None, :]
    sinF = 2*(r/R)**2/(1+(r/R)**4)
    c, s = 2*sinF/r*np.cos(theta), 2*sinF/r*np.sin(theta)
    nx, ny = np.stack((c, -s)), np.stack((s, c))
    T = np.stack((np.zeros_like(c), sinF+np.zeros_like(c)))
    Q = omega*np.pi**2*R**2
    mass = 8*np.pi+omega*Q
    twist = -.75*mass/Q
    for v in (0., .6, .9):
        tau = np.sqrt(1-v*v)
        ut = (omega*T-v*nx)/tau
        dx = (nx-omega*v*T)/tau
        dy = ny
        qx = dx-twist*T

        def integral(z):
            return 2*np.pi*tau*np.sum(dr*r*np.mean(z, axis=1, keepdims=True))

        def dot(a, b):
            return np.sum(a*b, axis=0)

        energy = integral((dot(ut, ut)+dot(dx, dx)+dot(dy, dy)+omega**2*dot(T, T))/2)
        charge = integral(dot(T, ut))
        current = -integral(dot(ut, dx))
        momentum = -integral(dot(ut, qx))
        degree = integral(qx[0]*dy[1]-qx[1]*dy[0])/(4*np.pi)
        close(degree, 2.)
        close(charge, Q)
        close(energy, mass/tau)
        close(current, v*energy)
        close(current, momentum-twist*Q)
        close(energy-v*current-omega*tau*charge, 8*np.pi*tau)
        close(ut+v*qx, (omega*tau-v*twist)*T)
        # Differentiate the saturating energy at fixed canonical momentum.
        def minimum(q):
            return np.sqrt((momentum-twist*q)**2 + (8*np.pi+omega*q)**2)
        h = 0.0001
        close((minimum(Q+h)-minimum(Q-h))/(2*h), omega*tau-v*twist)
        if v == .6:
            close(momentum, 0.)
        print(f"Lump v={v:.1f}: E={energy:.6f}, Q={charge:.6f},"
              f" P_x={rounded(momentum)}, J_x={rounded(current)},"
              f" calibrated rate={omega*tau:.6f}")


if __name__ == "__main__":
    tetrahedron()
    releases()
    plateau()
    lump()
    print("Current checks passed.")
