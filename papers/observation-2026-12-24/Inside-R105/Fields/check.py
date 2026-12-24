"""R105 exact classical apparatus. Python 3 + NumPy. No external files."""
from math import pi, sqrt, exp, log, cos, sin, acosh, cosh, ceil
import numpy as np

# Unit coordinate three-torus, proper time, V(0) = 1.
gamma, D, m, k = .25, 1., 6., 2*pi
dust, radiation = 1/8, 1/5     # m N and k J
j = radiation/(3*k)
C = sqrt(j/k)
p0 = sqrt(2*k*j)               # homogeneous electric momentum magnitude
h, width = acosh(sqrt(2)), .01


def fields(psi, pos, a, ratio=1.):
    """Two travelling modes and the uniform field, evaluated pointwise."""
    z = np.array([0., 0., 1.])
    e = np.array([1., 0., 0.])
    flux = np.zeros(3)
    stress = np.zeros((3, 3))
    rho = 0.
    Z = []
    for s in (1., -1., 0.):
        if s:
            n = s*z
            f = np.cross(n, e)
            th = k*s*pos - psi
            u = e*cos(th) + f*sin(th)
            t = -e*sin(th) + f*cos(th)
            E = k*C*t/a**2
            B = -k*C*u/a**2
            assert abs(n @ E) < 1e-14 and abs(n @ B) < 1e-14
            assert np.linalg.norm(np.cross(n, E)-B) < 1e-14
        else:
            E, B = ratio*p0*z/a**2, 0.*z
        Z.append(E+1j*B)
        energy = (E@E+B@B)/2
        rho += energy
        flux += np.cross(E, B)
        stress += energy*np.eye(3)-np.outer(E, E)-np.outer(B, B)
    return rho, flux, stress, Z[0] @ Z[1]


def stress_test():
    rng = np.random.default_rng(105)
    for _ in range(256):
        a = exp(rng.uniform(-1., 1.))
        pos = rng.uniform(-2., 2.)
        psi = rng.uniform(-50., 50.)
        rho, flux, S, W = fields(psi, pos, a)
        assert abs(rho*a**4-radiation) < 1e-12
        assert np.linalg.norm(flux) < 1e-12
        assert np.linalg.norm(S-rho*np.eye(3)/3) < 1e-12
        assert abs(W*a**4+2*(k*C)**2*np.exp(2j*psi)) < 1e-12
    rho, _, S, _ = fields(.7, .2, 1., ratio=0.)
    assert abs(S[2, 2]-rho) < 1e-13 and abs(S[0, 0]) < 1e-13
    print("256 local stress and complex phase samples passed")
    print("Omitting the uniform field gives longitudinal pressure / density = 1")


def F(V):
    return 1+(dust*V+radiation*V**(2/3))/D


# Independent reference on the expanding Einstein branch.
nodes, weights = np.polynomial.legendre.leggauss(40)


def integrals(l):
    u = (nodes+1)*(l/2)
    w = weights*(l/2)/np.sqrt(F(np.exp(u)))
    return w.sum(), w @ np.exp(u), w @ np.exp(2*u/3)


def reference(x):
    low, high = -3., 3.
    assert integrals(low)[0] < x < integrals(high)[0]
    for _ in range(55):
        mid = (high+low)/2
        if integrals(mid)[0] < x:
            low = mid
        else:
            high = mid
    _, tau, eta = integrals(mid)
    return exp(mid), tau, eta


def rhs(y):
    # State is V, p_V, oscillator (Q,R), one cosine quadrature of each
    # circular mode (A,Pi), uniform vector potential, proper/conformal time.
    # Scalar time x has dtau/dx = V with the stated gamma,D.
    V, p, Q, R, A, Pi, _, _, _ = y
    B = 2*(Pi**2+(k*A)**2) + p0**2/2
    a = V**(1/3)
    return V*np.array([-2*gamma*V*p, gamma*p*p+D/V**2+B/(3*a**4),
                       R, -m*m*Q, Pi/a, -k*k*A/a, -p0/a, 1., 1/a])


def trajectory():
    # The expanding constraint fixes the initial geometry including BOTH loads.
    y0 = np.array([1., -sqrt((D+dust+radiation)/gamma), 0., sqrt(2*dust),
                   C, 0., 0., 0., 0.])
    marks = sorted(c+r for c in (-h, 0., h) for r in (-width, 0., width))
    data = {0.: y0}
    max_res = 0.
    max_log_error = 0.
    amplitude_error = 0.
    for s in (-1, 1):
        last, y = 0., y0.copy()
        reconstructed = from_density = 0.
        enthalpy0 = 2*D+dust+4*radiation/3
        for xx in sorted((x for x in marks if x*s > 0), key=abs):
            pieces = ceil(abs(xx-last)*4096)
            dx = (xx-last)/pieces
            for _ in range(pieces):
                z0, w0 = y[3]+1j*m*y[2], (y[4]-1j*y[5]/k)**2
                v1 = rhs(y)
                v2 = rhs(y+dx*v1/2)
                v3 = rhs(y+dx*v2/2)
                v4 = rhs(y+dx*v3)
                y += dx*(v1+2*v2+2*v3+v4)/6
                V, p, Q, R, A, Pi = y[:6]
                # Infer an effective volume from the endpoint phase changes only.
                z1, w1 = R+1j*m*Q, (A-1j*Pi/k)**2
                ratio = np.angle(w1/w0)/(2*np.angle(z1/z0))
                Vinfer = (k/(m*ratio))**3
                reconstructed += dx*(2*D/Vinfer+dust+4*radiation/(3*Vinfer**(1/3)))
                log_err = abs(log(reconstructed/(p-y0[1])))
                max_log_error = max(max_log_error, log_err)
                E = (R**2+(m*Q)**2)/2
                B = 2*(Pi**2+(k*A)**2)+p0**2/2
                # Independent integral using amplitudes, n=1/V, and the rest phase.
                rho_phi = D/V**2
                rho_m = abs(z1)**2/(2*V)
                rho_light = 3*abs(-2*k**2*w1/V**(4/3))/2
                enthalpy = 2*rho_phi+rho_m+4*rho_light/3
                from_density += .5*(enthalpy0+enthalpy)*np.angle(z1/z0)/m
                enthalpy0 = enthalpy
                amplitude_error = max(amplitude_error, abs(log(from_density/(p-y0[1]))))
                L = -gamma*V*p**2+D/V+E+B/V**(1/3)
                max_res = max(max_res, abs(L), abs(E-dust), abs(B-radiation))
            data[xx] = y.copy()
            last = xx
    assert max_res < 1e-9 and max_log_error < 1e-6
    assert amplitude_error < 1e-6
    print('Momentum increments from density amplitudes and rest phase, log error < 1e-6')
    print('Momentum increments inferred from phases, absolute log error < 1e-6')
    for x, y in data.items():
        V, _, Q, R, A, Pi, A0, tau, eta = y
        vr, tr, er = reference(x)
        assert max(abs(V-vr), abs(tau-tr), abs(eta-er), abs(A0+p0*er)) < 1e-10
        assert abs((R+1j*m*Q)/sqrt(2*dust)-np.exp(1j*m*tr)) < 1e-9
        assert abs((A-1j*Pi/k)/C-np.exp(1j*k*er)) < 1e-9
    print("RK4 constraint and load residuals < 1e-9 throughout")
    print("Nine marks agree with independent time and volume integrals to 1e-10")
    return data


def local_complex(y):
    V, _, Q, R, A, Pi = y[:6]
    psi = np.angle(A-1j*Pi/k)
    W = fields(psi, .317, V**(1/3))[3]
    return R+1j*m*Q, W


def compare(data):
    inst, window = [], []
    print("x            V            r(point)     r(window)    rest arc     light double arc")
    for c in (-h, 0., h):
        V = data[c][0]
        inst.append(k/(m*V**(1/3)))
        lo, hi = data[c-width], data[c+width]
        z0, w0 = local_complex(lo)
        z1, w1 = local_complex(hi)
        dz, dw = np.angle(z1/z0), np.angle(w1/w0)
        assert 0 < dz < pi and 0 < dw < pi
        assert abs(dz - m*(hi[-2]-lo[-2])) < 1e-9
        assert abs(dw - 2*k*(hi[-1]-lo[-1])) < 1e-9
        window.append(dw/(2*dz))
        assert abs(log(window[-1]/inst[-1])) < width*sqrt(2)/3
        print(f"{c: .8f}  {V:.8f}   {inst[-1]:.8f}   {window[-1]:.8f}   {dz:.8f}   {dw:.8f}")
    max_load = F(data[h+width][0])-1
    assert 0 < max_load < 1
    statistic = lambda z: z[0]*z[2]/z[1]**2
    point, finite = statistic(inst), statistic(window)
    assert -h*h/6 < log(point) < 0
    bound = 2*log(cosh(h))/3-h*h/6-8*(.007+width*sqrt(2)/3)
    assert bound > 0
    print(f"Apparatus / scalar energy, maximum = {max_load:.8f}")
    print(f"R(point) = {point:.8f}, R(window) = {finite:.8f}")
    assert bound > .00786
    print(f"R104 conditional log margin at sigma=.007 is approximately {bound:.8f}")


def error_budget(data):
    M = exp(sqrt(2)*(h+width))
    assert M < 3.528 and F(M)-1 < .905
    zmin, zmax = 2*m*width/M, 2*m*width*M
    wmin, wmax = 4*k*width/M**(2/3), 4*k*width*M**(2/3)
    assert .034 < zmin < zmax < .424 and .108 < wmin < wmax < .583
    eps = 7e-5
    d = 2*np.arcsin(eps)
    assert min(zmin, wmin) > d and max(zmax, wmax)+d < pi
    budget = -log(1-d/zmin)-log(1-d/wmin)
    assert budget < .00542
    rng = np.random.default_rng(1105)
    for c in (-h, 0., h):
        z0, w0 = local_complex(data[c-width])
        z1, w1 = local_complex(data[c+width])
        r = np.angle(w1/w0)/(2*np.angle(z1/z0))
        errors = eps*np.exp(2j*pi*rng.random((4, 4096)))
        z0n, w0n, z1n, w1n = np.array([z0,w0,z1,w1])[:, None]*(1+errors)
        noisy = np.angle(w1n/w0n)/(2*np.angle(z1n/z0n))
        assert np.max(np.abs(np.log(noisy/r))) < budget
    print(f"Endpoint log error bound {budget:.8f}, 12288 perturbed windows passed")


if __name__ == "__main__":
    stress_test()
    values = trajectory()
    compare(values)
    error_budget(values)
