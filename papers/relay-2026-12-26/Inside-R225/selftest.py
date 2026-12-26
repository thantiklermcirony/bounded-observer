"""R225 packet and phase tests. Python 3 with NumPy, no external data."""
import numpy as np


def root(a):
    vals, vecs = np.linalg.eigh(a)
    assert min(vals) > 0
    return (vecs*np.sqrt(vals)) @ vecs.T


def density_hessian(w, d):
    """Recover the unit-determinant representative from angular ratios."""
    forms = w**(-2/d)
    h = np.diag(forms[:d])
    k = d
    for i in range(d):
        for j in range(i):
            h[i, j] = h[j, i] = forms[k] - (h[i, i]+h[j, j])/2
            k += 1
    assert min(np.linalg.eigvalsh(h)) > 0
    return h/np.linalg.det(h)**(1/d)


def reversal_test():
    # Evaluate the product Hessian from the implicit equation, independently
    # of the diagonalization in the article. Integrate two equal spherical caps.
    u = np.array([[1., 1., 1.], [1., -1., -1.],
                  [-1., 1., -1.], [-1., -1., 1.]])
    x = np.array([1., 0., 0.])
    plus, minus = np.array([[0., 1., 1.], [0., 1., -1.]])/np.sqrt(2)

    def hessian(h):
        y = np.sqrt(1+h*h) + h*u[:, 0]
        assert abs(np.prod(y)-1) < 1e-14
        norm = sum(1/y)
        v = -(u.T @ (1/y))/norm
        rows = (u+v)/y[:, None]
        return rows.T @ rows/norm

    def ratio(mat, sine):
        c, weights = np.polynomial.legendre.leggauss(12)
        c = 1-(1-c)*(1-np.sqrt(1-sine**2))/2
        phi = 2*np.pi*np.arange(64)/64
        def area(n, other):
            tan = np.outer(np.cos(phi), x)+np.outer(np.sin(phi), other)
            w = c[:, None, None]*n+np.sqrt(1-c*c)[:, None, None]*tan
            q = np.einsum("ijk,kl,ijl->ij", w, mat, w)
            return weights @ np.mean(q**(-1.5), axis=1)
        return area(plus, minus)/area(minus, plus)

    fwd, rev = hessian(0.75), hessian(-0.75)
    assert np.allclose(np.linalg.eigvalsh(fwd), [0.2, 0.512, 3.2])
    point = ratio(fwd, 0.)/ratio(rev, 0.)
    caps = ratio(fwd, 0.1)/ratio(rev, 0.1)
    assert abs(point-4096) < 1e-9
    assert point > caps >= (3.17/0.23)**3 > 2600
    # Test cancellation rather than accidentally using a round metric.
    g = np.array([[2., 0.5, 0.1], [0.5, 1., 0.2], [0.1, 0.2, 3.]])
    def massive(h):
        k = h*x
        s = np.sqrt(1.3**2+k @ g @ k)
        return g/s-np.outer(g @ k, g @ k)/s**3
    mplus, mminus = ratio(massive(0.75), 0.1), ratio(massive(-0.75), 0.1)
    assert abs(mplus-1) > 0.1 and abs(mplus/mminus-1) < 1e-13
    print(f"reversal: massive={mplus/mminus:.6f}, product point={point:.6f},"
          f" product finite caps={caps:.6f}, bound={(3.17/0.23)**3:.6f}")


def joint_test(d):
    # Two quadratic bands, anisotropic, with noncommuting Hessians.
    a = np.array([[2., 0.4, 0.2], [0.4, 1., 0.], [0.2, 0., 1.]])[:d, :d]
    b = np.array([[1., 0., 0.1], [0., 3., 0.6], [0.1, 0.6, 2.]])[:d, :d]
    h = a+b
    jac = np.linalg.solve(h, b)
    assert np.linalg.norm(jac-jac.T) > 0.01
    eye = np.eye(d)
    rays = np.array([*eye, *[(eye[i]+eye[j])/np.sqrt(2)
                             for i in range(d) for j in range(i)]])
    q = np.einsum("ij,jk,ik->i", rays, h, rays)
    area = (2 if d == 2 else 4)*np.pi
    c = area*2**(d/2-1)/np.sqrt(np.linalg.det(h))
    weights = np.sqrt(np.linalg.det(h))/area*q**(-d/2)
    measured = density_hessian(weights, d)
    scale = np.linalg.det(h)**(1/d)
    assert np.linalg.norm(scale*measured @ jac - b) < 1.e-12
    assert np.linalg.norm(scale*measured @ (eye-jac) - a) < 1.e-12

    # Independent separable control in frequency space.
    # D(k)=k^T H k / 2, V=g |f><f| with form factor
    # f(k)=(1+beta*(H^(1/2)k)_1) for D(k)<1 and zero elsewhere.
    # The averaged squared form factor is 1+rho*t on D=t.
    g, beta = 0.8, 0.35
    rho = 2*beta**2/d
    alpha = d/2-1
    # Fixed aperture directions in shell coordinates.
    axis = (rays @ root(h))[:, 0]/np.sqrt(q)
    assert np.max(abs(axis)) < 1.000001
    print(f"dimension {d}: H reconstruction and simultaneous split passed")
    print("  excess      threshold ratio    directional error    unitary to 1e-12")
    defects = []
    errors = []
    for e in [1.e-3, 1.e-5, 1.e-7, 1.e-9]:
        w = np.sqrt(e)
        if d == 2:
            integral = np.log((1-e)/e) + 1j*np.pi
            limit = 1/(c*np.log(1/e))
        else:
            integral = 2+w*np.log((1-w)/(1+w)) + 1j*np.pi*w
            limit = g/(1+g*c*(2+rho/1.5))
        # I_(alpha+1) = 1/(alpha+1) + e I_alpha.
        loop = c*((1+rho*e)*integral + rho/(alpha+1))
        strength = g/(1+g*loop)
        channel_norm = c*e**alpha*(1+rho*e)
        s = 1 - 2j*np.pi*strength*channel_norm
        defect = abs(abs(s)-1)
        assert defect < 1.e-12 and strength.real > 0
        # Test exact half-shell transfer for opposite hemispheres in
        # transformed coordinates. Integral of omega_1 on the positive
        # hemisphere divided by total sphere area is 1/pi or 1/4.
        mu = (1/np.pi if d == 2 else 1/4)
        v = beta*np.sqrt(2*e)
        inc = c*e**alpha*(0.5-v*mu)**2/0.5
        out = c*e**alpha*(0.5*(1+rho*e)+2*v*mu)
        prob = 4*np.pi**2*abs(strength)**2*inc*out
        pred = np.pi**2*(limit*c*e**alpha)**2
        assert 0 < prob < 1
        defects.append(abs(prob/pred-1))
        # Recover the Hessian from ratios after the true angular distortion.
        wdet = weights*(1+v*axis)**2
        err = np.linalg.norm(density_hessian(wdet, d)-measured)
        errors.append(err)
        print(f"  {e:.0e}         {prob/pred:.7f}          {err:.6g}          yes")
    assert np.all(np.diff(errors) < 0) and errors[-1] < 1.e-4
    assert defects[-1] < (0.1 if d == 2 else 1.e-4)


def wave(ninputs, amplitude, steps=16, cycle=9, side=7):
    # Real field on [0,2*pi)^2. Duration one. Split exactly free evolution
    # around pointwise kicks. At leading resonant order midpoint phases agree.
    m = 2/np.sqrt(5)
    t = 1.
    freq = np.fft.fftfreq(side, 1/side)
    band = np.sqrt(m*m + freq[:, None]**2 + freq[None, :]**2)
    phases = (2*np.pi/cycle)*np.indices((cycle,)*3).reshape(3, -1)
    source = [(1, 0), (-1, 0), (0, 1) if ninputs == 3 else (0, 0)]
    out = (0, -1) if ninputs == 3 else (0, 0)
    signs = np.array([1, 1, -1 if ninputs == 3 else -2])
    multiplicity = 6 if ninputs == 3 else 12
    assert abs(band[out]-sum(s*band[k] for s, k in zip(signs, source))) < 1.e-14
    # Input positive-frequency coefficients and their conjugate partners.
    u = np.zeros((phases.shape[1], side, side), complex)
    velocity = np.zeros_like(u)
    for phase, k in zip(phases, source):
        a = amplitude*np.exp(1j*phase)
        neg = tuple(-i for i in k)
        u[:, k[0], k[1]] += a
        u[:, neg[0], neg[1]] += np.conj(a)
        velocity[:, k[0], k[1]] += -1j*band[k]*a
        velocity[:, neg[0], neg[1]] += 1j*band[k]*np.conj(a)
    ft = np.fft.fft2
    ift = np.fft.ifft2
    dt = t/steps
    c, s = np.cos(dt*band/2), np.sin(dt*band/2)
    def free(u, v):
        return c*u+s*v/band, c*v-s*band*u
    for _ in range(steps):
        u, velocity = free(u, velocity)
        field = ift(u, norm="forward").real
        force = field**3*(1+field+field**2)
        velocity -= dt*ft(force, norm="forward")
        u, velocity = free(u, velocity)
    amp = 0.5*(u[:, out[0], out[1]] + 1j*velocity[:, out[0], out[1]]/band[out])
    amp *= np.exp(1j*t*band[out])
    observed = np.mean(amp*np.exp(-1j*(signs @ phases)))/amplitude**ninputs
    expected = -1j*multiplicity*t/(2*band[out])
    return observed, expected


if __name__ == "__main__":
    reversal_test()
    joint_test(2)
    joint_test(3)
    for n in [3, 4]:
        errs = []
        for level in [0.008, 0.004, 0.002]:
            got, goal = wave(n, level)
            err = abs(got-goal)
            print(f"2 to {n-1}, amplitude {level:g}, projected Im {got.imag:.7f}, "
                  f"limit {goal.imag:.7f}, full complex error {err:.7f}")
            errs.append(err)
        assert errs[-1] < .01
        assert min(errs[0]/errs[1], errs[1]/errs[2]) > 3.7
    print("All self-test checks passed.")
