"""Two real Maxwell fields, mixed clock weights. Run with python -B vacuum.py."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


def check(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, rtol=0, atol=tol)


half = np.array([.5, 0., 0., 0., .5, .5])
identity = np.eye(2)


def effects(model):
    """The offset in each term is measured from the physical cell centre."""
    def rule(i, h):
        raw = ((-.5, .5), (.5, .5)) if h else ((-1, .125), (0, .75), (1, .125))
        offset = 1 if h and model == "shift" else 0
        rot = np.array([[1., 1.], [1., -1.]])/np.sqrt(2) if (
            i == 4 and model == "twist") else identity
        terms = []
        for r, prob in raw:
            col = rot @ [1., 2*r]
            q = prob*np.outer(col, col)
            assert np.linalg.eigvalsh(q)[0] > -1.e-14
            terms.append((r+offset, q))
        check(sum(q for _, q in terms), identity)
        return terms
    return [rule(i, h) for i, h in enumerate(half)]


def response(filters, k):
    return np.array([sum(q*np.exp(1j*k*r) for r, q in terms) for terms in filters])


def moments(filters, power):
    return np.array([sum(q*r**power for r, q in terms) for terms in filters])


def matrix_pair(L, filters):
    """Cartesian pair matrix, both species retained, no axial simplification."""
    def frame(p):
        d = 2*np.sin(p/2)
        freq = np.linalg.norm(d, axis=1)
        unit = d/np.where(freq > 0, freq, 1.)[:, None]
        plane = np.eye(3) - unit[:, :, None]*unit[:, None, :]
        cross = np.cross(unit[:, None, :], np.eye(3)).transpose(0, 2, 1)
        return freq, plane, cross
    k = 2*np.pi/L
    p = k*np.indices((L, L, L)).reshape(3, -1).T
    u, a, j = frame(p)
    v, b, h = frame([k, 0, 0]-p)
    g = response(filters, k)
    amp = np.einsum('pij,jab,pjl->pilab', a, g[:3], b)
    amp += np.einsum('pji,jab,pjl->pilab', j, g[3:], h)
    norm2 = np.sum(np.abs(amp)**2, axis=(1, 2, 3, 4))
    return np.mean((u*v/(u+v))*norm2)/8


def direct(L, filters):
    """Independent oscillator calculation using the literal sampled vertices."""
    v = L**3
    grid = np.arange(v).reshape((L,)*3)
    eye = np.eye(v)
    x, y, z = [eye[np.roll(grid, -1, axis=i).ravel()] - eye for i in range(3)]
    zero = np.zeros_like(x)
    curl = np.block([[zero, -z, y], [z, zero, -x], [-y, x, zero]])
    _, sv, vt = np.linalg.svd(curl)
    n = 2*(v-1)
    check(sv[n:], 0)
    w = vt[:n].T
    b = curl@w
    freq = np.tile(sv[:n], 2)
    check(b.T@b, np.diag(sv[:n]**2))
    source = np.sqrt(2)*np.cos(2*np.pi*np.arange(L)/L)
    layer = np.indices(grid.shape)[0].ravel()
    coefficients = []
    for center, terms in zip(half, filters):
        a = np.zeros((v, 2, 2))
        for r, q in terms:
            assert r+center == int(r+center)
            a += source[(layer+int(r+center)) % L, None, None]*q
        coefficients.append(a)

    def project(base, weights):
        return np.block([[base.T @ (weights[:, i, j, None]*base)
                          for j in range(2)] for i in range(2)])

    t1 = project(w, np.vstack(coefficients[:3]))
    k1 = project(b, np.vstack(coefficients[3:]))
    s1 = (t1*freq[None, :]**2+k1)/(freq[:, None]+freq[None, :])
    diag = np.einsum('ij,ji->i', t1, k1)-np.einsum('ij,ji->i', s1, s1)
    loss = -np.sum(diag/freq)/(4*v)

    def energy(p):
        t = np.eye(2*n)+p*t1
        k = np.diag(freq**2)+p*k1
        r = np.linalg.cholesky(t)
        squares = np.linalg.eigvalsh(r.T@k@r)
        assert squares.min() > 0
        return np.sqrt(squares).sum()/(2*v)

    base = energy(0.)
    check(base, freq.sum()/(2*v))
    def even(h):
        return (2*base-energy(h)-energy(-h))/(2*h*h)
    fit = (4*even(1/128)-even(1/64))/3
    return 2*n, base, loss, fit


def axial(L):
    """Two scalar pair sums for equal and opposite orientation groups."""
    x = np.arange(L//2+1)
    multiplicity = np.where((x == 0) | (x == L/2), 1, 2)
    count = multiplicity[:, None]*multiplicity
    y = 4*np.sin(np.pi*x/L)**2
    radial = y[:, None]+y
    same = opposite = 0.
    for i in range(L):
        a, b = 2*np.sin(np.pi*np.array([i, i-1])/L)
        u = np.sqrt(a*a+radial)
        v = np.sqrt(b*b+radial)
        uv = u*v
        inv = np.divide(1., uv, out=np.zeros_like(uv), where=uv > 0)
        wt = count*uv/(u+v)
        same += np.sum(wt*(1-(radial+a*b)*inv)**2)
        opposite += np.sum(wt*(1-(radial-a*b)*inv)**2)
    return np.array([same, opposite])/(4*L**3)


def reduce_pair(values, integer, midpoint):
    square = lambda a: np.sum(np.abs(a)**2)
    return (values[0]*square(integer+midpoint)
            + values[1]*square(integer-midpoint))/4


def constant():
    """Midpoint quadrature of <omega n_1^4> on a 256^3 positive octant."""
    side = 256
    x = 4*np.sin(np.pi*(np.arange(side)+.5)/(2*side))**2
    radius = x[:, None]+x
    return sum(np.sum(t*t/(radius+t)**1.5) for t in x)/side**3


if __name__ == "__main__":
    match, shift, twist = [effects(name) for name in ("match", "shift", "twist")]
    d = moments(match, 1)
    m = moments(match, 2)
    check(d, np.broadcast_to([[0., .5], [.5, 0.]], d.shape))
    check(m[1]-m[0], np.diag([0., .75]))
    assert np.linalg.norm(m[1]@d[1]-d[1]@m[1]) > .5
    check(moments(shift, 1)-d, half[:, None, None]*2*identity)
    print("Two fields. Each direct comparison keeps all positive normal modes.")
    print(" model    L  modes    flat energy      matrix pair     square root     finite fit")
    for L in (3, 4, 5):
        values = axial(L)
        for name, rule in (("match", match), ("shift", shift), ("twist", twist)):
            pair = matrix_pair(L, rule)
            size, base, loss, fit = direct(L, rule)
            check(loss, pair)
            check(fit, pair, 5e-8)
            if name != "twist":
                g = response(rule, 2*np.pi/L)
                check(reduce_pair(values, g[1], g[0]), pair)
            print(f" {name:6s} {L:3d}  {size:4d}    {base:.9f}    {pair:.10f}    "
                  f"{loss:.10f}    {fit:.10f}")

    c = constant()
    log_coefficient = 2/(120*np.pi**2)
    print(f"Midpoint estimate C = <omega n_1^4> = {c:.10f}")
    print("A is the one-field arithmetic loss. Slope is the last doubling difference")
    print("of match/k^4 divided by log(2). The first row has no previous size.")
    print(" L     match/k^2     shift/k^2     (match-2A)/k^4   match/k^4    slope")
    last = None
    for L in (8, 16, 32, 64, 128, 256, 512):
        k = 2*np.pi/L
        values = axial(L)
        u = response(match, k)
        g = response(shift, k)
        check(u[0], np.cos(k/2)*identity+2j*np.sin(k/2)*d[0])
        matched = reduce_pair(values, u[1], u[0])
        shifted = reduce_pair(values, g[1], g[0])
        arithmetic = reduce_pair(values, 1., np.cos(k/2))
        res = (matched-2*arithmetic)/k**4
        scaled = matched/k**4
        slope = (scaled-last)/np.log(2) if last is not None else None
        slope_text = f"{slope:.9f}" if slope is not None else "-"
        print(f"{L:3d}    {matched/k**2:.9f}   {shifted/k**2:.9f}    {res:.9f}       "
              f"{scaled:.9f}    {slope_text}")
        last = scaled
    print(f"Expected limits for first three columns  0  {c/4:.9f}  {7*c/512:.9f}")
    print(f"Predicted logarithmic coefficient  {log_coefficient:.9f}")
    check(shifted/k**2, c/4, 5e-5)
    check(res, 7*c/512, 5e-6)
    check(slope, log_coefficient, 2e-5)
    print("All numerical checks passed.")
