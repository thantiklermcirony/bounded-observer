"""R195. Finite autonomous energy comparisons. All examples are synthetic."""
import math
import numpy as np


def adj(x):
    return x.conj().T


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=2e-9, atol=2e-10)


def norm2(x):
    return np.vdot(x, x).real


def comm(x, y):
    return x @ y - y @ x


def fmat(h, f):
    e, v = np.linalg.eigh(h)
    return (v * f(e)) @ adj(v)


def evolve(h, t):
    return fmat(h, lambda e: np.exp(-1j * t * e))


def unitary(n, rng):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return np.linalg.qr(a)[0]


def device(b, a, g, u, s):
    return np.block([[b+s*a, g*adj(u)], [g*u, b-s*a]])


def moments(h):
    w = np.linalg.eigvalsh(h)
    return np.array([(w**p).mean() for p in range(1, 5)])


def z(h, beta):
    return np.exp(-beta*np.linalg.eigvalsh(h)).sum()


def contrast(b, a, g, u):
    n = len(b)
    ident = np.eye(n)
    delta = {}
    for s in (-1, 0, 1):
        h = device(b, a, g, u, s)
        ref = device(b, a, g, ident, s)
        dm = moments(h)-moments(ref)
        close(dm[:3], 0.)
        delta[s] = dm[-1]
    d0 = delta[0]
    da = (delta[1]+delta[-1])/2-d0
    close(d0, -g*g*norm2(comm(b, u))/n)
    close(da, g*g*norm2(comm(a, u))/n)
    return d0, da


def base_thermal(b, g, u, beta):
    i = np.eye(len(b))
    zref = z(device(b, b, g, i, 0), beta)
    zv = z(device(b, b, g, u, 0), beta)
    close(zref, 2*np.cosh(beta*g)*z(b, beta))
    root = fmat(b, lambda e: np.exp(-beta*e/2))
    margin = np.sinh(beta*g/2)**2 * norm2(comm(root, u))
    assert zref-zv+2e-10 >= margin
    return zv / zref


def tag_thermal(b, a, g, u, beta):
    close(comm(b, u), 0.)
    close(comm(b, a), 0.)
    zref = z(device(b, a, g, np.eye(len(a)), 1), beta)
    zv = sum(z(device(b, a, g, u, s), beta) for s in (-1, 1))/2
    root = fmat(b, lambda e: np.exp(-beta*e/2))
    margin = beta**4*g*g*norm2(comm(u, a) @ root)/12
    assert zv-zref+2e-10 >= margin
    return zv / zref


def pointer(h, k, t):
    """Full system and three-state pointer, maximally mixed launch data."""
    n = len(h)
    w = 1.1*np.max(np.abs(np.linalg.eigvalsh(h)))
    f = (h @ h)/(w*w)
    other = fmat(f, lambda e: np.sqrt(1-e*e))
    zero = np.zeros_like(h)
    v = k*np.block([[zero, f, other], [f, zero, zero], [other, zero, zero]])
    bare = np.kron(np.eye(3), h)
    close(comm(v, bare), 0.)
    hfull = bare + v + k*np.eye(3*n)
    psi = evolve(hfull, t)[:, :n]
    r = norm2(psi[n:2*n])/n
    q = norm2(psi[2*n:])/n
    close(q+r, np.sin(k*t)**2)
    close(r, (r+q)*moments(h)[-1]/w**4)


def single_launch(h, a, u, g, j):
    """Fourth central calculation in one sharp bare mode, no control run."""
    w, v = np.linalg.eigh(device(np.diag(h), np.diag(a), g, u, 1))
    prob = np.abs(v[j, :])**2
    squared = (w-h[j])**2
    mean = prob @ squared
    close(mean, a[j]**2 + g*g)
    close(prob @ (squared-mean)**2, g*g*(np.abs(u[:, j])**2 @ (a-a[j])**2))


def twin(h, a, u, g, j, t, scale):
    """Exact joint evolution in the invariant sector with twin j."""
    n = len(a)
    i = np.eye(n)
    zero = np.zeros_like(u)
    off = np.diag(a-a[j])
    hop = scale*np.block([[zero, g*adj(u), zero, zero],
                          [g*u, zero, g*i, off],
                          [zero, g*i, zero, zero],
                          [zero, off, zero, zero]])
    bare = np.kron(np.eye(4), np.diag(h+h[j]))
    close(comm(bare, hop), 0.)
    lift = math.sqrt(2)*math.sqrt(2*g*g+np.ptp(a)**2)
    hall = hop+bare+lift*np.eye(4*n)
    assert np.linalg.eigvalsh(hall)[0] >= -2e-10
    psi = evolve(hall, t)[:, j]
    close(np.vdot(psi, hall@psi), 2*h[j]+lift)
    close(np.vdot(psi, hop@hop@psi), (scale*g)**2)
    _, _, r, d = psi.reshape(4, n)
    omega = np.sqrt(2*g*g+(a-a[j])**2)
    phase = np.exp(-1j*t*(h+h[j]+lift))
    predicted = -phase*g*g*u[:, j]*(1-np.cos(t*scale*omega))/omega**2
    close(r, predicted)
    close(g*d, (a-a[j])*r)
    return np.abs(r)**2, np.abs(d)**2


def random_checks():
    rng = np.random.default_rng(244195)
    for k in range(180):
        n = 2+k % 6
        rot = unitary(n, rng)
        b = rot @ np.diag(rng.uniform(1.8, 3., n)) @ adj(rot)
        mix = unitary(n, rng)
        a = mix @ np.diag(rng.uniform(-.7, .7, n)) @ adj(mix)
        g = rng.uniform(.3, 1.)
        beta = rng.uniform(.1, 2.)
        u = unitary(n, rng)
        contrast(b, a, g, u)
        assert base_thermal(b, g, u, beta) < 1+2e-10
        if k < 45:
            pointer(device(b, a, g, u, -1), .55, rng.uniform(0., 10.))

        # Multiple energy blocks, no choice of preferred basis within a block.
        h = np.array([1.]*(n-1)+[2.]) if n > 2 else np.ones(n)
        dim = int(np.sum(h == 1))
        v = np.eye(n, dtype=complex)
        v[:dim, :dim] = unitary(dim, rng)
        aa = rng.uniform(-1., 1., n)
        b = np.diag(h)
        a = np.diag(aa)
        close(base_thermal(b, g, v, beta), 1.)
        assert tag_thermal(b, a, g, v, beta) > 1-2e-10
        close(tag_thermal(b, b, g, v, beta), 1.)
        j = k % dim
        single_launch(h, aa, v, g, j)
        t = rng.uniform(0., 20.)
        for scale in (1., math.sqrt(2)):
            twin(h, aa, v, g, j, t, scale)
        # Check the short-window lower bound for the slow branch.
        big = math.sqrt(2*g*g+np.ptp(aa)**2)
        t = rng.uniform(.5, 1.)*math.pi/big
        r, _ = twin(h, aa, v, g, j, t, 1.)
        assert np.all(r+2e-10 >= (g/big)**4*np.abs(v[:, j])**2/4)
    print("180 fourth-moment contrasts with unrestricted Hermitian backgrounds passed.")
    print("180 single-launch squared-energy variance tests passed.")
    print("180 thermal tests of each sign plus commuting controls, 45 pointer checks passed.")
    print("540 twin evolutions with conserved bare energy and exact branch ratio passed.")


def controls():
    # R193 one-excitation example. One bad pair with two signs.
    u = np.fft.fft(np.eye(3), norm="ortho")
    b = np.eye(3)
    g, gap = 1., 9/32
    a = np.diag([0., 0., gap])
    settings = [0.] + [0.]*6 + [gap, gap] + [0.]*4
    seen = []
    for diff in settings:
        d0, da = contrast(b, np.diag([0., 0., diff]), g, u)
        close(d0, 0.)
        close(da, 4*diff**2/9)
        seen.append(da > 1e-8)
    assert sum(seen) == 2
    close(4*gap**2/9, 9/256)
    print("R193 example: 11 settings agree, 2 expose the 9/256 fourth-moment signal.")
    tag = tag_thermal(b, a, g, u, 1.)
    base = base_thermal(b+a, g, u, 1.)
    assert tag > 1 and base < 1
    print(f"At beta=g=1: background odds {base:.8f}, signed tag odds {tag:.8f}.")
    # No thermal inference at beta=0 or under a hand-prepared equal mixture.
    close(base_thermal(b+a, g, u, 0.), 1.)
    close(tag_thermal(b, a, g, u, 0.), 1.)
    # A constant program energy offset can force apparently equal odds.
    biased = device(b+a, a, g, u, 0)+math.log(base)*np.eye(6)
    close(z(biased, 1.), z(device(b+a, a, g, np.eye(3), 0), 1.))

    a = np.diag(a)
    when = 2*math.pi/math.sqrt(2*g*g+gap**2)
    slow = twin(np.ones(3), a, u, g, 0, when, 1.)
    fast = twin(np.ones(3), a, u, g, 0, when, math.sqrt(2))
    assert slow[0][2] < 1e-24 and fast[0][2] > .05
    rr, dd = [x[2]+y[2] for x, y in zip(slow, fast)]
    close(dd/(dd+rr), 81/1105)
    p = 81/1105
    need = math.ceil(math.log(.05/13)/math.log1p(-p))
    print(f"Single speed misses at a revival. Pooled conditional flag {p:.8f}.")
    print(f"Zero flags exclude that specified gap with {need} accepted pairs (alpha=.05/13).")

    # A two-level battery pays exactly for a visible one-unit transfer.
    swap = np.eye(4)[[0, 2, 1, 3]]
    visible = np.diag([0., 0., 1., 1.])
    total = np.diag([0., 1., 1., 2.])
    close(contrast(total, total, g, swap), [0., 0.])
    close(contrast(total, visible, g, swap), [0., .5])
    print("Battery control: tagged receiver signal 1/2, complete tag 0.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    random_checks()
    controls()
