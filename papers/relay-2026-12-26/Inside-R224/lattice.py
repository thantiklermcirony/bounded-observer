"""R224 stable product lattice checks. Run with Python 3 and NumPy."""
import numpy as np

ROWS = np.array([[1., 1., 1.], [1., -1., -1.], [-1., 1., -1.], [-1., -1., 1.]])


def energy(p):
    offsets = ROWS @ p
    lo = -min(offsets)
    hi = lo + 1.
    for _ in range(64):
        mid = (lo+hi)/2
        if np.prod(mid+offsets) > 1.:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def curve(p, z):
    y = energy(p) + ROWS @ p
    sigma = np.array([-3., 1., 1., 1.])
    w = np.exp((1 + 4*z*z/np.pi**2)*np.log(y) + sigma*z)
    return w.mean(), ROWS.T @ w / 4


def continuation():
    for centre in (np.zeros(3), np.array([0.4, -0.3, 0.2])):
        e, p = curve(centre, 0)
        assert np.linalg.norm(p-centre) < 1.e-13
        for x in np.linspace(-0.3, 0.3, 17):
            e, p = curve(centre, x)
            assert abs(e-energy(p)) < 1.e-12
        e, p = curve(centre, 0.5j*np.pi)
        assert abs(e-1j) + np.linalg.norm(p) < 1.e-13
    # Closed-form safe upper bound for C at the central arc for H.
    b, speed, radius = 0.5, 3., 0.125
    eb = (np.exp(3*b)+3*np.exp(b))/4
    pb = np.sqrt(3)*(np.exp(3*b)+np.exp(b))/4
    c = eb + speed*pb*np.exp(radius*pb)
    omega = 1/(2*np.cosh(np.pi**2/(4*b)))
    count = omega*np.log(3*c/1.e-9)/np.log(6*c)
    print(f"central H arc b={b}, C<={c:.6f}, omega={omega:.7f}")
    print(f"example lower bound before rounding, error 1e-9: M >= {count:.6f}")


def chain(m):
    links = np.full(m-1, 0.5)
    if m > 1:
        links[0] = np.sqrt(0.5)
    return np.diag(links, 1)+np.diag(links, -1)


def coefficients(m):
    x = chain(m)
    assert np.linalg.norm(x, 2) <= 1+1.e-13
    a = np.zeros((3, 2*m, 2*m))
    b = np.zeros((2*m, 2*m))
    b[0, m] = b[m, 0] = 1.
    for i in range(2):
        block = slice(i*m, (i+1)*m)
        for j in range(3):
            u, v = ROWS[2*i:2*i+2, j]
            a[j, block, block] = -0.5*((u+v)*np.eye(m)+(u-v)*x)
    assert all(np.linalg.norm(y, 2) <= 1+1.e-13 for y in a)
    return a, b


def ablock(a, b, p):
    return b+np.einsum("i,ijk->jk", p, a)


def schur_test(m, p, a, b):
    e = energy(p)
    y = e + ROWS @ p
    assert min(y) > 0. and abs(np.prod(y)-1.) < 2.e-13
    h = ablock(a, b, p)
    eig = np.linalg.eigvalsh(h)
    bounds = []
    for i in range(2):
        left, right = y[2*i:2*i+2]
        c = (left+right)/2
        g = np.sqrt(left*right)
        q = (c-g)/(c+g)
        assert -1.e-15 <= q < 1.
        bounds.append(2*g*q**m/(1-q**m))
        mat = (c*np.eye(m) + (left-right)*chain(m)/2)
        direct = 1./np.linalg.solve(mat, np.eye(m)[0])[0]
        assert abs(direct-(g+bounds[-1])) < 2.e-12
    error = e-eig[-1]
    assert -1.e-12 <= error <= max(bounds)+1.e-12
    assert eig[-2] <= -min(ROWS @ p)+1.e-12
    return error, max(bounds), eig[-1]-eig[-2]


def convergence():
    rng = np.random.default_rng(224)
    # Second pair deliberately has a strong imbalance at the marked momentum.
    marked = np.array([1., 0., 1.])
    pts = [np.zeros(3), marked, *rng.uniform(-1., 1., size=(16, 3))]
    errors = []
    print("m     marked error       bound    min sampled top gap")
    for m in (1, 2, 4, 8, 16, 32):
        a, b = coefficients(m)
        results = [schur_test(m, p, a, b) for p in pts]
        err, bound, _ = results[1]
        errors.append(err)
        gap = min(r[2] for r in results)
        print(f"{m:2d} {err:16.3g} {bound:12.5g} {gap:16.8g}")
        assert np.count_nonzero(abs(np.linalg.eigvalsh(b)) < 1.e-12) == 2*m-2
    assert np.all(np.diff(errors) < 0)
    assert errors[-1] < 1.e-8


def walk(a, b, p, spacing, offset):
    # Shift involutions are exact displacement projectors in each axis.
    n = len(b)
    eye = np.eye(2*n)
    factors = []
    for axis, momentum in zip(a, p):
        val, basis = np.linalg.eigh(axis)
        root = (basis*np.sqrt(np.maximum(0., 1-val*val))) @ basis.T
        for sign in (1, -1):
            j = np.block([[axis, sign*root], [sign*root, -axis]])
            assert np.linalg.norm(j @ j - eye) < 2.e-12
            angle = spacing*momentum
            factors.append(np.cos(angle)*eye - 1j*np.sin(angle)*j)
    onsite = np.block([[b, np.zeros_like(b)],
                       [np.zeros_like(b), -offset*np.eye(n)]])
    val, basis = np.linalg.eigh(onsite)
    factors.append((basis*np.exp(-2j*spacing*val)) @ basis.T)
    result = eye.astype(complex)
    for factor in factors+factors[::-1]:
        result = result @ factor
    assert np.linalg.norm(result.conj().T @ result-eye) < 2.e-12
    return result, onsite


def step_test():
    m = 7
    a, b = coefficients(m)
    p = np.array([0.7, 0.5, -0.6])
    e = energy(p)
    h = ablock(a, b, p)
    lam = np.linalg.eigvalsh(h)[-1]
    gen = np.zeros((2*len(h), 2*len(h)))
    gen[:len(h), :len(h)] = h-b
    gen[len(h):, len(h):] = b-h
    errors, energies = [], []
    print("spacing     H step error   walk phase norm error   walk energy error")
    for spacing in (0.08, 0.04, 0.02, 0.01):
        wave = np.sin(spacing*p)/spacing
        ha = ablock(a, b, wave)
        la = np.linalg.eigvalsh(ha)[-1]
        assert abs(la-lam) <= spacing**2*np.sum(abs(p)**3)/6 + 1.e-13
        eta = spacing
        k = ha @ ha + eta**2*np.eye(len(ha))
        target = np.sqrt(la**2+eta**2)
        assert min(abs(np.sqrt(np.linalg.eigvalsh(k))-target)) < 1.e-12
        assert abs(target-e) <= abs(la-lam)+abs(lam-e)+eta**2
        w, onsite = walk(a, b, p, spacing, 4.)
        tau = 4*spacing
        val, basis = np.linalg.eigh(gen+onsite)
        ideal = (basis*np.exp(-1j*tau*val)) @ basis.T
        phase_error = np.linalg.norm(w-ideal, 2)
        quasi = -np.angle(np.linalg.eigvals(w))/tau
        energy_error = min(abs(quasi-lam))
        assert energy_error <= np.pi*phase_error/(2*tau)+1.e-12
        errors.append(phase_error)
        energies.append(energy_error)
        print(f"{spacing:7.3f}    {abs(la-lam):12.5g} {phase_error:21.6g}"
              f" {energy_error:19.6g}")
    assert 7.8 < errors[-2]/errors[-1] < 8.2
    assert 3.8 < energies[-2]/energies[-1] < 4.2


def visible_background():
    m = 48
    a, b = coefficients(m)
    u = np.zeros(2*m)
    u[[0, m]] = 1/np.sqrt(2)
    energies = []
    missed = []
    for r in (-1., 0., 1.):
        p = np.array([0., r, 0.])
        h = ablock(a, b, p)
        val, vec = np.linalg.eigh(h)
        weight = abs(vec.T @ u)**2
        assert abs(weight.sum()-1) < 1.e-13
        assert abs(weight @ val**2 - (1+r*r/2)) < 1.e-13
        assert abs(val[-1]-energy(p)) < 1.e-12
        assert abs(weight[-1]-1/energy(p)) < 1.e-12
        missed.append(1-weight[-1])
        energies.append(energy(p))
        if r == 1.:
            inner = weight[abs(val) <= 0.8].sum()
            lower = 1-1/np.sqrt(2)-(1.5-np.sqrt(2))/0.8**2
            assert inner >= lower-1.e-12
            print(f"fixed input: peak={weight[-1]:.8f}, background={missed[-1]:.8f},"
                  f" |energy|<=0.8 weight={inner:.8f}, bound={lower:.8f}")
    # Check (6) on the affine pencil here, for which the symbol curvature is zero.
    variation = abs(energies[-1]-energies[1])
    assert abs(energies[0]+energies[-1]-2*energies[1]) <= (
        4.e-12+4*np.sqrt(2*max(missed))*(1+variation))


if __name__ == "__main__":
    continuation()
    convergence()
    step_test()
    visible_background()
    print("All lattice checks passed.")
